#!/usr/bin/env python3
"""Harvest PubMed metadata into a resumable, reconcilable JSONL index.

Builds the pointer file: one line per record, every line carrying enough to
find the paper again. Does not fetch full text.

    python3 scripts/harvest.py --preset antibacterial-to-1980 --dry-run
    python3 scripts/harvest.py --preset antibacterial-to-1980
    python3 scripts/harvest.py --preset antibacterial-to-1980 --verify

Set NCBI_API_KEY in the environment to go from 3 to 10 requests a second.
Safe to interrupt: rerun the same command and it picks up where it stopped.

HOW THIS AVOIDS LOSING RECORDS SILENTLY
---------------------------------------
The harvest runs in two phases.

Phase 1 freezes the result set. Large PubMed searches are split by publication date and every PMID is written
to a sidecar `.ids.json.gz` with the query, the date bounds, the retrieval
timestamp and a digest of the sorted ID list. Nothing is counted as retrieved
until its PMID is on that list.

Phase 2 fetches those PMIDs explicitly, in batches, by ID. Progress is measured
by PMIDs actually written, never by the size of a batch that was requested. A
batch that returns fewer records than it asked for is retried once and anything
still absent is written to a `.missing.json` report; the run then exits non-zero.

This matters because the previous implementation advanced its counter by the
requested batch size regardless of what came back, so a syntactically valid but
empty PubmedArticleSet produced "2/2 (100.0%) - 0 written / done: 0 records"
with a checkpoint reading done=2, total=2, and exit status 0. A later resume saw
a complete harvest and fetched nothing.

Paging a live history server by numeric offset is also not reproducible: the
offsets address a result set that can change between sessions as PubMed is
reindexed, so an interrupted run resumed days later can skip or repeat records
with nothing to show for it. Fetching a frozen ID list by ID removes that class
of failure, and `--verify` rechecks the live count against the frozen list and
reports any drift rather than hiding it.
"""

import argparse
import gzip
import hashlib
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
ROOT = Path(__file__).resolve().parent.parent
TOOL = "skrbls-shelved-antibiotics"

# PubMed-specific limit across the entire query, including retstart.
# https://ncbiinsights.ncbi.nlm.nih.gov/2022/09/13/updated-pubmed-eutilities/
ESEARCH_PAGE = 10_000
EFETCH_MAX = 10_000
DEFAULT_BATCH = 200

PRESETS = {
    "antibacterial-to-1980": {
        "term": '"anti-bacterial agents"[Pharmacological Action]',
        "maxdate": "1980",
        "out": "data/index/antibacterial_to_1980.jsonl.gz",
    },
    "antibacterial-russian-to-1980": {
        "term": '"anti-bacterial agents"[Pharmacological Action] AND russian[Language]',
        "maxdate": "1980",
        "out": "data/index/antibacterial_russian_to_1980.jsonl.gz",
    },
    "antibacterial-japanese-to-1980": {
        "term": '"anti-bacterial agents"[Pharmacological Action] AND japanese[Language]',
        "maxdate": "1980",
        "out": "data/index/antibacterial_japanese_to_1980.jsonl.gz",
    },
}


class HarvestError(RuntimeError):
    """A failure that must stop the harvest rather than be counted as progress."""


# ---------------------------------------------------------------- networking

class Throttle:
    """NCBI permits 3 requests a second, or 10 with an API key."""

    def __init__(self, per_second):
        self.interval = 1.0 / per_second
        self.last = 0.0

    def wait(self):
        gap = time.monotonic() - self.last
        if gap < self.interval:
            time.sleep(self.interval - gap)
        self.last = time.monotonic()


def fetch(path, params, throttle, attempts=5):
    key = os.environ.get("NCBI_API_KEY")
    params = {**params, "tool": TOOL}
    if key:
        params["api_key"] = key
    data = urllib.parse.urlencode(params).encode("ascii")
    url = f"{EUTILS}/{path}"

    for attempt in range(attempts):
        throttle.wait()
        try:
            # POST: an explicit ID list can exceed a safe URL length.
            with urllib.request.urlopen(url, data=data, timeout=120) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 500, 502, 503, 504) and attempt < attempts - 1:
                backoff = 2 ** attempt
                print(f"  HTTP {exc.code}, retrying in {backoff}s", file=sys.stderr)
                time.sleep(backoff)
                continue
            raise
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt < attempts - 1:
                backoff = 2 ** attempt
                print(f"  {exc}, retrying in {backoff}s", file=sys.stderr)
                time.sleep(backoff)
                continue
            raise
    raise HarvestError("retries exhausted")


