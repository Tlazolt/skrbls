# Screening protocol

Written before extraction starts, so the rules are not shaped by what we find.

## Question

For antibiotic compounds reported between 1940 and 1980 and not developed into
clinical use: what reason is recorded for stopping, and does that reason still
hold under present-day conditions?

## Sources

- PubMed / MEDLINE, including pre-1966 OLDMEDLINE records
- *The Journal of Antibiotics* archive (and its predecessor, Japanese-language)
- Soviet-era journals: *Antibiotiki*, *Antibiotiki i Khimioterapiya*
- Berdy's antibiotic compendia, as an index into the primary literature
- Patent records, for compounds that were claimed and never filed on again

Non-English sources are a deliberate target, not an afterthought. A compound
described only in Russian or Japanese in 1962 has had sixty years of the field
not reading it, and that is itself one of the blockers this review tests.

## Inclusion

- A natural-product or semi-synthetic antibacterial compound
- With at least one report of antibacterial activity
- That did not reach clinical use, or reached it and was withdrawn for a reason
  other than lack of efficacy

## Exclusion

- Compounds in current clinical use
- Antifungals, antivirals, antiparasitics
- Compounds whose only report is a structure with no activity data
- Review mentions with no traceable primary source

## Extraction

One row per compound in `data/candidates.csv`. The `why_shelved` field takes a
code from `data/reason_codes.csv` and nothing else. `evidence_quote` holds a
short verbatim line from the source supporting that code; if no such line
exists, the code is `NONE`.

Where sources disagree about why a compound was dropped, record the earliest
primary source's reason and note the disagreement.

## The three gates

| Gate | Test | Fails if |
| --- | --- | --- |
| 1. Blocker gone | Does the stated reason still apply in 2026? | Toxicity confirmed in modern terms; cost still prohibitive |
| 2. Nobody on it | Citations since 2015, trial registries, patent filings | An active program exists |
| 3. Evidence holds | Was the original work controlled, replicated, or single-shot? | Single small uncontrolled report only |

Gate 3 is the one most likely to be skipped, and the one that most protects the
review from enthusiasm. A compound did not necessarily lose the race fairly;
it may also never have been as good as it looked.

## Limits to state in the paper

- Publication bias runs the wrong way: compounds dropped quietly leave no record
  at all, so the dataset undercounts the shelf.
- "Reason not stated" will likely be the largest category, and that is a
  finding, not a gap.
- No activity is re-tested here. Everything downstream of the screen needs a lab.
