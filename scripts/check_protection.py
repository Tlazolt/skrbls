#!/usr/bin/env python3
"""Behavioural check: every tracked compound actually survives pass 1.

    python3 scripts/check_protection.py

The check this replaces compared any word of four or more letters in a compound
name against any protected term, and passed if either was a substring of the
other. That gives false reassurance in both directions. "Fusidic acid" passed on
the word "acid" matching nothing in particular; a shared generic word could
satisfy it without the screen protecting the record at all; and nothing in it
ever ran the screening code, so a reordering of the rules -- exactly the bug
this check existed to catch -- would not have failed it.

This runs the real screening function instead. For every compound in the
extraction table it builds records designed to be excluded on every other
ground, and requires that each one is kept AND attributed to the right compound
by name.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import screen1  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CANDIDATES = ROOT / "data" / "candidates.csv"
RULES = ROOT / "data" / "screen_rules.json"

# Each probe is a record that every other rule would throw away. If protection
# works, the compound name alone is enough to keep it.
def probes(term):
    return [
        ("plain title", {"year": 1960, "title": f"Studies on {term}.",
                         "journal": "J Test", "mesh": []}),
        ("reads as a clinical report", {
            "year": 1958, "title": f"Clinical study of {term} in the treatment of pneumonia.",
            "journal": "Klin Med", "mesh": ["Anti-Bacterial Agents"]}),
        ("names an in-use comparator", {
            "year": 1962, "title": f"Treatment of patients with {term} compared with penicillin.",
            "journal": "Br Med J", "mesh": ["Penicillins"]}),
        ("pure methodology", {
            "year": 1959, "title": f"A spectrophotometric determination of {term} potency.",
            "journal": "Analyst", "mesh": []}),
        ("out of window", {
            "year": 1994, "title": f"Isolation and chemistry of {term}.",
            "journal": "J Antibiot", "mesh": []}),
        ("no year", {"year": None, "title": f"On the inactivation of {term}.",
                     "journal": "", "mesh": []}),
    ]


def main():
    rules, compiled, digest = screen1.load_rules(RULES)
    identity = rules.get("compound_identity") or {}

    with CANDIDATES.open(newline="", encoding="utf-8") as fh:
        table = [r["compound"].strip() for r in csv.DictReader(fh) if r["compound"].strip()]

    problems = []

    # 1. Every compound in the table has an explicit identity entry.
    for name in table:
        if name not in identity:
            problems.append(f"{name}: in the extraction table with no compound_identity "
                            f"entry in screen_rules.json")
    for name in identity:
        if name not in table:
            problems.append(f"{name}: has a compound_identity entry but is not in the "
                            f"extraction table (remove it, or add the row)")

    # 2. Every identity term actually protects a record, against every other rule.
    checked = 0
    for name in table:
        if not identity.get(name) or any(not term.strip() for term in identity[name]):
            problems.append(f"{name}: missing or empty aliases")
        for term in identity.get(name, []):
            for label, rec in probes(term):
                rec.setdefault("has_abstract", False)
                rec.setdefault("abstract", None)
                decision, reason, matched, population, compound = screen1.decide(
                    rec, rules, compiled)
                checked += 1
                if decision != "keep":
                    problems.append(
                        f"{name}: term '{term}' NOT protected -- the {label} probe was "
                        f"excluded as '{reason}' (matched {matched!r})")
                elif compound != name:
                    problems.append(
                        f"{name}: term '{term}' kept the {label} probe but attributed it "
                        f"to '{compound or 'nothing'}' instead")

    # 3. Protection must be evaluated before the window, or the promise is empty.
    rec = {"year": 1994, "title": "Chemistry of albomycin.", "journal": "", "mesh": [],
           "has_abstract": False}
    d, reason, matched, population, compound = screen1.decide(rec, rules, compiled)
    if d != "keep":
        problems.append("ordering: an out-of-window record naming a tracked compound was "
                        "excluded, so the window still runs before protection")
    elif population != screen1.POP_CONTROL_OOW:
        problems.append(f"ordering: an out-of-window protected record was kept but placed "
                        f"in population '{population}' instead of "
                        f"'{screen1.POP_CONTROL_OOW}' -- it must not enter the review "
                        f"population")

    # 4. A record naming nothing tracked must still be excludable, or the check
    #    above would pass simply because nothing is ever excluded.
    rec = {"year": 1962, "title": "Treatment of patients with penicillin in lobar pneumonia.",
           "journal": "Br Med J", "mesh": ["Penicillins"], "has_abstract": False}
    d, reason, _, _, _ = screen1.decide(rec, rules, compiled)
    if d != "exclude":
        problems.append("control: an ordinary in-use clinical paper was not excluded, so "
                        "the protection result above proves nothing")

    if problems:
        print(f"{len(problems)} problem(s):\n")
        for p in problems:
            print(f"  - {p}")
        print("\nProtection is what stops a rules edit from quietly dropping a "
              "candidate. Fix this before screening.")
        return 1

    print(f"Protection verified behaviourally against rules {rules['version']}+{digest}.")
    print(f"  {len(table)} tracked compound(s), {sum(len(identity[n]) for n in table)} "
          f"identity term(s), {checked} probe(s) run through the real screen.")
    print("  Every probe was kept and attributed to the right compound.")
    print("  An out-of-window protected record is kept as a control, not as population.")
    print("  An ordinary in-use clinical paper is still excluded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