def parse_xml(xml_bytes, what):
    """Parse, and treat an API error carried inside valid XML as a failure."""
    if not xml_bytes or not xml_bytes.strip():
        raise HarvestError(f"{what}: empty response body")
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        raise HarvestError(f"{what}: response is not well-formed XML ({exc})") from exc

    # NCBI returns 200 with <ERROR> or <ErrorList> inside otherwise valid XML.
    err = root.find("ERROR")
    if err is not None and (err.text or "").strip():
        raise HarvestError(f"{what}: NCBI reported an error: {err.text.strip()}")
    errlist = root.find("ErrorList")
    if errlist is not None and len(errlist):
        detail = "; ".join(f"{e.tag}={(e.text or '').strip()}" for e in errlist)
        raise HarvestError(f"{what}: NCBI ErrorList: {detail}")
    return root


# ------------------------------------------------------------------- parsing

def text_of(node):
    """Flatten an element's text, including any markup inside it."""
    if node is None:
        return None
    return "".join(node.itertext()).strip() or None


def parse_article(art):
    """One PubmedArticle element -> one index record."""
    cit = art.find("MedlineCitation")
    book = art.find("BookDocument")
    if cit is None and book is None:
        return None
    if book is not None:
        cit = article = book
    else:
        article = cit.find("Article")

    pmid = text_of(cit.find("PMID"))

    ids = {}
    for aid in art.findall("./PubmedData/ArticleIdList/ArticleId"):
        t = aid.get("IdType")
        if t and aid.text:
            ids[t] = aid.text.strip()

    year = None
    pubdate = article.find("./Journal/JournalIssue/PubDate") if article is not None else None
    if book is not None:
        pubdate = book.find("./Book/PubDate")
    if pubdate is not None:
        year = text_of(pubdate.find("Year"))
        if not year:
            medline = text_of(pubdate.find("MedlineDate"))
            if medline:
                head = medline.split()[0][:4]
                year = head if head.isdigit() else None

    abstract_parts = []
    if article is not None:
        for seg in article.findall("./Abstract/AbstractText"):
            label = seg.get("Label")
            body = text_of(seg)
            if body:
                abstract_parts.append(f"{label}: {body}" if label else body)
    abstract = "\n".join(abstract_parts) or None

    authors = []
    if article is not None:
        for a in article.findall("./AuthorList/Author"):
            last = text_of(a.find("LastName"))
            initials = text_of(a.find("Initials"))
            collective = text_of(a.find("CollectiveName"))
            if last:
                authors.append(f"{last} {initials}".strip())
            elif collective:
                authors.append(collective)

    languages = [text_of(l) for l in (article.findall("Language") if article is not None else [])]

    return {
        "pmid": pmid,
        "doi": ids.get("doi"),
        "pmc": ids.get("pmc"),
        "title": (text_of(article.find("ArticleTitle")) or text_of(article.find("./Book/BookTitle"))) if article is not None else None,
        "journal": text_of(article.find("./Journal/Title")) if article is not None else None,
        "year": int(year) if year and year.isdigit() else None,
        "languages": [l for l in languages if l],
        "has_abstract": abstract is not None,
        "abstract": abstract,
        "authors": authors[:12],
        "mesh": [text_of(d) for d in cit.findall("./MeshHeadingList/MeshHeading/DescriptorName")],
        "article_types": [text_of(t) for t in (article.findall("./PublicationTypeList/PublicationType") if article is not None else [])],
        "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else None,
    }


def parse_batch(xml_bytes):
    """-> (records, malformed_count). A record with no PMID cannot be indexed."""
    root = parse_xml(xml_bytes, "efetch")
    out, malformed = [], 0
    # PubmedBookArticle also appears in PubMed; count it rather than drop it blind.
    for art in list(root.findall("PubmedArticle")) + list(root.findall("PubmedBookArticle")):
        rec = parse_article(art)
        if rec and rec.get("pmid"):
            out.append(rec)
        else:
            malformed += 1
    return out, malformed


# ------------------------------------------------------------------- storage

def open_out(path, mode):
    return gzip.open(path, mode + "t", encoding="utf-8") if str(path).endswith(".gz") \
        else open(path, mode, encoding="utf-8")


