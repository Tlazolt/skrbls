#!/usr/bin/env python3
"""Check the extraction table and its vocabularies.

Run from the repo root:  python3 scripts/validate.py

WHAT "CLEAN" MEANS HERE
-----------------------
This script checks STRUCTURAL VALIDITY ONLY:
  - the CSVs parse with the exact expected header and field count
  - every coded value is in its vocabulary
  - selected incompatible state combinations are rejected
  - required evidence fields are present for the declared tier

It CANNOT check, and never asserts, that:
  - an identifier resolves to a real record
  - a quotation appears verbatim in the source it names
  - the quotation actually supports the claim beside it
  - a historical reason is correct

Those require a reader. A clean run means "the table is well formed and
internally consistent", never "the science is verified". The verification
counts it prints are the honest ones: see docs/citation-audit.md.
"""

import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANDIDATES = ROOT / "data" / "candidates.csv"
CODES = ROOT / "data" / "reason_codes.csv"
STATES = ROOT / "data" / "evidence_states.csv"

MAX_QUOTE_WORDS = 15

EXPECTED_HEADER = [
    "compound", "record_class", "extraction_status", "development_status",
    "evidence_availability", "reason_codes", "reason_evidence_tier",
    "reason_confidence", "blocker_still_holds", "harm_type", "route_around",
    "first_reported", "first_reported_source", "class_origin",
    "evidence_quote", "quote_source", "quote_supports",
    "source_primary", "source_secondary",
    "language_primary_publication", "language_decision_evidence",
    "language_source_consulted", "full_text_access", "translation_method",
    "language_barrier_documented", "recent_citations", "already_revived",
    "screen_status", "notes",
]

REQUIRED_NONEMPTY = ["compound", "record_class", "extraction_status",
                     "development_status", "evidence_availability",
                     "reason_evidence_tier", "reason_confidence", "screen_status"]

BLOCKER_VALUES = {"no", "partly", "yes", "unknown", ""}
STATUS_VALUES = {"not screened", "in", "out", "needs full text", ""}
YESNO = {"yes", "no", ""}

# Only this tier counts as a verified historical reason.
VERIFIED_TIER = "primary_documented"
# Tiers that may never carry a reason code.
NO_CODE_TIERS = {"not_established"}


def read_exact(path, expected_cols):
    """Read a CSV, failing loudly on a field-count mismatch on any row."""
    problems, rows, header = [], [], None
    with path.open(newline="", encoding="utf-8") as fh:
        for i, raw in enumerate(csv.reader(fh), start=1):
            if i == 1:
                header = raw
                if expected_cols and header != expected_cols:
                    extra = [c for c in header if c not in expected_cols]
                    missing = [c for c in expected_cols if c not in header]
                    problems.append(
                        f"{path.name}: header does not match the expected {len(expected_cols)} "
                        f"columns (extra: {extra or 'none'}; missing: {missing or 'none'})")
                continue
            if len(raw) != len(header):
                problems.append(
                    f"{path.name} line {i}: {len(raw)} fields, expected {len(header)} "
                    f"- an unquoted comma or a stray quote")
                continue
            rows.append(dict(zip(header, raw)))
    return header, rows, problems


def load_vocab():
    problems = []
    _, code_rows, p = read_exact(CODES, ["code", "label", "definition"])
    problems += p
    _, state_rows, p = read_exact(STATES, ["field", "value", "definition"])
    problems += p

    codes = [r["code"].strip() for r in code_rows]
    dupes = [c for c, n in Counter(codes).items() if n > 1]
    if dupes:
        problems.append(f"reason_codes.csv: duplicate code(s) {sorted(dupes)}")

    states = {}
    for r in state_rows:
        states.setdefault(r["field"].strip(), set()).add(r["value"].strip())
    for field, vals in states.items():
        pairs = [(r["field"].strip(), r["value"].strip()) for r in state_rows]
        d = [v for v, n in Counter(pairs).items() if n > 1]
        if d:
            problems.append(f"evidence_states.csv: duplicate entries {sorted(d)}")
            break
    return set(codes), states, problems


