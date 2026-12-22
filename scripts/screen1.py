#!/usr/bin/env python3
"""Pass 1: structural screening. No judgment, no model, no reading.

Takes a harvested index and sorts every record into kept or excluded, with a
reason recorded for each. Deterministic: the same index and the same rules file
give the same answer, so anyone can rerun it and land in the same place.

    python3 scripts/screen1.py data/index/antibacterial_to_1980.jsonl.gz
    python3 scripts/screen1.py <index> --sample 5000        # marked as a sample
    python3 scripts/screen1.py <index> --follows <run-id>   # link to a prior run

Each run writes a NEW directory under data/screen_runs/, named for its start
time, the rules digest and whether it was a sample. Nothing is ever overwritten,
because the protocol promises before-and-after counts and a preserved decision
log, and fixed filenames in a gitignored directory kept neither.

    data/screen_runs/<run-id>/manifest.json   input, rules, code revision, counts
    data/screen_runs/<run-id>/summary.json    counts for the flow diagram
    data/screen_runs/<run-id>/decisions.csv   pmid, decision, reason -- the audit trail
    data/screen_runs/<run-id>/records/        kept and excluded bodies (gitignored)

Recall-first by design. A record is excluded only on an explicit signal; a
record that matches nothing at all is kept. Keeping junk is cheap, losing a real
compound is not.

ORDERING, AND WHY IT CHANGED
----------------------------
The protocol promises that a compound in the extraction table is never excluded,
whatever else the record says. The previous implementation applied the
publication window first, so an out-of-window record naming a tracked compound
was excluded before protection was ever consulted -- and the extraction table
itself holds an out-of-window compound. Protection now runs first.

That does not make an out-of-window record eligible. It is kept, and marked
`control_out_of_window`, which is reported separately and enters no review
denominator. Keeping a record and counting it are different decisions, and
pass 1 now records them in different fields.
"""

import argparse
import csv
import gzip
import hashlib
import json
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RULES = ROOT / "data" / "screen_rules.json"
RUNS_DIR = ROOT / "data" / "screen_runs"

OUT_OF_WINDOW = "out_of_window"
CLINICAL_ONLY = "clinical_only"
METHODS_ONLY = "methods_only"
IN_USE_COMPOUND = "in_use_compound"

KEPT_DISCOVERY = "discovery_signal"
KEPT_PROTECTED = "protected_compound"
KEPT_PROTECTED_OOW = "protected_compound_out_of_window"
KEPT_WATCHLIST = "watchlist_compound"
KEPT_NO_SIGNAL = "no_exclusion_signal"

# Which population a kept record belongs to. Kept is not the same as eligible.
POP_REVIEW = "review_population"
POP_CONTROL_OOW = "control_out_of_window"


def open_maybe_gz(path, mode="rt"):
    path = str(path)
    if path.endswith(".gz"):
        return gzip.open(path, mode, encoding="utf-8")
    return open(path, mode.replace("t", ""), encoding="utf-8")


def sha256_file(path, limit=None):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def compile_terms(terms):
    # Word-boundary match so "mold" does not fire inside "molded" and
    # "penicillin" does not fire inside "penicillinase".
    return [(t.lower(), re.compile(r"\b" + re.escape(t.lower()) + r"\b")) for t in terms]


def load_rules(path):
    raw = Path(path).read_bytes()
    rules = json.loads(raw.decode("utf-8"))
    digest = hashlib.sha256(raw).hexdigest()[:12]

    compiled = {}
    for key in ("discovery_signals", "clinical_only_signals",
                "methods_only_signals", "in_use_compounds", "watchlist_compounds"):
        compiled[key] = compile_terms(rules.get(key, []))

    # Protection is an explicit name -> terms map, so a match can name the
    # compound it protected rather than a term that merely overlapped.
    identity = []
    for compound, terms in (rules.get("compound_identity") or {}).items():
        identity.append((compound, compile_terms(terms)))
    compiled["compound_identity"] = identity
    return rules, compiled, digest


def haystack(rec):
    """Everything a pass-1 rule may look at: title, abstract, MeSH, journal.

    Use available fields regardless of publication date.
    """
    parts = [rec.get("title") or "", rec.get("abstract") or "", rec.get("journal") or ""]
    parts.extend(rec.get("mesh") or [])
    return " \u00b7 ".join(p for p in parts if p).lower()


def first_match(pairs, text):
    for term, pat in pairs:
        if pat.search(text):
            return term
    return None


def protected_match(identity, text):
    """-> (compound, term) for the first tracked compound the record names."""
    for compound, pairs in identity:
        term = first_match(pairs, text)
        if term:
            return compound, term
    return None, None


def in_window(rec, window):
    """-> (inside, note). A missing year is governed by the rules file."""
    year = rec.get("year")
    if year is None:
        return bool(window.get("keep_missing_year", True)), "no year"
    return (window["from"] <= year <= window["to"]), str(year)


