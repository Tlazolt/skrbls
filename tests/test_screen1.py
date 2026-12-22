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

P_REVIEW = screen1.POP_REVIEW
P_CONTROL = screen1.POP_CONTROL_OOW

RECORDS = [
    # Real: pre-1966, title only, the co-discoverer's chemistry paper.
    {"pmid": "13445803", "year": 1957, "has_abstract": False,
     "title": "[Studies on homogenicity of albomycin].",
     "journal": "Biokhimiia", "mesh": ["Anti-Bacterial Agents", "Ferrichrome"],
     "_expect": ("keep", "protected_compound", P_REVIEW)},

    # Real: reads as a clinical paper, but names a tracked compound. Must survive.
    {"pmid": "13612023", "year": 1958, "has_abstract": False,
     "title": "[Clinical study of albomycin, colimycin and terramycin].",
     "journal": "Klinicheskaia meditsina", "mesh": ["Anti-Bacterial Agents", "Colistin"],
     "_expect": ("keep", "protected_compound", P_REVIEW)},

    # Real: the possible blocker itself.
    {"pmid": "5621071", "year": 1967, "has_abstract": False,
     "title": "[The inactivation of the antibiotic albomycin].",
     "journal": "Izvestiia Akademii nauk SSSR", "mesh": ["Anti-Bacterial Agents"],
     "_expect": ("keep", "protected_compound", P_REVIEW)},

    # REGRESSION. Real record, really in the extraction table, and the previous
    # implementation excluded it as out_of_window because the window was applied
    # before protection -- while CI reported the compound as protected.
    {"pmid": "2742419", "year": 1989, "has_abstract": True,
     "title": "[Eremomycin--a new antibiotic of the polycyclic glycopeptide group].",
     "abstract": "Eremomycin is a novel antibacterial antibiotic.",
     "journal": "Antibiotiki i khimioterapiia", "mesh": ["Anti-Bacterial Agents"],
     "_expect": ("keep", "protected_compound_out_of_window", P_CONTROL)},

    # REGRESSION. Same failure: out-of-window evidence about an in-window compound.
    {"pmid": "7287582", "year": 1981, "has_abstract": True,
     "title": "Water-soluble siomycin-A derivatives.",
     "abstract": "The peptide antibiotic siomycin-A was transformed into half-esters.",
     "journal": "The Journal of antibiotics", "mesh": [],
     "_expect": ("keep", "protected_compound_out_of_window", P_CONTROL)},

    # Watchlist compound: protected, not yet in the table.
    {"pmid": "900009", "year": 1963, "has_abstract": False,
     "title": "[On the antibiotic olivomycin].", "journal": "Antibiotiki", "mesh": [],
     "_expect": ("keep", "watchlist_compound", P_REVIEW)},

    # Ordinary clinical paper on a drug still in use. The bulk of what we cut.
    {"pmid": "900001", "year": 1962, "has_abstract": False,
     "title": "Treatment of patients with penicillin in lobar pneumonia.",
     "journal": "Br Med J", "mesh": ["Penicillins", "Pneumonia"],
     "_expect": ("exclude", "in_use_compound", "")},

    # A discovery paper that happens to mention an in-use drug as comparator.
    {"pmid": "900002", "year": 1955, "has_abstract": False,
     "title": "Isolation of a new antibiotic from Streptomyces, compared with streptomycin.",
     "journal": "J Antibiot", "mesh": ["Anti-Bacterial Agents"],
     "_expect": ("keep", "discovery_signal", P_REVIEW)},

    # Pure assay methodology.
    {"pmid": "900003", "year": 1958, "has_abstract": False,
     "title": "A spectrophotometric determination of antibiotic potency.",
     "journal": "Analyst", "mesh": [],
     "_expect": ("exclude", "methods_only", "")},

    # Case report.
    {"pmid": "900004", "year": 1951, "has_abstract": False,
     "title": "A case of agranulocytosis.", "journal": "Lancet", "mesh": [],
     "_expect": ("exclude", "clinical_only", "")},

    # Outside the window, nothing tracked named.
    {"pmid": "900005", "year": 1994, "has_abstract": True,
     "title": "Isolation of a new antibiotic.", "abstract": "A new compound.",
     "journal": "J Antibiot", "mesh": [],
     "_expect": ("exclude", "out_of_window", "")},

    # Matches nothing at all. Recall-first means this is kept, not dropped.
    {"pmid": "900006", "year": 1960, "has_abstract": False,
     "title": "Observations on an unnamed factor from soil.", "journal": "Nature", "mesh": [],
     "_expect": ("keep", "no_exclusion_signal", P_REVIEW)},

    # No year recorded -- kept by default, per the rules file.
    {"pmid": "900007", "year": None, "has_abstract": False,
     "title": "Antibiotic substance from a fungus.", "journal": "", "mesh": [],
     "_expect": ("keep", "discovery_signal", P_REVIEW)},

    # Word boundaries: "penicillinase" must not fire the penicillin rule.
    {"pmid": "900008", "year": 1959, "has_abstract": False,
     "title": "On penicillinase production by resistant strains.",
     "journal": "J Bacteriol", "mesh": [],
     "_expect": ("keep", "no_exclusion_signal", P_REVIEW)},
]