def main():
    problems = []
    codes, states, p = load_vocab()
    problems += p

    header, rows, p = read_exact(CANDIDATES, EXPECTED_HEADER)
    problems += p
    if not rows:
        print("\n".join(problems) or "no rows read")
        return 1

    seen = Counter(r["compound"].strip().lower() for r in rows)
    for name, n in seen.items():
        if n > 1:
            problems.append(f"candidates.csv: compound '{name}' appears {n} times")

    for i, row in enumerate(rows, start=2):
        name = (row.get("compound") or "").strip() or f"<unnamed row {i}>"
        g = lambda k: (row.get(k) or "").strip()

        for field in REQUIRED_NONEMPTY:
            if not g(field):
                problems.append(f"row {i} ({name}): required field '{field}' is empty")

        # -- vocabularies -------------------------------------------------
        for field in ("record_class", "extraction_status", "development_status",
                      "evidence_availability", "reason_evidence_tier", "reason_confidence"):
            v = g(field)
            if v and v not in states.get(field, set()):
                problems.append(
                    f"row {i} ({name}): {field} '{v}' is not in evidence_states.csv")

        row_codes = [c.strip() for c in g("reason_codes").split("|") if c.strip()]
        for c in row_codes:
            if c not in codes:
                problems.append(f"row {i} ({name}): reason code '{c}' is not a known code")
        if len(row_codes) != len(set(row_codes)):
            problems.append(f"row {i} ({name}): reason_codes repeats a code")

        if g("blocker_still_holds").lower() not in BLOCKER_VALUES:
            problems.append(f"row {i} ({name}): blocker_still_holds "
                            f"'{g('blocker_still_holds')}' is not allowed")
        if g("screen_status").lower() not in STATUS_VALUES:
            problems.append(f"row {i} ({name}): screen_status "
                            f"'{g('screen_status')}' is not allowed")
        if g("language_barrier_documented").lower() not in YESNO:
            problems.append(f"row {i} ({name}): language_barrier_documented must be "
                            f"yes, no or empty, not '{g('language_barrier_documented')}'")

        # -- quotations ---------------------------------------------------
        quote = g("evidence_quote")
        if len(quote.split()) > MAX_QUOTE_WORDS:
            problems.append(f"row {i} ({name}): evidence_quote is {len(quote.split())} "
                            f"words, the limit is {MAX_QUOTE_WORDS}")
        if quote and not g("quote_source"):
            problems.append(f"row {i} ({name}): a quote is given with no quote_source")
        if quote and not g("quote_supports"):
            problems.append(f"row {i} ({name}): a quote is given with no quote_supports - "
                            f"state what the quote does and does not establish")
        if g("quote_source") and not quote:
            problems.append(f"row {i} ({name}): quote_source is set with no quote")

        # -- tier / code consistency --------------------------------------
        tier = g("reason_evidence_tier")
        if row_codes and tier in NO_CODE_TIERS:
            problems.append(f"row {i} ({name}): reason_codes {row_codes} recorded at tier "
                            f"'{tier}', which may not carry a code")
        if row_codes and not tier:
            problems.append(f"row {i} ({name}): reason_codes given with no evidence tier")
        if tier == "inferred" and row_codes:
            problems.append(f"row {i} ({name}): an inferred reason may never be coded - "
                            f"record the inference in notes instead")

        availability = g("evidence_availability")
        if availability in {"not_searched", "not_located"} and g("development_status") == "never_exploited":
            problems.append(f"row {i}: a missing search result cannot establish non-exploitation")
        if tier == "secondary_reported" and (not row_codes or availability in {"not_searched", "not_located"}):
            problems.append(f"row {i}: missing secondary reason or inconsistent availability")
        if {"NONE", "NEVER"}.intersection(row_codes):
            problems.append(f"row {i}: legacy status codes belong in development_status, leave reasons blank")
        if tier == "not_established" and g("reason_confidence") != "none":
            problems.append(f"row {i}: confidence assigned to absent reason")
        if tier in {"secondary_reported", VERIFIED_TIER} and g("reason_confidence") == "none":
            problems.append(f"row {i}: assigned reason without confidence")
        if tier == VERIFIED_TIER and g("development_status") in {"undetermined", "never_exploited"}:
            problems.append(f"row {i}: no documented cessation for verified reason")
        if tier == VERIFIED_TIER and g("quote_source") not in g("source_primary"):
            problems.append(f"row {i}: quote source must appear in primary citation")

        # A verified reason needs primary evidence actually in hand.
        if tier == VERIFIED_TIER:
            if not row_codes:
                problems.append(f"row {i} ({name}): tier is {VERIFIED_TIER} with no reason code")
            if not g("source_primary"):
                problems.append(f"row {i} ({name}): tier is {VERIFIED_TIER} with no source_primary")
            if not quote:
                problems.append(f"row {i} ({name}): tier is {VERIFIED_TIER} with no evidence_quote")
            if g("evidence_availability") != "primary_examined":
                problems.append(
                    f"row {i} ({name}): tier is {VERIFIED_TIER} but evidence_availability is "
                    f"'{g('evidence_availability')}' - a reason cannot be primary-documented "
                    f"from a source nobody has read")
            if g("extraction_status") != "extracted":
                problems.append(
                    f"row {i} ({name}): tier is {VERIFIED_TIER} but extraction_status is "
                    f"'{g('extraction_status')}'")
        if tier == "secondary_reported" and not g("source_secondary"):
            problems.append(f"row {i} ({name}): secondary_reported with no source_secondary")

        if "TOX" in row_codes and not g("harm_type"):
            problems.append(f"row {i} ({name}): coded TOX with no harm_type")
        if "LANG" in row_codes and g("language_barrier_documented").lower() != "yes":
            problems.append(f"row {i} ({name}): coded LANG without "
                            f"language_barrier_documented = yes")

        # -- eligibility / screening consistency --------------------------
        cls = g("record_class")
        dev = g("development_status")
        status = g("screen_status").lower()

        if cls != "review_population" and status == "in":
            problems.append(f"row {i} ({name}): record_class '{cls}' cannot be screened 'in' - "
                            f"only the review population enters the candidate set")
        if cls == "out_of_window_control" and status not in {"out", "not screened"}:
            problems.append(f"row {i} ({name}): an out-of-window control must be 'out' "
                            f"or 'not screened', not '{status}'")
        if dev == "sustained_current_use" and cls == "review_population":
            problems.append(f"row {i} ({name}): development_status is sustained_current_use, "
                            f"which the exclusion criteria remove, but record_class is still "
                            f"review_population - resolve the eligibility question or reclassify")
        if dev == "revived_after_discontinuation" and cls == "review_population":
            problems.append(f"row {i} ({name}): revived compounds are proof cases - "
                            f"record_class should be revived_comparator")

        # -- gate judgments -----------------------------------------------
        if status == "in":
            if g("blocker_still_holds").lower() != "no":
                problems.append(f"row {i} ({name}): screened in, but blocker_still_holds is "
                                f"'{g('blocker_still_holds')}' - gate 1 is not cleared")
            if tier != VERIFIED_TIER:
                problems.append(f"row {i} ({name}): screened in at tier '{tier}' - a candidate "
                                f"cannot clear the gates on an unverified reason")

    # ---------------------------------------------------------------- report
    tiers = Counter((r.get("reason_evidence_tier") or "").strip() for r in rows)
    classes = Counter((r.get("record_class") or "").strip() for r in rows)
    extraction = Counter((r.get("extraction_status") or "").strip() for r in rows)
    verified = tiers.get(VERIFIED_TIER, 0)
    population = classes.get("review_population", 0)

    # Check only the current summary. Historical counts are deliberately preserved.
    expected = f"Pilot totals — {len(rows)} rows, {verified} verified, {tiers['secondary_reported']} secondary."
    for document in (ROOT / "README.md", ROOT / "docs/registration.md"):
        if [line for line in document.read_text(encoding="utf-8").splitlines()
                if line.startswith("Pilot totals —")] != [expected]:
            problems.append(f"{document.name} must contain exactly one line: {expected}")

    if problems:
        print(f"{len(problems)} problem(s):\n")
        for pr in problems:
            print(f"  - {pr}")
        return 1

    print(f"STRUCTURAL CHECK PASSED: {len(rows)} row(s), {len(codes)} reason code(s).")
    print("  The table passed the implemented field and consistency checks.")
    print("  It says nothing about whether any citation or quotation is real.\n")
    print("Record class:      " + ", ".join(f"{k}={v}" for k, v in sorted(classes.items())))
    print("Extraction status: " + ", ".join(f"{k}={v}" for k, v in sorted(extraction.items())))
    print("Evidence tier:     " + ", ".join(f"{k}={v}" for k, v in sorted(tiers.items())))
    print(f"\nVERIFIED historical reasons (primary source examined): {verified}")
    print(f"Reasons reported by a secondary source only:            "
          f"{tiers.get('secondary_reported', 0)}")
    print(f"Rows in the review population:                          {population}")
    if verified == 0:
        print("\nNo reason in this table is yet verified against a primary source.")
        print("See docs/citation-audit.md for the status of the pilot.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