def decide(rec, rules, compiled):
    """-> (decision, reason, matched, population, protected_compound).

    decision is 'keep' or 'exclude'. population is only meaningful when kept.
    """
    text = haystack(rec)
    window = rules["window"]
    inside, year_note = in_window(rec, window)

    # 1. A compound in the extraction table is never excluded, whatever else the
    #    record says -- including its publication year. This is checked FIRST so
    #    that the protocol's promise actually holds.
    compound, term = protected_match(compiled["compound_identity"], text)
    if compound:
        if inside:
            return "keep", KEPT_PROTECTED, term, POP_REVIEW, compound
        return "keep", KEPT_PROTECTED_OOW, f"{term} ({year_note})", POP_CONTROL_OOW, compound

    # 2. The watchlist: named in the literature, not yet in the table.
    watch = first_match(compiled["watchlist_compounds"], text)
    if watch:
        if inside:
            return "keep", KEPT_WATCHLIST, watch, POP_REVIEW, ""
        return "keep", KEPT_PROTECTED_OOW, f"{watch} ({year_note})", POP_CONTROL_OOW, ""

    # 3. Everything else is subject to the window.
    if not inside:
        return "exclude", OUT_OF_WINDOW, year_note, "", ""

    # 4. A discovery signal outranks the exclusions below: a paper on the
    #    isolation of a compound is in scope even if it also reports treating
    #    patients with it.
    discovery = first_match(compiled["discovery_signals"], text)
    if discovery:
        return "keep", KEPT_DISCOVERY, discovery, POP_REVIEW, ""

    for key, reason in (("in_use_compounds", IN_USE_COMPOUND),
                        ("clinical_only_signals", CLINICAL_ONLY),
                        ("methods_only_signals", METHODS_ONLY)):
        hit = first_match(compiled[key], text)
        if hit:
            return "exclude", reason, hit, "", ""

    return "keep", KEPT_NO_SIGNAL, "", POP_REVIEW, ""


def code_revision():
    try:
        out = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(ROOT),
                             capture_output=True, text=True, timeout=10)
        rev = out.stdout.strip() if out.returncode == 0 else ""
        dirty = subprocess.run(["git", "status", "--porcelain"], cwd=str(ROOT),
                               capture_output=True, text=True, timeout=10)
        if dirty.returncode:
            return "unknown"
        return (rev + ("-dirty" if dirty.stdout.strip() else "")) or "unknown"
    except Exception:                                   # noqa: BLE001
        return "unknown"


def make_run_dir(rules_digest, sample, runs_dir=RUNS_DIR):
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    kind = f"sample{sample}" if sample else "complete"
    run_id = f"{stamp}-{rules_digest}-{kind}"
    path = Path(runs_dir) / run_id
    if path.exists():
        raise SystemExit(f"run directory already exists: {path}\n"
                         f"Refusing to overwrite a previous run's audit record.")
    (path / "records").mkdir(parents=True)
    return run_id, path


