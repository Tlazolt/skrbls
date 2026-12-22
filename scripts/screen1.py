#!/usr/bin/env python3
"""Pass 1: structural screening. No judgment, no model, no reading.

Takes a harvested index and sorts every record into kept or excluded, with a
reason recorded for each. Deterministic: the same index and the same rules file
give the same answer, so anyone can rerun it and land in the same place.

    python3 scripts/screen1.py data/index/antibacterial_to_1980.jsonl.gz

Writes, next to the index:
    pass1_kept.jsonl.gz        records that survive, each with why_kept
    pass1_excluded.jsonl.gz    records that do not, each with why_excluded
    pass1_decisions.csv        pmid, decision, reason -- the audit trail
    pass1_summary.json         counts, for the paper's flow diagram

Recall-first by design. A record is excluded only on an explicit signal; a
record that matches nothing at all is kept. Keeping junk is cheap, losing a
real compound is not.
"""

import argparse
import csv
import gzip
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RULES = ROOT / "data" / "screen_rules.json"

# Exclusion reasons. Fixed set, so the counts add up in the flow diagram.
OUT_OF_WINDOW = "out_of_window"
CLINICAL_ONLY = "clinical_only"
METHODS_ONLY = "methods_only"
IN_USE_COMPOUND = "in_use_compound"

KEPT_DISCOVERY = "discovery_signal"
KEPT_PROTECTED = "protected_compound"
KEPT_NO_SIGNAL = "no_exclusion_signal"


def open_maybe_gz(path, mode="rt"):
    path = str(path)
    if path.endswith(".gz"):
        return gzip.open(path, mode, encoding="utf-8")
    return open(path, mode.replace("t", ""), encoding="utf-8")


def load_rules(path):
    rules = json.loads(Path(path).read_text(encoding="utf-8"))
    digest = hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]
    compiled = {}
    for key in ("discovery_signals", "clinical_only_signals", "methods_only_signals",
                "in_use_compounds", "never_exclude_compounds"):
        terms = rules.get(key, [])
        # Word-boundary match so "mold" does not fire inside "molded" and
        # "penicillin" does not fire inside "penicillinase".
        compiled[key] = [re.compile(r"\b" + re.escape(t.lower()) + r"\b") for t in terms]
    return rules, compiled, digest


def haystack(rec):
    """Everything a pass-1 rule may look at: title, abstract, MeSH, journal.

    For a pre-1966 record this is the title, the MeSH terms and the journal,
    and nothing else. That is the whole machine-readable record.
    """
    parts = [rec.get("title") or "", rec.get("abstract") or "", rec.get("journal") or ""]
    parts.extend(rec.get("mesh") or [])
    return " \u00b7 ".join(p for p in parts if p).lower()


def any_match(patterns, text):
    for p in patterns:
        if p.search(text):
            return p.pattern.strip("\\b").replace("\\", "")
    return None


def decide(rec, rules, compiled):
    """-> (decision, reason, matched_term). decision is 'keep' or 'exclude'."""
    text = haystack(rec)
    window = rules["window"]

    year = rec.get("year")
    if year is None:
        if not window.get("keep_missing_year", True):
            return "exclude", OUT_OF_WINDOW, "no year"
    elif year < window["from"] or year > window["to"]:
        return "exclude", OUT_OF_WINDOW, str(year)

    # A compound we are actively tracking is never excluded, whatever else the
    # record says. This is what stops a rule change from quietly dropping a
    # candidate already in the extraction table.
    protected = any_match(compiled["never_exclude_compounds"], text)
    if protected:
        return "keep", KEPT_PROTECTED, protected

    # A discovery signal outranks the exclusions below: a paper on the
    # isolation of a compound is in scope even if it also reports treating
    # patients with it.
    discovery = any_match(compiled["discovery_signals"], text)
    if discovery:
        return "keep", KEPT_DISCOVERY, discovery

    in_use = any_match(compiled["in_use_compounds"], text)
    if in_use:
        return "exclude", IN_USE_COMPOUND, in_use

    clinical = any_match(compiled["clinical_only_signals"], text)
    if clinical:
        return "exclude", CLINICAL_ONLY, clinical

    methods = any_match(compiled["methods_only_signals"], text)
    if methods:
        return "exclude", METHODS_ONLY, methods

    return "keep", KEPT_NO_SIGNAL, ""


