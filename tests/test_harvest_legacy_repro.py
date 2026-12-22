#!/usr/bin/env python3
"""Faithful reproduction of the silent data loss in the pre-fix harvester.

    python3 tests/test_harvest_legacy_repro.py [--old /path/to/old_harvest.py]

Why this file exists separately from test_harvest_integrity.py: the old
harvester paged EFetch by numeric offset against the history server, and the
new one fetches an explicit ID list. A mock shaped for one is not a faithful
mock of the other. test_harvest_integrity.py drives the NEW protocol, so when
it is pointed at the old module most scenarios collapse into the empty-response
case and the comparison, while not wrong, proves less than it appears to.

This file mocks the OLD protocol exactly as the old code used it -- ESearch with
usehistory returning a Count, WebEnv and QueryKey, then EFetch by retstart and
retmax -- so the reproduction is of the real failure and not of an artefact of
the harness.

Reproduced on the reviewed commit fb019524:
    2 records match
    2/2 (100.0%) - 0 written
    done: 0 records
with the checkpoint reading done=2, total=2 and an exit status of 0. A later
resume reads that as a finished harvest and fetches nothing, for ever.
"""
import argparse
import gzip
import contextlib
import importlib.util
import io
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import harvest as new_harvest  # noqa: E402

ESEARCH = (b'<?xml version="1.0"?><eSearchResult><Count>2</Count>'
           b"<WebEnv>NCID_TEST</WebEnv><QueryKey>1</QueryKey>"
           b"<IdList><Id>1</Id><Id>2</Id></IdList></eSearchResult>")
EMPTY_SET = b'<?xml version="1.0"?><PubmedArticleSet></PubmedArticleSet>'


def legacy_fetch(path, params, throttle, attempts=5):
    """ESearch answers with a history handle; EFetch answers empty but valid."""
    if path.startswith("esearch"):
        return ESEARCH
    return EMPTY_SET


def load_module(path):
    spec = importlib.util.spec_from_file_location("old_harvest", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def exercise(mod, label):
    mod.fetch = legacy_fetch
    mod.Throttle.wait = lambda self: None
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "idx.jsonl.gz"
        buf = io.StringIO()
        err = None
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            try:
                result = mod.harvest("term", out, maxdate="1980", batch=200)
            except BaseException as exc:       # noqa: BLE001
                result, err = None, exc
        state_path = Path(str(out) + ".state.json")
        state = json.loads(state_path.read_text()) if state_path.exists() else None
        written = 0
        if out.exists():
            try:
                with gzip.open(out, "rt", encoding="utf-8") as fh:
                    written = sum(1 for l in fh if l.strip())
            except Exception:                  # noqa: BLE001
                written = -1
        print(f"--- {label}")
        for line in buf.getvalue().strip().splitlines():
            print(f"    | {line}")
        print(f"    records actually written : {written}")
        print(f"    checkpoint               : {state}")
        print(f"    raised                   : "
              f"{type(err).__name__ + ': ' + str(err) if err else 'nothing'}")
        return written, state, err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", help="path to the pre-fix harvest.py")
    args = ap.parse_args()

    failures = []

    if args.old:
        written, state, err = exercise(load_module(args.old), "BEFORE (pre-fix)")
        if err is not None:
            failures.append("the old implementation unexpectedly raised; "
                            "the reproduction may no longer be valid")
        elif written != 0 or not state or state.get("done") != 2:
            failures.append(f"did not reproduce the original failure: "
                            f"written={written} state={state}")
        else:
            print("    => reproduced: success reported, 0 records, checkpoint "
                  "claims done=2 of 2\n")

    written, state, err = exercise(new_harvest, "AFTER (this revision)")
    if err is None:
        failures.append("the fixed implementation still reports success on an "
                        "empty EFetch response")
    elif not isinstance(err, new_harvest.HarvestError) or "INCOMPLETE" not in str(err):
        failures.append(f"unexpected failure: {err}")
    elif written != 0:
        failures.append(f"fixed implementation wrote {written} records from an "
                        f"empty response")
    else:
        print("    => fixed: refuses to report a complete harvest\n")

    if failures:
        print(f"{len(failures)} failure(s):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("legacy reproduction behaves as expected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
