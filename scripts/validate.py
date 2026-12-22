#!/usr/bin/env python3
"""Check candidates.csv against the controlled vocabulary and the gate logic.

Run from the repo root:  python3 scripts/validate.py
Exits non-zero if anything is wrong, so it can sit in CI later.
"""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANDIDATES = ROOT / "data" / "candidates.csv"
CODES = ROOT / "data" / "reason_codes.csv"

BLOCKER_VALUES = {"no", "partly", "yes", "unknown", ""}
STATUS_VALUES = {"not screened", "in", "out", "needs full text", ""}
MAX_QUOTE_WORDS = 15


def load_codes():
    with CODES.open(newline="", encoding="utf-8") as fh:
        return {row["code"].strip() for row in csv.DictReader(fh)}


def main():
    codes = load_codes()
    problems = []

    with CANDIDATES.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)

    for n, row in enumerate(rows, start=2):  # row 1 is the header
        name = (row.get("compound") or "").strip() or f"<unnamed row {n}>"

        code = (row.get("why_shelved") or "").strip()
        if code and code not in codes:
            problems.append(f"row {n} ({name}): why_shelved '{code}' is not a known code")

        blocker = (row.get("blocker_still_holds") or "").strip().lower()
        if blocker not in BLOCKER_VALUES:
            problems.append(f"row {n} ({name}): blocker_still_holds '{blocker}' is not allowed")

        status = (row.get("screen_status") or "").strip().lower()
        if status not in STATUS_VALUES:
            problems.append(f"row {n} ({name}): screen_status '{status}' is not allowed")

        quote = (row.get("evidence_quote") or "").strip()
        if len(quote.split()) > MAX_QUOTE_WORDS:
            problems.append(
                f"row {n} ({name}): evidence_quote is {len(quote.split())} words, keep it under {MAX_QUOTE_WORDS}"
            )
        if code and code != "NONE" and not quote:
            problems.append(f"row {n} ({name}): code '{code}' given with no supporting quote")

        if code == "TOX" and not (row.get("harm_type") or "").strip():
            problems.append(f"row {n} ({name}): coded TOX with no harm_type")

        if status == "in" and blocker in {"yes", "unknown"}:
            problems.append(
                f"row {n} ({name}): screened in, but the blocker is '{blocker}' — gate 1 not cleared"
            )

    if problems:
        print(f"{len(problems)} problem(s) in {CANDIDATES.name}:\n")
        for p in problems:
            print(f"  - {p}")
        return 1

    print(f"{len(rows)} row(s) checked, all clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