def write_json_atomic(path, obj):
    """Write via a temp file in the same directory, then replace."""
    path = Path(path)
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(obj, fh, indent=2)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def read_index(path, retain=False):
    """Read an index, tolerating a truncated tail from an interrupted write.

    -> (pmids, good_lines, truncated). gzip raises on a short final member, and
    a crash mid-write leaves exactly that, so the tail is dropped rather than
    the whole file being treated as unreadable or, worse, as complete.
    """
    pmids, good, truncated = [], [], False
    if not Path(path).exists():
        return pmids, good, truncated
    try:
        with open_out(path, "r") as fh:
            for line in fh:
                if not line.strip():
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    truncated = True
                    break
                if not rec.get("pmid"):
                    truncated = True
                    break
                pmids.append(str(rec["pmid"]))
                if retain:
                    good.append(line if line.endswith("\n") else line + "\n")
    except (EOFError, gzip.BadGzipFile, UnicodeDecodeError, zlib_error()):
        truncated = True
    return pmids, good, truncated


def zlib_error():
    import zlib
    return zlib.error


def rewrite_index(path, good_lines):
    """Rebuild an index from its known-good lines after a truncated write."""
    path = Path(path)
    tmp = path.with_name(path.stem + ".rebuild" + path.suffix)
    with open_out(tmp, "w") as fh:
        for line in good_lines:
            fh.write(line)
    os.replace(tmp, path)


def digest_ids(pmids):
    h = hashlib.sha256()
    for p in sorted(pmids, key=lambda x: int(x) if str(x).isdigit() else 0):
        h.update(p.encode("ascii"))
        h.update(b"\n")
    return h.hexdigest()


# ------------------------------------------------------------------- phase 1

def count_of(root):
    count = root.findtext("Count", "")
    if not count.isdecimal():
        raise HarvestError("invalid ESearch count")
    return int(count)


def search_ids(term, throttle, mindate=None, maxdate=None, limit=None, count_only=False):
    """Reconcile the union against the original count before freezing it."""
    def search(lo, hi, size):
        params = {"db": "pubmed", "term": term, "retmax": size}
        if lo or hi:
            params.update(datetype="pdat", mindate=lo or "1780", maxdate=hi or "3000")
        return parse_xml(fetch("esearch.fcgi", params, throttle), "esearch")

    total = count_of(search(mindate, maxdate, 0))
    print(f"{total:,} records match")
    if count_only or not total:
        return total, []

    def resolve(lo, hi, count, want):
        if want <= ESEARCH_PAGE:
            page = search(lo, hi, want)
            ids = [(e.text or "").strip() for e in page.findall("./IdList/Id")]
            if (count_of(page) != count or len(ids) != want or len(set(ids)) != want
                    or any(not p.isdecimal() for p in ids)):
                raise HarvestError("short, duplicate or changed ESearch ID list")
            return ids
        left, right = int(lo or 1780), int(hi or 3000)
        if left >= right:
            raise HarvestError("single year exceeds PubMed limit; refine search before freezing")
        mid = (left + right) // 2
        ids = {}
        for a, b in [(str(left), str(mid)), (str(mid+1), str(right))]:
            n = count_of(search(a, b, 0))
            if n:
                ids.update(dict.fromkeys(resolve(a, b, n, n)))
        if len(ids) != count:
            raise HarvestError("date union disagrees with ESearch count")
        return list(ids)[:want]

    return total, resolve(mindate, maxdate, total, min(total, limit or total))


def validated_ids(frozen):
    ids = frozen["ids"]
    expected = frozen["esearch_count"]
    limit = frozen["query"].get("limit")
    if (len(ids) != min(expected, limit or expected) or len(set(ids)) != len(ids)
            or digest_ids(ids) != frozen["ids_digest"]):
        raise HarvestError("invalid frozen list, size or digest")
    return ids


