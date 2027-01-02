# skrbls — shelved antibiotics rediscovery screen

A scoping review of antibiotic compounds that were discovered and then dropped,
asking one question per compound: **is the reason it was dropped still true?**

What changed between the original decision and today? To answer that, we
first need evidence of what happened. A missing source, a later review and
a documented decision are different things. The historical map can stand on
its own even if every proposed reassessment remains uncertain.

See [independent review](docs/independent-review.md) and [registration readiness](docs/registration-readiness.md).

## Method

The proposed later reassessment would screen each candidate against three gates:

1. **The blocker is gone.** The stated reason for shelving no longer applies —
   because the need changed, the tooling changed, or the barrier was a language
   barrier that a checked translation might help researchers investigate.
2. **Nobody is already on it.** No current clinical, preclinical, or patent
   activity. A citation check since 2015 is the first pass.
3. **The old evidence holds up.** The original data was not simply small,
   uncontrolled, and flattering.

Any recommendation would need independent subject expertise.
Compounds that fail a gate stay in the dataset, marked, with the reason
recorded — the negative results are part of the contribution.

Nothing here has been re-tested in a lab, and the question of whether a blocker
has lifted is a present-day pharmacology judgment this project is not yet
equipped to make on its own.

Compounds shelved on safety are in scope on the same footing as the rest.
"Too toxic" is a comparison with whatever else was available at the time, not a
property of the molecule, and it is often routed around rather than removed. Those
rows carry two extra fields: what the harm was, and whether dose, delivery, or
chemistry offers a way past it.

The critical design decision is that **"why it was shelved" is a fixed
vocabulary, not free text.** That is what makes the dataset countable at the end
instead of a pile of notes. See `data/reason_codes.csv`.

The second is that **a reason is only as good as the evidence under it.** Every
row records what kind of source its reason rests on, and only a primary source
someone has actually read counts as verified. A review saying a compound was
dropped for toxicity is kept and is useful — it is the best pointer to the
primary record — but it is counted separately and never as a finding. See
`data/evidence_states.csv`.

## Layout

```
data/candidates.csv     one row per compound, the extraction table
data/reason_codes.csv   the controlled vocabulary for "why shelved"
data/evidence_states.csv  the vocabulary for how much each reason rests on
data/screen_rules.json  the pass-1 rules, versioned and editable
data/index/             the harvested pointer file (gitignored; rebuild it)
data/screen_runs/       one directory per screening run, never overwritten

docs/protocol.md        question, units, evidence states, criteria, gates
docs/registration.md    the OSF registration summary (registered: 10.17605/OSF.IO/5A4NM)
docs/osf-v6-submission.md  exact 61-block OSF v6 registration text (archived)
docs/scope.md           real corpus counts, and what each stage costs
docs/amendments.md      dated history of pilot work and protocol changes
docs/citation-audit.md  every reference, audited row by row
docs/screening-validation.md  how the screen is validated, before it is run
docs/prior-review-search.md   the dated search behind any novelty claim
docs/decision-memo.md   the open questions only Duncan can answer
docs/registration-readiness.md  what is ready and what is not
docs/review-response.md finding-by-finding reply to the independent review
docs/review-contract.md what every reviewer is asked to check, in order

scripts/harvest.py      builds the index from PubMed, resumable and reconciled
scripts/index_stats.py  summarises a harvested index
scripts/screen1.py      pass-1 structural screen, with a per-run audit record
scripts/validate.py     structural checks on the extraction table
scripts/check_protection.py  proves tracked compounds survive the real screen
tests/                  offline tests for the parser, harvester and screen
.github/workflows/      deterministic CI, plus optional agent review
```

## Review

`docs/review-contract.md` is the contract every reviewer answers, human or
model: six questions in order, each marked pass, fail, or can't tell. The first
three cover fabricated citations, reasons inferred from secondary sources, and
rule changes that silently drop a tracked compound — the failures that corrupt
the dataset rather than merely annoy a reader.

CI runs the deterministic checks on every push. One of them runs the real
screening function over every tracked compound, in records built to be excluded
on every other ground, and fails the build if any of them is dropped or
misattributed. The check it replaced compared substrings of compound names
against a protected-terms list, never ran the screen, and reported a green build
while the screen was in fact excluding two of the table's own records. Agent
review is advisory on top, and each reviewer is a no-op until its API key is
added to repository secrets.

## Building the index

```sh
python3 scripts/harvest.py --preset antibacterial-to-1980 --dry-run   # count first
export NCBI_API_KEY=...                                               # optional, 3/s -> 10/s
python3 scripts/harvest.py --preset antibacterial-to-1980
python3 scripts/index_stats.py data/index/antibacterial_to_1980.jsonl.gz
```

Safe to interrupt — rerun the same command and it resumes from the frozen PMID
list, by identifier rather than by offset, so an interrupted run picks up
exactly where it stopped even if PubMed has been reindexed in between. A run
that cannot account for every record it asked for exits non-zero and writes the
missing identifiers out; `--verify` rechecks a finished index and reports any
drift against the live count. The API is free and needs no account; the key only
raises the rate limit.

Then screen it:

```sh
python3 scripts/screen1.py data/index/antibacterial_to_1980.jsonl.gz
```

Pass 1 is a rules file, not a model. It reads `data/screen_rules.json`, sorts
every record into kept or excluded with a reason, and writes its decisions
stamped with the rules version — so a rerun is checkable and a disagreement is
locatable. Change the rules, not the script.

Each run writes a new directory under `data/screen_runs/`, with a manifest
recording the input and its checksum, the rules version and its checksum, the
code revision, the date, the counts, whether it was a sample or a complete run,
and the run it follows. Nothing is overwritten, so the before-and-after counts
survive a rules change.

The live working copy of the extraction table is a Claude Sheet; this CSV is the
version of record that travels with the repo.

## Status

**Registered on OSF ([10.17605/OSF.IO/5A4NM](https://doi.org/10.17605/OSF.IO/5A4NM), 2027-01-02 UTC / 2027-01-01 PST). Pilot revised after independent review; corpus not yet harvested or screened.**

Eighteen compounds are seeded in the extraction table:

| | |
| --- | --- |
| Provisionally labelled review population | 14 |
| Revived comparators (proof cases) | 2 |
| Out-of-window controls | 1 |
| Held pending an eligibility decision | 1 |
| Awaiting full text | 11 |
| Not started | 7 |

Pilot totals — 18 rows, 0 verified, 4 secondary.

**Shelving reasons verified against a primary source: zero.** Four rows carry a
secondary account, including one class-level comparator. Three are in the provisional fourteen. An earlier version of this README
and of the registration claimed three verified reasons; all three rested on
review articles, which the protocol forbids coding from, so by the project's own
standard the count was zero. `docs/citation-audit.md` audits every reference row
by row and shows the working.

The vocabulary now holds twelve codes. Three were added during piloting when the
first rows did not fit the original eight — `EFF` (judged ineffective, possibly
wrongly), `REG` (never filed in a given region) and `NEVER` (never exploited
rather than stopped) — and `LANG` was added before registration, requiring a
source that *states* language was a barrier rather than inferring it from the
language column. `data/reason_codes.csv` is the authority for the count.

Next: now that the protocol is registered on OSF
([10.17605/OSF.IO/5A4NM](https://doi.org/10.17605/OSF.IO/5A4NM)), run Stage 1
(`scripts/harvest.py` and `scripts/index_stats.py`) to freeze and summarize the
PubMed metadata index.
