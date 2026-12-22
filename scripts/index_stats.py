#!/usr/bin/env python3
"""Summarise a harvested index: records by decade and language, and how many
carry an abstract — the number that decides how much can be screened by machine.

    python3 scripts/index_stats.py data/index/antibacterial_to_1980.jsonl.gz
"""
import gzip
import json
import sys
from collections import Counter


def load(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                yield json.loads(line)


def main(paths):
    if not paths:
        print(__doc__)
        return 1

    total = 0
    decades, languages, journals = Counter(), Counter(), Counter()
    with_abstract = 0
    abstract_by_decade = Counter()
    no_year = 0

    for path in paths:
        for rec in load(path):
            total += 1
            year = rec.get("year")
            if year:
                dec = (year // 10) * 10
                decades[dec] += 1
            else:
                no_year += 1
            for lang in rec.get("languages") or ["unknown"]:
                languages[lang] += 1
            if rec.get("journal"):
                journals[rec["journal"]] += 1
            if rec.get("has_abstract"):
                with_abstract += 1
                if year:
                    abstract_by_decade[(year // 10) * 10] += 1

    if not total:
        print("no records found")
        return 1

    print(f"{total:,} records\n")

    print("By decade          records   with abstract")
    for dec in sorted(decades):
        n = decades[dec]
        a = abstract_by_decade[dec]
        print(f"  {dec}s{' ':>10}{n:>8,}   {a:>8,} ({100*a/n:.0f}%)")
    if no_year:
        print(f"  no year{' ':>6}{no_year:>8,}")

    print(f"\nWith an abstract: {with_abstract:,} ({100*with_abstract/total:.1f}%)")
    print(f"Title only:       {total-with_abstract:,} ({100*(total-with_abstract)/total:.1f}%)")

    print("\nTop languages")
    for lang, n in languages.most_common(12):
        print(f"  {lang:<12}{n:>8,} ({100*n/total:.1f}%)")

    print("\nTop journals")
    for jrnl, n in journals.most_common(15):
        print(f"  {n:>7,}  {jrnl[:70]}")

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