def harvest(term, out_path, mindate=None, maxdate=None, batch=DEFAULT_BATCH,
            limit=None, dry_run=False, throttle=None):
    """-> (total_matched, records_written). Raises HarvestError on data loss."""
    if batch < 1 or (limit is not None and limit < 1):
        raise HarvestError("batch and limit must be positive")
    if batch > EFETCH_MAX:
        raise HarvestError(f"batch {batch} exceeds the EFetch maximum of {EFETCH_MAX:,}")
    throttle = throttle or Throttle(10 if os.environ.get("NCBI_API_KEY") else 3)

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ids_path = Path(str(out_path) + ".ids.json.gz")
    state_path = Path(str(out_path) + ".state.json")
    missing_path = Path(str(out_path) + ".missing.json")

    query_key = {"term": term, "db": "pubmed",
                 "mindate": mindate, "maxdate": maxdate, "limit": limit}

    # ---- frozen ID list -------------------------------------------------
    frozen = None
    if ids_path.exists() and not dry_run:
        with gzip.open(ids_path, "rt", encoding="utf-8") as fh:
            frozen = json.load(fh)
        if frozen.get("query") != query_key:
            raise HarvestError("different query or limit; choose a new output path")
    if frozen is None:
        if not dry_run and out_path.exists():
            raise HarvestError("index without frozen list; choose a new output path")
        total, ids = search_ids(term, throttle, mindate, maxdate, limit, dry_run)
        if dry_run:
            print("dry run: counted only, nothing fetched")
            return total, 0
        frozen = {
            "query": query_key,
            "retrieved_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "esearch_count": total,
            "ids": ids,
            "ids_digest": digest_ids(ids),
        }
        tmp = Path(str(ids_path) + ".tmp")
        with gzip.open(tmp, "wt", encoding="utf-8") as fh:
            json.dump(frozen, fh)
        os.replace(tmp, ids_path)
        print(f"froze {len(ids):,} PMIDs in {ids_path.name}")
    else:
        total = frozen["esearch_count"]
        print(f"reusing {len(frozen['ids']):,} frozen PMIDs from "
              f"{frozen['retrieved_at']}")

    if dry_run:
        print("dry run: counted only, nothing fetched")
        return total, 0

    ids = validated_ids(frozen)
    ids_digest = frozen["ids_digest"]

    # ---- reconcile the checkpoint against what is actually on disk -------
    written_pmids, good_lines, truncated = read_index(out_path)
    if truncated:
        _, good_lines, _ = read_index(out_path, retain=True)
        print(f"output was truncated mid-write; rebuilding from "
              f"{len(good_lines):,} good line(s)", file=sys.stderr)
        rewrite_index(out_path, good_lines)
        written_pmids, good_lines, truncated = read_index(out_path)

    seen = set(written_pmids)
    if truncated or len(seen) != len(written_pmids) or seen.difference(ids):
        raise HarvestError("corrupt, duplicate or foreign records in existing index")

    if state_path.exists():
        try:
            state = json.loads(state_path.read_text())
        except json.JSONDecodeError:
            state = {}
        if state.get("ids_digest") != ids_digest:
            print("checkpoint does not match the frozen ID list; ignoring it",
                  file=sys.stderr)
        elif state.get("written") != len(seen):
            # The authority is the output file, never the checkpoint.
            print(f"checkpoint says {state.get('written')} written, the index holds "
                  f"{len(seen)}. Trusting the index.", file=sys.stderr)

    todo = [p for p in ids if p not in seen]
    if seen:
        print(f"resuming: {len(seen):,} already in the index, {len(todo):,} to fetch")

    # ---- fetch ----------------------------------------------------------
    missing, malformed_total = [], 0
    with open_out(out_path, "a" if seen else "w") as fh:
        for start in range(0, len(todo), batch):
            chunk = todo[start:start + batch]
            records, malformed = efetch_ids(chunk, throttle)
            malformed_total += malformed

            returned = {r["pmid"] for r in records}
            absent = [p for p in chunk if p not in returned]
            if absent:
                # One retry: a short response is usually transient.
                retry_records, retry_malformed = efetch_ids(absent, throttle)
                malformed_total += retry_malformed
                records.extend(retry_records)
                returned |= {r["pmid"] for r in retry_records}
                absent = [p for p in chunk if p not in returned]

            if returned.difference(chunk):
                raise HarvestError("unexpected PMID in EFetch response")
            for rec in records:
                if rec["pmid"] in seen:
                    continue
                seen.add(rec["pmid"])
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

            fh.flush()
            os.fsync(fh.fileno() if hasattr(fh, "fileno") else fh.myfileobj.fileno())

            if absent:
                missing.extend(absent)
                print(f"  {len(absent)} record(s) requested and not returned: "
                      f"{', '.join(absent[:5])}{'...' if len(absent) > 5 else ''}",
                      file=sys.stderr)

            write_json_atomic(state_path, {
                "query": query_key,
                "ids_digest": ids_digest,
                "expected": len(ids),
                "written": len(seen),
                "missing": len(missing),
                "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            })
            pct = 100 * len(seen) / len(ids) if ids else 100
            print(f"  {len(seen):,}/{len(ids):,} ({pct:.1f}%) written", flush=True)

    # ---- reconcile -------------------------------------------------------
    written = len(seen)
    on_disk, _, damaged = read_index(out_path)
    if damaged or set(on_disk) != seen or len(on_disk) != written:
        raise HarvestError(
            f"checkpoint and output disagree after the run: counted {written}, "
            f"the index holds {len(set(on_disk))}")

    if malformed_total:
        print(f"\n{malformed_total:,} returned record(s) had no usable PMID and "
              f"could not be indexed", file=sys.stderr)

    if missing:
        write_json_atomic(missing_path, {
            "query": query_key, "ids_digest": ids_digest,
            "expected": len(ids), "written": written,
            "missing_count": len(missing), "missing_pmids": missing,
        })
        raise HarvestError(
            f"INCOMPLETE: {written:,} of {len(ids):,} records written, "
            f"{len(missing):,} requested PMIDs never returned. "
            f"Listed in {missing_path.name}. Rerun to retry only those.")

    if written != len(ids):
        raise HarvestError(
            f"INCOMPLETE: expected {len(ids):,} records, wrote {written:,}, "
            f"with nothing recorded as missing. Refusing to report success.")

    missing_path.unlink(missing_ok=True)
    print(f"done: {written:,} records in {out_path}")
    print(f"complete: every one of the {len(ids):,} frozen PMIDs is in the index")
    return total, written


def efetch_ids(pmids, throttle):
    """Fetch an explicit list of PMIDs. -> (records, malformed_count)."""
    if not pmids:
        return [], 0
    xml_bytes = fetch("efetch.fcgi", {
        "db": "pubmed", "id": ",".join(pmids), "retmode": "xml",
    }, throttle)
    return parse_batch(xml_bytes)


def verify(out_path, throttle=None):
    """Recheck a finished index against its frozen list and the live count."""
    throttle = throttle or Throttle(10 if os.environ.get("NCBI_API_KEY") else 3)
    out_path = Path(out_path)
    ids_path = Path(str(out_path) + ".ids.json.gz")
    if not ids_path.exists():
        raise HarvestError(f"no frozen ID list at {ids_path}")
    with gzip.open(ids_path, "rt", encoding="utf-8") as fh:
        frozen = json.load(fh)

    ids = set(validated_ids(frozen))
    on_disk, _, truncated = read_index(out_path)
    have = set(on_disk)

    print(f"frozen list:  {len(ids):,} PMIDs, retrieved {frozen['retrieved_at']}")
    print(f"index holds:  {len(have):,} unique records "
          f"({len(on_disk) - len(have):,} duplicate line(s))")
    if truncated:
        print("index is TRUNCATED: the final record is incomplete")

    missing = ids - have
    extra = have - ids
    print(f"missing:      {len(missing):,}")
    print(f"not in list:  {len(extra):,}")

    q = frozen["query"]
    base = {"db": "pubmed", "term": q["term"], "retmax": 0}
    if q.get("mindate") or q.get("maxdate"):
        base.update({"datetype": "pdat",
                     "mindate": q.get("mindate") or "1780",
                     "maxdate": q.get("maxdate") or "3000"})
    root = parse_xml(fetch("esearch.fcgi", base, throttle), "esearch recount")
    live = count_of(root)
    drift = live - frozen["esearch_count"]
    print(f"live count:   {live:,} (frozen at {frozen['esearch_count']:,}, "
          f"drift {drift:+,})")
    if drift:
        print("  The result set has changed since the harvest. The index still "
              "describes the frozen set, which is what the review is built on; "
              "report both numbers rather than silently re-harvesting.")

    ok = not missing and not extra and not truncated and len(on_disk) == len(have)
    print("\nVERIFIED" if ok else "\nNOT VERIFIED")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", choices=sorted(PRESETS))
    ap.add_argument("--query", help="PubMed query, if not using a preset")
    ap.add_argument("--out", help="output path; .gz is compressed")
    ap.add_argument("--from", dest="mindate", help="earliest publication year")
    ap.add_argument("--to", dest="maxdate", help="latest publication year")
    ap.add_argument("--batch", type=int, default=DEFAULT_BATCH,
                    help=f"records per EFetch request (max {EFETCH_MAX:,})")
    ap.add_argument("--limit", type=int, help="stop after this many, for testing")
    ap.add_argument("--dry-run", action="store_true", help="report the count and stop")
    ap.add_argument("--verify", action="store_true",
                    help="recheck an existing index against its frozen ID list")
    args = ap.parse_args()

    if args.preset:
        p = PRESETS[args.preset]
        term, maxdate = p["term"], p["maxdate"]
        out = args.out or str(ROOT / p["out"])
        mindate = args.mindate
    elif args.query:
        term, mindate, maxdate = args.query, args.mindate, args.maxdate
        out = args.out or str(ROOT / "data/index/custom.jsonl.gz")
    else:
        ap.error("give --preset or --query")

    try:
        if args.verify:
            return verify(out)
        harvest(term, out, mindate=mindate, maxdate=maxdate,
                batch=args.batch, limit=args.limit,
                dry_run=args.dry_run)
    except HarvestError as exc:
        print(f"\nharvest failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
