# Scope, scale and cost

Real counts, queried rather than estimated. All figures are PubMed records for
`"anti-bacterial agents"[Pharmacological Action]` published up to and including
1980, retrieved 21 December 2026.

| Slice | Records |
| --- | --- |
| All languages, to 1980 | 187,815 |
| Russian | 13,118 |
| Japanese | 4,448 |
| German, French, Chinese | not yet counted — same query, swap the language tag |

So the corpus is not millions. It is **under 200,000 records**, of which roughly
9% are Russian and 2% Japanese. That is a tractable number, and it reframes the
whole project.

## The finding that decides the plan

**Pre-1966 PubMed records generally carry no abstract.** They come from
OLDMEDLINE, which indexed titles only. Every one of the thirty Russian-language
albomycin records returns "abstract not available".

"Generally" is doing real work in that sentence. The earlier draft asserted
categorically that all pre-1966 records lack abstracts and all records from 1966
onward have them, and used the year as the processing rule. Neither half is safe
to assume: an indexed pre-1966 record may carry an abstract, and plenty of later
records do not. **So the processing decision is made on the record's own
`has_abstract` metadata, not on its year.** Publication year stays as a
historical variable and is reported by decade. `scripts/index_stats.py` reports
abstract availability by decade from the harvested index, so the actual
distribution replaces the assumption as soon as the index exists.

This matters more than the totals. An abstract-screening pipeline does not work
on the oldest material, which is exactly the material this review is about. So
screening runs in two modes, chosen per record:

- **Has an abstract** — title plus abstract. Standard screening.
- **No abstract** — title only. A title like *"The inactivation of the
  antibiotic albomycin"* is the entire machine-readable record. Decisions are
  coarser and the error rate may be higher, so these sort into *plausible* and
  *not*, never into a coded reason.

## Workload estimates

About 940 EFetch calls at 200 records each, plus date searches, retries and verification.
No runtime or output size has been measured for the corpus. The index covers one
search definition. It cannot represent the whole literature.

**Stage 2 — screen the index.**

> **The 20,000–40,000 figure below is an unvalidated estimate. The screen has
> never been run.** It is a workload expectation used for planning, not a
> measured result, and it must not be reported as one. Because the rules are
> deliberately recall-first, the kept fraction may be far higher. If it is, the
> response is to report the number and stage the reading — not to tighten the
> rules until the number is comfortable. See `docs/screening-validation.md`.

On that estimate the screen would cut 187,815 to somewhere in the
20,000–40,000 range. Screening that volume of titles and abstracts is the part
that consumes sessions, and it is the real constraint on a subscription being
used for other projects too. Budget it in batches of a few thousand records,
with the decisions written to the repo as they are made so no batch is ever
screened twice.

**Stage 3 — read full text. This is where the money is.**

A few hundred papers is a planning assumption. Open access and PMC are free.
The rest is interlibrary loan — commonly free through a university, otherwise
roughly $5 to $30 per article. Soviet-era journals such as *Antibiotiki*,
*Biokhimiia* and *Izvestiia* are often not digitised at all and may need a
library that holds the physical volumes.

Call it a few hundred dollars if you have no institutional access, and close to
nothing if your university does.

## Honest uncertainties

- PubMed is not the whole literature. Pre-1966 indexing is uneven, and some
  Soviet and Japanese journals were never indexed at all. The index will
  undercount, and by an unknown amount.
- The 187,815 figure depends on one MeSH-based query. A different definition of
  "antibacterial" moves it substantially.
- Screening accuracy on title-only records is unmeasured. It needs a
  hand-checked sample before any count based on it is reported; the sampling
  design is specified in `docs/screening-validation.md`.
- The kept-fraction estimate above is an expectation, not a measurement, and is
  labelled as one wherever it appears.

## Staging

1. Harvest and publish the index. Small, finishable, useful on its own.
2. Screen, recording decisions in the repo as they are made.
3. Read eligible and uncertain full texts before assigning historical reasons.

Stage 1 is worth doing even if stages 2 and 3 never happen.
