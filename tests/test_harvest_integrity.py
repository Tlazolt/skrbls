#!/usr/bin/env python3
"""Offline regression tests for harvester data loss and resumability.

    python3 tests/test_harvest_integrity.py
    python3 tests/test_harvest_integrity.py --against-old /path/to/old_harvest.py

Every test runs fully offline against a mocked NCBI. No network, no API key.

The --against-old mode runs the scenarios that the previous implementation is
expected to fail, and reports which of them it does fail, so the fix can be
shown to be a fix rather than asserted to be one.
"""
import argparse
import gzip
import importlib.util
import io
import json
import contextlib
import sys
import tempfile
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import harvest as new_harvest  # noqa: E402


# ----------------------------------------------------------------- fake NCBI

def article_xml(pmid, year=1957, title="A paper", lang="eng", with_pmid=True):
    pmid_el = f'<PMID Version="1">{pmid}</PMID>' if with_pmid else ""
    return f"""<PubmedArticle><MedlineCitation>{pmid_el}<Article>
 <Journal><JournalIssue><PubDate><Year>{year}</Year></PubDate></JournalIssue>
 <Title>J Test</Title></Journal>
 <ArticleTitle>{title}</ArticleTitle><Language>{lang}</Language>
 </Article></MedlineCitation>
 <PubmedData><ArticleIdList><ArticleId IdType="pubmed">{pmid}</ArticleId>
 </ArticleIdList></PubmedData></PubmedArticle>"""


def wrap(body):
    return ('<?xml version="1.0"?><PubmedArticleSet>'
            + body + "</PubmedArticleSet>").encode("utf-8")


class FakeNCBI:
    """A mock E-utilities endpoint with switchable failure behaviour."""

    def __init__(self, ids, mode="ok", drop=(), count_override=None,
                 malformed=(), duplicate=()):
        self.ids = [str(i) for i in ids]
        self.mode = mode
        self.drop = {str(d) for d in drop}
        self.count_override = count_override
        self.malformed = {str(m) for m in malformed}
        self.duplicate = {str(d) for d in duplicate}
        self.efetch_calls = 0

    def __call__(self, path, params, throttle, attempts=5):
        if path.startswith("esearch"):
            return self._esearch(params)
        self.efetch_calls += 1
        return self._efetch(params)

    def _esearch(self, params):
        count = self.count_override if self.count_override is not None else len(self.ids)
        retmax = int(params.get("retmax", 0))
        retstart = int(params.get("retstart", 0))
        if self.mode == "esearch_error":
            return (b'<?xml version="1.0"?><eSearchResult>'
                    b"<ERROR>Search Backend failed</ERROR></eSearchResult>")
        if self.mode == "esearch_short" and retmax:
            page = []
        else:
            page = self.ids[retstart:retstart + retmax] if retmax else []
        body = "".join(f"<Id>{i}</Id>" for i in page)
        return (f'<?xml version="1.0"?><eSearchResult><Count>{count}</Count>'
                f"<IdList>{body}</IdList></eSearchResult>").encode("utf-8")

    def _efetch(self, params):
        want = [i for i in str(params.get("id", "")).split(",") if i]
        if self.mode == "empty":
            return wrap("")
        if self.mode == "efetch_error":
            return (b'<?xml version="1.0"?><PubmedArticleSet>'
                    b"<ERROR>Unable to obtain query #1</ERROR></PubmedArticleSet>")
        if self.mode == "efetch_errorlist":
            return (b'<?xml version="1.0"?><eFetchResult><ErrorList>'
                    b"<PhraseNotFound>x</PhraseNotFound></ErrorList></eFetchResult>")
        if self.mode == "not_xml":
            return b"<html>503 Service Unavailable</html>"
        body = ""
        for i in want:
            if i in self.drop:
                continue
            body += article_xml(i, with_pmid=i not in self.malformed)
            if i in self.duplicate:
                body += article_xml(i)
        return wrap(body)


def run_harvest(mod, fake, tmp, **kw):
    """Run a harvester against the fake endpoint, capturing stdout."""
    mod.fetch = fake
    mod.Throttle.wait = lambda self: None
    out = Path(tmp) / "idx.jsonl.gz"
    buf = io.StringIO()
    err = None
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        try:
            result = mod.harvest("term", out, maxdate="1980", **kw)
        except BaseException as exc:          # noqa: BLE001 - we assert on it
            result, err = None, exc
    return out, result, err, buf.getvalue()