def run(index_path, rules_path=DEFAULT_RULES, runs_dir=RUNS_DIR, sample=None,
        follows=None):
    rules, compiled, digest = load_rules(rules_path)
    index_path = Path(index_path)
    rules_version = f"{rules['version']}+{digest}"

    if sample is not None and sample <= 0:
        raise ValueError("sample must be positive")
    revision = code_revision()
    if follows and not sample:
        if Path(follows).name != follows or not follows:
            raise ValueError("invalid predecessor ID")
        prior = json.loads((Path(runs_dir) / follows / "manifest.json").read_text())
        if prior.get("is_sample") is not False:
            raise ValueError("a sample cannot be the baseline for a complete run")
    run_id, out_dir = make_run_dir(digest, sample, runs_dir)
    rec_dir = out_dir / "records"

    kept_path = rec_dir / "pass1_kept.jsonl.gz"
    excl_path = rec_dir / "pass1_excluded.jsonl.gz"
    dec_path = out_dir / "decisions.csv"
    sum_path = out_dir / "summary.json"
    man_path = out_dir / "manifest.json"

    counts, reasons, populations = Counter(), Counter(), Counter()
    by_decade, kept_by_decade = Counter(), Counter()
    protected_seen = Counter()
    kept_title_only = kept_total = 0

    with open_maybe_gz(index_path) as src, \
         open_maybe_gz(kept_path, "wt") as kept_fh, \
         open_maybe_gz(excl_path, "wt") as excl_fh, \
         open(dec_path, "w", newline="", encoding="utf-8") as dec_fh:

        writer = csv.writer(dec_fh)
        writer.writerow(["pmid", "year", "decision", "reason", "matched",
                         "population", "protected_compound", "rules_version"])

        for n, line in enumerate(src):
            line = line.strip()
            if not line:
                continue
            if sample and n >= sample:
                break
            rec = json.loads(line)

            decision, reason, matched, population, compound = decide(rec, rules, compiled)
            counts[decision] += 1
            reasons[f"{decision}:{reason}"] += 1
            if population:
                populations[population] += 1
            if compound:
                protected_seen[compound] += 1
            if rec.get("year"):
                by_decade[(rec["year"] // 10) * 10] += 1

            writer.writerow([rec.get("pmid"), rec.get("year"), decision, reason,
                             matched, population, compound, rules_version])

            if decision == "keep":
                kept_total += 1
                rec["why_kept"] = reason
                rec["matched"] = matched
                rec["population"] = population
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
        "run_id": run_id,
        "is_sample": bool(sample),
        "sample_size": sample,
        "index": str(index_path),
        "rules_version": rules_version,
        "total": total,
        "kept": counts["keep"],
        "excluded": counts["exclude"],
        "kept_fraction": round(counts["keep"] / total, 4) if total else 0,
        "kept_review_population": populations.get(POP_REVIEW, 0),
        "kept_out_of_window_controls": populations.get(POP_CONTROL_OOW, 0),
        "kept_title_only": kept_title_only,
        "kept_needing_human_title_screen": kept_title_only,
        "reasons": dict(sorted(reasons.items())),
        "protected_compounds_matched": dict(sorted(protected_seen.items())),
        "by_decade": {str(k): v for k, v in sorted(by_decade.items())},
        "kept_by_decade": {str(k): v for k, v in sorted(kept_by_decade.items())},
    }
    sum_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    manifest = {
        "run_id": run_id,
        "executed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "is_sample": bool(sample),
        "sample_size": sample,
        "follows_run": follows,
        "input": {
            "path": str(index_path),
            "sha256": sha256_file(index_path),
            "bytes": index_path.stat().st_size,
        },
        "rules": {
            "path": str(Path(rules_path).relative_to(ROOT)
                        if Path(rules_path).is_relative_to(ROOT) else rules_path),
            "version": rules["version"],
            "sha256": hashlib.sha256(Path(rules_path).read_bytes()).hexdigest(),
            "digest_short": digest,
        },
        "code_revision": revision,
        "screen_sha256": sha256_file(Path(__file__)),
        "release_candidate": not sample and revision != "unknown" and not revision.endswith("-dirty"),
        "counts": {
            "total": total,
            "kept": counts["keep"],
            "excluded": counts["exclude"],
            "kept_review_population": populations.get(POP_REVIEW, 0),
            "kept_out_of_window_controls": populations.get(POP_CONTROL_OOW, 0),
        },
        "exclusion_reasons": {k.split(":", 1)[1]: v for k, v in sorted(reasons.items())
                              if k.startswith("exclude:")},
        "decision_log": "decisions.csv",
        "record_payloads": "records/ (gitignored: large, and may carry restricted text)",
    }
    man_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    label = f"SAMPLE of the first {sample:,} records" if sample else "COMPLETE run"
    print(f"{label}")
    print(f"run id: {run_id}")
    if follows:
        print(f"follows: {follows}")
    print(f"\n{total:,} records in")
    print(f"  kept     {counts['keep']:,}")
    print(f"  excluded {counts['exclude']:,}")
    if total:
        print(f"  kept {100*counts['keep']/total:.1f}% of the pile")
    print(f"\n  of the kept: {populations.get(POP_REVIEW,0):,} in the review population, "
          f"{populations.get(POP_CONTROL_OOW,0):,} out-of-window control(s)")
    print("\nReasons")
    for key, n in sorted(reasons.items(), key=lambda kv: -kv[1]):
        print(f"  {n:>8,}  {key}")
    if kept_total:
        print(f"\nOf the kept records, {kept_title_only:,} "
              f"({100*kept_title_only/kept_total:.1f}%) have no abstract, so they can "
              f"only be screened on title.")
    if sample:
        print("\nThis was a SAMPLE. Its kept fraction is not the corpus kept fraction "
              "and must not be reported as one.")
    print(f"\nAudit record: {out_dir}")
    return summary


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("index", help="harvested .jsonl or .jsonl.gz")
    ap.add_argument("--rules", default=str(DEFAULT_RULES))
    ap.add_argument("--runs-dir", default=str(RUNS_DIR))
    ap.add_argument("--sample", type=int, help="screen only the first N records")
    ap.add_argument("--follows", help="run id this run supersedes, for a rules change")
    args = ap.parse_args()

    if not Path(args.index).exists():
        print(f"no such index: {args.index}\nRun scripts/harvest.py first.", file=sys.stderr)
        return 1
    run(args.index, args.rules, args.runs_dir, args.sample, args.follows)
    return 0


if __name__ == "__main__":
    sys.exit(main())
