# Dashboard

Generated 2026-12-28 by `scripts/make-dashboard.ps1`. Do not edit by hand; rerun the script after changing the CSVs.

Priorities and open work: [ROADMAP.md](ROADMAP.md) and the [issues](https://github.com/Tlazolt/skrbls/issues).

## Catalog

100 leads in [data/leads.csv](data/leads.csv); 100 have a status. 39 carry an open question.

| Status | Leads |
|---|---:|
| Rediscovered | 57 |
| Refuted | 36 |
| Dormant | 6 |
| Screened | 1 |

## Top scored leads

27 leads scored in full, 10 more in part. Highest first (0-100), ties included:

| Lead | Score | Confidence |
|---|---:|---|
| 006 | 68.75 | medium |
| 004 | 67.5 | medium |
| 041 | 66.25 | low |
| 007 | 63.75 | medium |
| 042 | 63.75 | medium |

## Seeds waiting at the gate

6 candidates in [mining/seeds.csv](mining/seeds.csv). A seed moves to the catalog only at grade A or B, after a second reader has opened its anchor. HOLD seeds are not developed.

| Seed | Grade | Found via | Hold or closed |
|---|---|---|---|
| S001 | C | A: "project was discontinued", run 2026-12-23 |  |
| S002 | C | A: "awaits the development of", run 2026-12-23 |  |
| S003 | C | A: "must await the development of", run 2026-12-23 |  |
| S004 | B | B: NASA NTRS "was terminated", run 2026-12-24 | closed |
| S005 | B | B: NASA NTRS "was terminated", run 2026-12-24 | HOLD |
| S006 | B | B: NASA NTRS "program termination", run 2026-12-24 |  |

## Evidence and searches

- 941 evidence rows; 16 checked by a second reader, 925 unchecked.
- 374 searches logged in [data/searches.csv](data/searches.csv), plus 9 rows recording that no search was run.

## Why the work stopped

Tiers derived by `scripts/tier-causes.ps1` into [data/cause_tiers.csv](data/cause_tiers.csv); rubric in [evidence-tiers.md](methodology/evidence-tiers.md). 64 leads have a stop to explain. **2 causes are verified** -- documented in a source from the time and checked by a second reader. 0 more are documented and waiting on that check. The table counts all leads, Refuted ones included.

| Tier | Leads |
|---|---:|
| secondary_reported | 65 |
| not_established | 28 |
| inferred | 4 |
| primary_documented | 3 |

## Mining runs

- mining/runs/2026-12-23
- mining/runs/2026-12-24-ntrs

## Reports

- [Round 1](reports/round-01.md) and its [audit](reports/round-01-audit.md): 100 leads, none Promising.
- [Phrase mining pilot 1](reports/phrase-mining-pilot-01.md): 3 grade C seeds.
- [NTRS terminated-programme pilot 1](reports/ntrs-terminated-pilot-01.md): 3 grade B seeds.
- [Recovery benchmark 1](reports/recovery-benchmark-01.md): stop wording found 2 of 15 revived programmes; a fall in publications flagged 9 of 15.

