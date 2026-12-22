# skrbls — shelved antibiotics rediscovery screen

A scoping review of antibiotic compounds that were discovered and then dropped,
asking one question per compound: **is the reason it was dropped still true?**

Between roughly 1909 and 1980, screening programmes turned up far more
antibacterial compounds than were ever developed. Many were shelved for reasons that had
nothing to do with whether they worked — there were already enough drugs that
did, or the chemistry was awkward, or the work was published in a language the
field stopped reading. Antimicrobial resistance has changed what counts as
"enough." Colistin, shelved in the 1970s for nephrotoxicity, came back as a
last-resort drug. The question is how many others are sitting in the same drawer.

## Method

Each candidate is screened against three gates:

1. **The blocker is gone.** The stated reason for shelving no longer applies —
   because the need changed, the tooling changed, or the barrier was a language
   wall that machine translation has removed.
2. **Nobody is already on it.** No current clinical, preclinical, or patent
   activity. A citation check since 2015 is the first pass.
3. **The old evidence holds up.** The original data was not simply small,
   uncontrolled, and flattering.

A compound that clears all three is a candidate worth a wet lab's attention.
Compounds that fail a gate stay in the dataset, marked, with the reason
recorded — the negative results are part of the contribution.

Compounds shelved on safety are in scope on the same footing as the rest.
"Too toxic" is a comparison with whatever else was available at the time, not a
property of the molecule, and it is often routed around rather than removed. Those
rows carry two extra fields: what the harm was, and whether dose, delivery, or
chemistry offers a way past it.

The critical design decision is that **"why it was shelved" is a fixed
vocabulary, not free text.** That is what makes the dataset countable at the end
instead of a pile of notes. See `data/reason_codes.csv`.

## Layout

```
data/candidates.csv     one row per compound, the extraction table
data/reason_codes.csv   the controlled vocabulary for "why shelved"
data/index/             the harvested pointer file (gitignored; rebuild it)
docs/protocol.md        search strategy, inclusion/exclusion criteria, gates
docs/scope.md           real corpus counts, and what each stage costs
data/screen_rules.json  the pass-1 rules, versioned and editable
scripts/harvest.py      builds the index from PubMed, resumable
scripts/index_stats.py  summarises a harvested index
scripts/screen1.py      pass-1 structural screen, with an audit trail
scripts/validate.py     checks candidates.csv against the vocabulary
tests/                  offline tests for the parser and the screen
docs/review-contract.md what every reviewer is asked to check, in order
.github/workflows/      deterministic CI, plus optional agent review
```

## Review

`docs/review-contract.md` is the contract every reviewer answers, human or
model: six questions in order, each marked pass, fail, or can't tell. The first
three cover fabricated citations, reasons inferred from secondary sources, and
rule changes that silently drop a tracked compound — the failures that corrupt
the dataset rather than merely annoy a reader.

CI runs the deterministic checks on every push, including one that fails the
build if a compound in the extraction table is not protected from pass-1
exclusion. Agent review is advisory on top, and each reviewer is a no-op until
its API key is added to repository secrets.

## Building the index

```sh
python3 scripts/harvest.py --preset antibacterial-to-1980 --dry-run   # count first
export NCBI_API_KEY=...                                               # optional, 3/s -> 10/s
python3 scripts/harvest.py --preset antibacterial-to-1980
python3 scripts/index_stats.py data/index/antibacterial_to_1980.jsonl.gz
```

Safe to interrupt — rerun the same command and it resumes. The API is free and
needs no account; the key only raises the rate limit.

Then screen it:

```sh
python3 scripts/screen1.py data/index/antibacterial_to_1980.jsonl.gz
```

Pass 1 is a rules file, not a model. It reads `data/screen_rules.json`, sorts
every record into kept or excluded with a reason, and writes
`pass1_decisions.csv` stamped with the rules version — so a rerun is checkable
and a disagreement is locatable. Change the rules, not the script.

The live working copy of the extraction table is a Claude Sheet; this CSV is the
version of record that travels with the repo.

## Status

First extraction pass. Ten compounds seeded: three with the shelving reason
verified against a source, seven awaiting full text. Two reason codes were added
because the first ten rows did not fit the original eight — `EFF` (judged
ineffective, possibly wrongly) and `REG` (never filed in a given region).