def run(index_path, rules_path=DEFAULT_RULES, out_dir=None, sample=None):
    rules, compiled, digest = load_rules(rules_path)
    index_path = Path(index_path)
    out_dir = Path(out_dir) if out_dir else index_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    kept_path = out_dir / "pass1_kept.jsonl.gz"
    excl_path = out_dir / "pass1_excluded.jsonl.gz"
    dec_path = out_dir / "pass1_decisions.csv"
    sum_path = out_dir / "pass1_summary.json"

    counts = Counter()
    reasons = Counter()
    by_decade = Counter()
    kept_by_decade = Counter()
    kept_title_only = 0
    kept_total = 0

    with open_maybe_gz(index_path) as src, \
         open_maybe_gz(kept_path, "wt") as kept_fh, \
         open_maybe_gz(excl_path, "wt") as excl_fh, \
         open(dec_path, "w", newline="", encoding="utf-8") as dec_fh:

        writer = csv.writer(dec_fh)
        writer.writerow(["pmid", "year", "decision", "reason", "matched", "rules_version"])
        rules_version = f"{rules['version']}+{digest}"

        for n, line in enumerate(src):
            line = line.strip()
            if not line:
                continue
            if sample and n >= sample:
                break
            rec = json.loads(line)

            decision, reason, matched = decide(rec, rules, compiled)
            counts[decision] += 1
            reasons[f"{decision}:{reason}"] += 1
            if rec.get("year"):
                dec = (rec["year"] // 10) * 10
                by_decade[dec] += 1

            writer.writerow([rec.get("pmid"), rec.get("year"), decision, reason,
                             matched, rules_version])

            if decision == "keep":
                kept_total += 1
                rec["why_kept"] = reason
                rec["matched"] = matched
                kept_fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                if rec.get("year"):
                    kept_by_decade[(rec["year"] // 10) * 10] += 1
                if not rec.get("has_abstract"):
                    kept_title_only += 1
            else:
                rec["why_excluded"] = reason
                rec["matched"] = matched
                excl_fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    total = counts["keep"] + counts["exclude"]
    summary = {
        "index": str(index_path),
        "rules_version": f"{rules['version']}+{digest}",
        "total": total,
        "kept": counts["keep"],
        "excluded": counts["exclude"],
        "kept_fraction": round(counts["keep"] / total, 4) if total else 0,
        "kept_title_only": kept_title_only,
        "kept_needing_human_title_screen": kept_title_only,
        "reasons": dict(sorted(reasons.items())),
        "by_decade": {str(k): v for k, v in sorted(by_decade.items())},
        "kept_by_decade": {str(k): v for k, v in sorted(kept_by_decade.items())},
    }
    sum_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(f"{total:,} records in")
    print(f"  kept     {counts['keep']:,}")
    print(f"  excluded {counts['exclude']:,}")
    if total:
        print(f"  kept {100*counts['keep']/total:.1f}% of the pile")
    print("\nReasons")
    for key, n in sorted(reasons.items(), key=lambda kv: -kv[1]):
        print(f"  {n:>8,}  {key}")
    if kept_total:
        print(f"\nOf the kept records, {kept_title_only:,} "
              f"({100*kept_title_only/kept_total:.1f}%) have no abstract, so they can "
              f"only be screened on title.")
    print(f"\nAudit trail: {dec_path}")
    print(f"Summary:     {sum_path}")
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("index", help="harvested .jsonl or .jsonl.gz")
    ap.add_argument("--rules", default=str(DEFAULT_RULES))
    ap.add_argument("--out-dir")
    ap.add_argument("--sample", type=int, help="screen only the first N records")
    args = ap.parse_args()

    if not Path(args.index).exists():
        print(f"no such index: {args.index}\nRun scripts/harvest.py first.", file=sys.stderr)
        return 1
    run(args.index, args.rules, args.out_dir, args.sample)
    return 0


if __name__ == "__main__":
    sys.exit(main())
