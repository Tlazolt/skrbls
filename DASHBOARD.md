# Dashboard

Generated 2026-12-26 by `scripts/make-dashboard.ps1`. Do not edit by hand; rerun the script after changing the CSVs.

Priorities and open work: [ROADMAP.md](ROADMAP.md) and the [issues](https://github.com/Tlazolt/skrbls/issues).

## Catalog

100 leads in [data/leads.csv](data/leads.csv); 100 have a status. 41 carry an open question.

| Status | Leads |
|---|---:|
| Rediscovered | 58 |
| Refuted | 34 |
| Dormant | 5 |
| Inconclusive | 2 |
| Screened | 1 |

## Top scored leads

10 leads scored. Highest first (0-100):

| Lead | Score | Confidence |
|---|---:|---|
| 006 | 68.75 | medium |
| 004 | 67.5 | medium |
| 007 | 63.75 | medium |
| 071 | 55 | medium |
| 072 | 55 | medium |

## Seeds waiting at the gate

6 candidates in [mining/seeds.csv](mining/seeds.csv). A seed moves to the catalog only at grade A or B, after a second reader has opened its anchor. HOLD seeds are not developed.

| Seed | Grade | Found via | Hold |
|---|---|---|---|
| S001 | C | A: "project was discontinued", run 2026-12-23 |  |
| S002 | C | A: "awaits the development of", run 2026-12-23 |  |
| S003 | C | A: "must await the development of", run 2026-12-23 |  |
| S004 | B | B: NASA NTRS "was terminated", run 2026-12-24 |  |
| S005 | B | B: NASA NTRS "was terminated", run 2026-12-24 | HOLD |
| S006 | B | B: NASA NTRS "program termination", run 2026-12-24 |  |

## Evidence and searches

- 866 evidence rows; 4 checked by a second reader, 862 unchecked.
- 301 searches logged in [data/searches.csv](data/searches.csv).

## Why the work stopped

Tiers derived by `scripts/tier-causes.ps1` into [data/cause_tiers.csv](data/cause_tiers.csv); rubric in [evidence-tiers.md](methodology/evidence-tiers.md). 66 leads have a stop to explain. **0 causes are verified** -- documented in a source from the time and checked by a second reader. 8 are documented and waiting on that check.

| Tier | Leads |
|---|---:|
| secondary_reported | 58 |
| not_established | 32 |
| primary_documented | 9 |
| inferred | 1 |

## Mining runs

- mining/runs/2026-12-23
- mining/runs/2026-12-24-ntrs

## Reports

- [Round 1](reports/round-01.md) and its [audit](reports/round-01-audit.md): 100 leads, none Promising.
- [Phrase mining pilot 1](reports/phrase-mining-pilot-01.md): 3 grade C seeds.
- [NTRS terminated-programme pilot 1](reports/ntrs-terminated-pilot-01.md): 3 grade B seeds.