def index_pmids(path):
    if not Path(path).exists():
        return []
    try:
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            return [json.loads(l)["pmid"] for l in fh if l.strip()]
    except Exception:                          # noqa: BLE001
        return []


# ------------------------------------------------------------------- the tests
# Each returns (ok, detail). Scenarios marked old_fails are the ones the
# previous implementation is expected to get wrong.

def t_empty_response(mod):
    """A valid but empty PubmedArticleSet must never read as a completed harvest."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1", "2"], mode="empty")
        out, result, err, log = run_harvest(mod, fake, tmp)
        if err is None:
            return False, (f"reported success with {index_pmids(out)} records written; "
                           f"log said: {log.strip().splitlines()[-1] if log.strip() else ''}")
        if "INCOMPLETE" not in str(err) and "never returned" not in str(err):
            return False, f"failed, but not as data loss: {err!r}"
        return True, "raised INCOMPLETE rather than reporting a complete harvest"


def t_partial_response(mod):
    """A batch returning fewer records than requested must be reported, not counted."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1", "2", "3", "4"], drop=["3"])
        out, result, err, log = run_harvest(mod, fake, tmp, batch=4)
        got = index_pmids(out)
        if err is None:
            return False, f"reported success while PMID 3 is absent; index holds {got}"
        if "3" not in str(err) and not Path(str(out) + ".missing.json").exists():
            return False, f"failed without naming the missing record: {err!r}"
        miss = json.loads(Path(str(out) + ".missing.json").read_text())
        if miss["missing_pmids"] != ["3"]:
            return False, f"missing report wrong: {miss['missing_pmids']}"
        if sorted(got) != ["1", "2", "4"]:
            return False, f"kept the wrong records: {got}"
        return True, "wrote 1,2,4, named 3 as missing, exited non-zero"


def t_api_error_in_valid_xml(mod):
    """<ERROR> inside a 200 response is an error, not an empty result set."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1", "2"], mode="efetch_error")
        out, result, err, log = run_harvest(mod, fake, tmp)
        if err is None:
            return False, "treated an NCBI <ERROR> body as a successful fetch"
        return True, f"raised on the embedded error: {type(err).__name__}"


def t_error_list(mod):
    """<ErrorList> is likewise a failure."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1"], mode="efetch_errorlist")
        out, result, err, log = run_harvest(mod, fake, tmp)
        return (err is not None), ("raised on ErrorList" if err is not None
                                   else "accepted an ErrorList response")


def t_not_xml(mod):
    """An HTML error page must not pass as a record set."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1"], mode="not_xml")
        out, result, err, log = run_harvest(mod, fake, tmp)
        return (err is not None), ("raised on non-XML" if err is not None
                                  else "accepted an HTML error page")


def t_malformed_record(mod):
    """A returned record with no PMID cannot be indexed and must be reported."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1", "2"], malformed=["2"])
        out, result, err, log = run_harvest(mod, fake, tmp)
        if err is None:
            return False, "counted an unindexable record as retrieved"
        if "no usable PMID" not in log and "2" not in str(err):
            return False, f"did not report the malformed record: {err!r}"
        return True, "reported the record with no usable PMID and did not count it"


