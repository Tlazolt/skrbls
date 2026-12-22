#!/usr/bin/env python3
"""Offline tests for pass-1 screening, built from real records found during the
first extraction pass plus the cases most likely to go wrong.

    python3 tests/test_screen1.py
"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import screen1  # noqa: E402

RULES = Path(__file__).resolve().parent.parent / "data" / "screen_rules.json"

RECORDS = [
    # Real: pre-1966, title only, the co-discoverer's chemistry paper.
    {"pmid": "13445803", "year": 1957, "has_abstract": False,
     "title": "[Studies on homogenicity of albomycin].",
     "journal": "Biokhimiia", "mesh": ["Anti-Bacterial Agents", "Ferrichrome"],
     "_expect": ("keep", "protected_compound")},

    # Real: reads as a clinical paper, but names a tracked compound. Must survive.
    {"pmid": "13612023", "year": 1958, "has_abstract": False,
     "title": "[Clinical study of albomycin, colimycin and terramycin].",
     "journal": "Klinicheskaia meditsina", "mesh": ["Anti-Bacterial Agents", "Colistin"],
     "_expect": ("keep", "protected_compound")},

    # Real: the possible blocker itself.
    {"pmid": "5621071", "year": 1967, "has_abstract": False,
     "title": "[The inactivation of the antibiotic albomycin].",
     "journal": "Izvestiia Akademii nauk SSSR", "mesh": ["Anti-Bacterial Agents"],
     "_expect": ("keep", "protected_compound")},

    # Ordinary clinical paper on a drug still in use. The bulk of what we cut.
    {"pmid": "900001", "year": 1962, "has_abstract": False,
     "title": "Treatment of patients with penicillin in lobar pneumonia.",
     "journal": "Br Med J", "mesh": ["Penicillins", "Pneumonia"],
     "_expect": ("exclude", "in_use_compound")},

    # A discovery paper that happens to mention an in-use drug as comparator.
    # Discovery must outrank the in-use exclusion or we lose real compounds.
    {"pmid": "900002", "year": 1955, "has_abstract": False,
     "title": "Isolation of a new antibiotic from Streptomyces, compared with streptomycin.",
     "journal": "J Antibiot", "mesh": ["Anti-Bacterial Agents"],
     "_expect": ("keep", "discovery_signal")},

    # Pure assay methodology.
    {"pmid": "900003", "year": 1958, "has_abstract": False,
     "title": "A spectrophotometric determination of antibiotic potency.",
     "journal": "Analyst", "mesh": [],
     "_expect": ("exclude", "methods_only")},

    # Case report.
    {"pmid": "900004", "year": 1951, "has_abstract": False,
     "title": "A case of agranulocytosis.", "journal": "Lancet", "mesh": [],
     "_expect": ("exclude", "clinical_only")},

    # Outside the window.
    {"pmid": "900005", "year": 1994, "has_abstract": True,
     "title": "Isolation of a new antibiotic.", "journal": "J Antibiot", "mesh": [],
     "_expect": ("exclude", "out_of_window")},

    # Matches nothing at all. Recall-first means this is kept, not dropped.
    {"pmid": "900006", "year": 1960, "has_abstract": False,
     "title": "Observations on an unnamed factor from soil.", "journal": "Nature", "mesh": [],
     "_expect": ("keep", "no_exclusion_signal")},

    # No year recorded -- kept by default, per the rules file.
    {"pmid": "900007", "year": None, "has_abstract": False,
     "title": "Antibiotic substance from a fungus.", "journal": "", "mesh": [],
     "_expect": ("keep", "discovery_signal")},

    # Word boundaries: "penicillinase" must not fire the penicillin rule, and
    # this record has no other signal, so it should fall through to kept.
    {"pmid": "900008", "year": 1959, "has_abstract": False,
     "title": "On penicillinase production by resistant strains.",
     "journal": "J Bacteriol", "mesh": [],
     "_expect": ("keep", "no_exclusion_signal")},
]


def main():
    rules, compiled, digest = screen1.load_rules(RULES)
    failures = []

    for rec in RECORDS:
        want_decision, want_reason = rec["_expect"]
        got_decision, got_reason, matched = screen1.decide(rec, rules, compiled)
        if (got_decision, got_reason) != (want_decision, want_reason):
            failures.append(
                f"pmid {rec['pmid']} ({rec['title'][:48]!r}): "
                f"wanted {want_decision}/{want_reason}, got {got_decision}/{got_reason}"
                f" (matched {matched!r})")

    # End-to-end: counts must reconcile, and nothing may vanish.
    with tempfile.TemporaryDirectory() as tmp:
        idx = Path(tmp) / "index.jsonl"
        with idx.open("w", encoding="utf-8") as fh:
            for rec in RECORDS:
                fh.write(json.dumps({k: v for k, v in rec.items() if k != "_expect"}) + "\n")

        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            summary = screen1.run(idx, RULES, out_dir=tmp)

        if summary["total"] != len(RECORDS):
            failures.append(f"total {summary['total']} != {len(RECORDS)} records in")
        if summary["kept"] + summary["excluded"] != summary["total"]:
            failures.append("kept + excluded does not equal total -- a record went missing")

        dec = (Path(tmp) / "pass1_decisions.csv").read_text().strip().splitlines()
        if len(dec) != len(RECORDS) + 1:
            failures.append(f"audit trail has {len(dec)-1} rows for {len(RECORDS)} records")
        if digest not in dec[1]:
            failures.append("decisions are not stamped with the rules version")

    if failures:
        print(f"{len(failures)} failure(s):")
        for f in failures:
            print("  -", f)
        return 1

    kept = sum(1 for r in RECORDS if r["_expect"][0] == "keep")
    print(f"{len(RECORDS)} cases, all passed. {kept} kept, {len(RECORDS)-kept} excluded.")
    print("  every albomycin record survives, including the one that reads as clinical")
    print("  discovery signal outranks the in-use-compound exclusion")
    print("  'penicillinase' does not trip the 'penicillin' rule")
    return 0


if __name__ == "__main__":
    sys.exit(main())