def main():
    rules, compiled, digest = screen1.load_rules(RULES)
    failures = []

    # Fixed examples independent of the rules vocabulary.
    for title, expected in [("Gramicidin-S", "keep"), ("Gramicidin D", "exclude")]:
        actual = screen1.decide({"title": title, "year": 1989}, rules, compiled)[0]
        if actual != expected:
            failures.append(f"{title}: {actual} instead of {expected}")

    for rec in RECORDS:
        want = rec["_expect"]
        decision, reason, matched, population, compound = screen1.decide(
            rec, rules, compiled)
        got = (decision, reason, population)
        if got != want:
            failures.append(
                f"pmid {rec['pmid']} ({rec['title'][:46]!r}): "
                f"wanted {want}, got {got} (matched {matched!r}, "
                f"compound {compound!r})")

    # A kept out-of-window control must never be counted as review population.
    for rec in RECORDS:
        d, reason, _, population, _ = screen1.decide(rec, rules, compiled)
        if reason == "protected_compound_out_of_window" and population == P_REVIEW:
            failures.append(f"pmid {rec['pmid']}: out-of-window control placed in the "
                            f"review population")

    # End-to-end: counts must reconcile, nothing may vanish, and a run must not
    # be able to overwrite a previous run's audit record.
    with tempfile.TemporaryDirectory() as tmp:
        idx = Path(tmp) / "index.jsonl"
        with idx.open("w", encoding="utf-8") as fh:
            for rec in RECORDS:
                fh.write(json.dumps({k: v for k, v in rec.items() if k != "_expect"}) + "\n")

        import io, contextlib
        runs = Path(tmp) / "runs"
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            summary = screen1.run(idx, RULES, runs_dir=runs)

        if summary["total"] != len(RECORDS):
            failures.append(f"total {summary['total']} != {len(RECORDS)} records in")
        if summary["kept"] + summary["excluded"] != summary["total"]:
            failures.append("kept + excluded does not equal total -- a record went missing")
        if (summary["kept_review_population"] + summary["kept_out_of_window_controls"]
                != summary["kept"]):
            failures.append("kept records do not split cleanly into population and controls")
        if summary["kept_out_of_window_controls"] != 2:
            failures.append(f"expected 2 out-of-window controls, got "
                            f"{summary['kept_out_of_window_controls']}")

        run_dir = runs / summary["run_id"]
        dec = (run_dir / "decisions.csv").read_text().strip().splitlines()
        if len(dec) != len(RECORDS) + 1:
            failures.append(f"audit trail has {len(dec)-1} rows for {len(RECORDS)} records")
        if digest not in dec[1]:
            failures.append("decisions are not stamped with the rules version")

        manifest = json.loads((run_dir / "manifest.json").read_text())
        for key in ("input", "rules", "code_revision", "executed_at", "counts",
                    "exclusion_reasons", "decision_log", "is_sample"):
            if key not in manifest:
                failures.append(f"manifest is missing '{key}'")
        if not manifest["input"].get("sha256"):
            failures.append("manifest does not record the input checksum")
        if not manifest["rules"].get("sha256"):
            failures.append("manifest does not record the rules checksum")

        # A sample run must be marked as one, and must land in its own directory.
        buf2 = io.StringIO()
        with contextlib.redirect_stdout(buf2):
            s2 = screen1.run(idx, RULES, runs_dir=runs, sample=3, follows=summary["run_id"])
        if not s2["is_sample"]:
            failures.append("sample run is not marked as a sample")
        if s2["run_id"] == summary["run_id"]:
            failures.append("a sample run reused the complete run's directory")
        if "sample" not in s2["run_id"]:
            failures.append(f"sample run id does not say so: {s2['run_id']}")
        m2 = json.loads((runs / s2["run_id"] / "manifest.json").read_text())
        if m2.get("follows_run") != summary["run_id"]:
            failures.append("manifest does not link to the preceding run")

        try:
            screen1.run(idx, RULES, runs_dir=runs, follows=s2["run_id"])
        except ValueError as err:
            if "sample cannot" not in str(err):
                raise
        else:
            failures.append("sample accepted as complete baseline")

        # The complete run's decision log must be untouched by the sample run.
        dec_after = (run_dir / "decisions.csv").read_text().strip().splitlines()
        if dec_after != dec:
            failures.append("the sample run overwrote the complete run's decision log")

    if failures:
        print(f"{len(failures)} failure(s):")
        for f in failures:
            print("  -", f)
        return 1

    kept = sum(1 for r in RECORDS if r["_expect"][0] == "keep")
    print(f"{len(RECORDS)} cases, all passed. {kept} kept, {len(RECORDS)-kept} excluded.")
    print("  every albomycin record survives, including the one that reads as clinical")
    print("  out-of-window records naming a tracked compound are KEPT as controls")
    print("    (eremomycin 1989 and the 1981 siomycin-A paper: both were excluded before)")
    print("  controls are reported separately and never as review population")
    print("  discovery signal outranks the in-use-compound exclusion")
    print("  'penicillinase' does not trip the 'penicillin' rule")
    print("  each run writes its own audit record; a sample cannot overwrite a complete run")
    return 0


if __name__ == "__main__":
    sys.exit(main())