def t_duplicate_identifiers(mod):
    """The same PMID returned twice must be written once."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1", "2"], duplicate=["1"])
        out, result, err, log = run_harvest(mod, fake, tmp)
        got = index_pmids(out)
        if err is not None:
            return False, f"unexpected failure: {err!r}"
        if sorted(got) != ["1", "2"]:
            return False, f"duplicate not collapsed: {got}"
        return True, "wrote each PMID once"


def t_mindate_in_resume_key(mod):
    """Changing the lower date bound must not reuse an incompatible checkpoint."""
    with tempfile.TemporaryDirectory() as tmp:
        out, _, err, _ = run_harvest(mod, FakeNCBI(["1","2"]), tmp, mindate="1909")
        if err:
            raise err
        for kw in (dict(mindate="1950"), dict(mindate="1909", limit=1)):
            _, _, err, _ = run_harvest(mod, FakeNCBI(["7","8","9"]), tmp, **kw)
            if not isinstance(err, mod.HarvestError) or "different query" not in str(err):
                return False, f"incompatible resume not rejected: {err}"
            if index_pmids(out) != ["1","2"]:
                return False, "mixed outputs"
        return True, "changed dates and limits leave the original index intact"


def t_result_set_changes(mod):
    with tempfile.TemporaryDirectory() as tmp:
        out, _, err, _ = run_harvest(mod, FakeNCBI(["10","11","12","13"], drop=["12","13"]), tmp)
        if not isinstance(err, mod.HarvestError) or "INCOMPLETE" not in str(err):
            return False, "expected an incomplete initial batch"
        out, result, err, _ = run_harvest(mod, FakeNCBI(["99","10","11","12","13"]), tmp)
        if err or result != (4,4) or sorted(index_pmids(out)) != ["10","11","12","13"]:
            return False, f"wrong resumed set: {err}"
        if Path(str(out)+".missing.json").exists():
            return False, "stale missing report survives recovery"
        return True, "exact frozen set recovered"


def t_partitions(mod):
    intervals = []
    class Years(FakeNCBI):
        def _esearch(self, params):
            if int(params["retmax"]) > 2:
                raise AssertionError("oversized search")
            if params["retmax"]:
                intervals.append((params["mindate"], params["maxdate"]))
            self.ids = (["1","2"] if params.get("maxdate") == "1979" else
                        ["3"] if params.get("mindate") == "1980" else ["1","2","3"])
            return super()._esearch(params)
    with tempfile.TemporaryDirectory() as tmp:
        old = mod.ESEARCH_PAGE
        try:
            mod.ESEARCH_PAGE = 2
            out, result, err, _ = run_harvest(mod, Years([]), tmp, mindate="1979")
            if intervals != [("1979","1979"), ("1980","1980")]:
                return False, f"expected year partitions, saw {intervals}"
            return not err and result == (3,3) and index_pmids(out) == ["1","2","3"], str(err or "bounded union")
        finally:
            mod.ESEARCH_PAGE = old


def t_book(mod):
    records, bad = mod.parse_batch(wrap("<PubmedBookArticle><BookDocument><PMID>77</PMID>"
        "<Book><BookTitle>Book</BookTitle></Book></BookDocument></PubmedBookArticle>"))
    if bad or not records or records[0]["title"] != "Book" or records[0]["pmid"] != "77":
        return False, "book missing or malformed"
    return True, "book indexed"


def t_digest(mod):
    with tempfile.TemporaryDirectory() as tmp:
        path, _, err, _ = run_harvest(mod, FakeNCBI(["1","2"]), tmp)
        if err:
            raise err
        frozen = str(path)+".ids.json.gz"
        with gzip.open(frozen,"rt") as fh:
            data = json.load(fh)
        data["ids"][0] = "9"
        with gzip.open(frozen,"wt") as fh:
            json.dump(data, fh)
        _, _, err, _ = run_harvest(mod, FakeNCBI([]), tmp)
        if not isinstance(err, mod.HarvestError) or "digest" not in str(err):
            return False, f"no digest failure: {err}"
        return True, "changed membership detected"


def t_truncated_output(mod):
    """A write interrupted mid-record must be repaired, not read as complete."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1", "2", "3"])
        out, result, err, log = run_harvest(mod, fake, tmp, batch=3)
        if err is not None:
            return False, f"setup failed: {err!r}"
        raw = Path(out).read_bytes()
        Path(out).write_bytes(raw[:len(raw) - 12])      # truncate the gzip tail
        out2, result2, err2, log2 = run_harvest(mod, FakeNCBI(["1", "2", "3"]), tmp,
                                                batch=3)
        got = set(index_pmids(out))
        if err2 is not None:
            return False, f"could not recover from a truncated index: {err2!r}"
        if got != {"1", "2", "3"}:
            return False, f"recovered index is wrong: {sorted(got)}"
        return True, "detected the truncated tail, rebuilt it and refetched"


def t_checkpoint_disagreement(mod):
    """When the checkpoint and the output disagree, the output is authoritative."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1", "2", "3"])
        out, result, err, log = run_harvest(mod, fake, tmp, batch=3)
        if err is not None:
            return False, f"setup failed: {err!r}"
        state = Path(str(out) + ".state.json")
        s = json.loads(state.read_text())
        s["written"] = 999                            # a lying checkpoint
        state.write_text(json.dumps(s))
        out2, result2, err2, log2 = run_harvest(mod, FakeNCBI(["1", "2", "3"]), tmp,
                                                batch=3)
        if err2 is not None:
            return False, f"failed instead of trusting the index: {err2!r}"
        if "Trusting the index" not in log2:
            return False, "did not report the disagreement"
        return True, "reported the disagreement and trusted the index"


def t_short_id_list(mod):
    """ESearch returning fewer IDs than Count must not look like a small corpus."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1", "2"], mode="esearch_short", count_override=50)
        out, result, err, log = run_harvest(mod, fake, tmp)
        if not isinstance(err, mod.HarvestError) or "short" not in str(err):
            return False, "accepted a short ID list as the whole result set"
        return True, "refused to treat a short ID list as complete"


def t_batch_over_limit(mod):
    """A batch above the documented EFetch maximum is rejected up front."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI(["1"])
        out, result, err, log = run_harvest(mod, fake, tmp, batch=20_000)
        if err is None:
            return False, "accepted a batch above the documented EFetch maximum"
        return True, "rejected a batch above the EFetch maximum of 10,000"


def t_happy_path(mod):
    """The ordinary case still works end to end."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = FakeNCBI([str(i) for i in range(100, 150)])
        out, result, err, log = run_harvest(mod, fake, tmp, batch=7)
        if err is not None:
            return False, f"clean run failed: {err!r}"
        got = index_pmids(out)
        if len(got) != 50 or len(set(got)) != 50:
            return False, f"wrote {len(got)} records for 50 PMIDs"
        if result[1] != 50:
            return False, f"reported {result[1]} written"
        return True, "50 of 50 written and reconciled"


TESTS = [
    ("bounded dates", t_partitions, False),
    ("book record", t_book, False),
    ("frozen membership", t_digest, False),
    ("empty EFetch response",            t_empty_response,        True),
    ("partial batch",                    t_partial_response,      True),
    ("API error inside valid XML",       t_api_error_in_valid_xml, True),
    ("ErrorList response",               t_error_list,            True),
    ("non-XML error page",               t_not_xml,               True),
    ("record with no PMID",              t_malformed_record,      True),
    ("duplicate identifiers",            t_duplicate_identifiers, False),
    ("mindate in the resume key",        t_mindate_in_resume_key, True),
    ("result set changes between runs",  t_result_set_changes,    True),
    ("truncated output recovered",       t_truncated_output,      True),
    ("checkpoint disagrees with output", t_checkpoint_disagreement, True),
    ("short ESearch ID list",            t_short_id_list,         True),
    ("batch above the EFetch maximum",   t_batch_over_limit,      True),
    ("ordinary complete run",            t_happy_path,            False),
]


def load_module(path):
    spec = importlib.util.spec_from_file_location("old_harvest", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--against-old", help="path to a previous harvest.py")
    args = ap.parse_args()

    if args.against_old:
        mod = load_module(args.against_old)
        print(f"Running the integrity scenarios against {args.against_old}\n")
        failed_as_expected = 0
        expected = 0
        for name, fn, old_should_fail in TESTS:
            if not old_should_fail:
                continue
            expected += 1
            try:
                ok, detail = fn(mod)
            except BaseException as exc:        # noqa: BLE001
                ok, detail = False, f"errored: {type(exc).__name__}: {exc}"
            if ok:
                print(f"  unexpectedly handled : {name} - {detail}")
            else:
                failed_as_expected += 1
                print(f"  FAILS (as expected)  : {name}")
                print(f"      {detail}")
        print(f"\n{failed_as_expected} of {expected} integrity scenarios fail against "
              f"the old implementation.")
        return 0

    failures = []
    print("Harvester integrity tests (offline, mocked NCBI)\n")
    for name, fn, _ in TESTS:
        try:
            ok, detail = fn(new_harvest)
        except BaseException as exc:            # noqa: BLE001
            ok, detail = False, f"errored: {type(exc).__name__}: {exc}"
        print(f"  {'pass' if ok else 'FAIL'}  {name}")
        print(f"        {detail}")
        if not ok:
            failures.append(f"{name}: {detail}")

    if failures:
        print(f"\n{len(failures)} failure(s)")
        return 1
    print(f"\n{len(TESTS)} scenarios, all passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
