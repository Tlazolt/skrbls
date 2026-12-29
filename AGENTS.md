# Working in this repository

skrbls looks for research that was dropped early for a reason that may no longer hold. Read this page first, whichever agent or person you are.

## Read in this order

0. [DASHBOARD.md](DASHBOARD.md) for the current state in numbers, and [ROADMAP.md](ROADMAP.md) for what matters most right now.
1. [methodology/inclusion.md](methodology/inclusion.md): what counts as a lead, where to look for one, and the gates it must pass to enter the catalog.
2. [methodology/shallow-pass.md](methodology/shallow-pass.md): how an included lead is investigated, given a status and scored.
3. [methodology/evidence-tiers.md](methodology/evidence-tiers.md): how strong the evidence under a stop cause is, and what the project may call verified. Two causes in the catalog are verified (leads 071 and 098).
4. [methodology/literature-mapping.md](methodology/literature-mapping.md): the design for finding leads across the whole published record.
5. [reports/round-01.md](reports/round-01.md) and [reports/round-01-audit.md](reports/round-01-audit.md): what round 1 found and where it fell short.
6. [reports/phrase-mining-pilot-01.md](reports/phrase-mining-pilot-01.md) and [reports/ntrs-terminated-pilot-01.md](reports/ntrs-terminated-pilot-01.md): the first two searches that start from records of stopping.
7. [reports/recovery-benchmark-01.md](reports/recovery-benchmark-01.md): how well those searches recover known cases.

## Where things live

| Path | Content |
|---|---|
| `DASHBOARD.md` | Generated status page. Rerun `scripts/make-dashboard.ps1` after changing the CSVs; never edit it by hand. |
| `ROADMAP.md` | Current priorities and why. Hand-written; update it when priorities change. |
| `data/leads.csv` | The catalog. IDs are text, three digits or more. |
| `data/intake.csv` | The lead record from `inclusion.md` for every lead after round 1: claim, anchor, stop signal, cause, lever, channel, aliases, grade, second reader. |
| `data/evidence.csv` | One claim per row with its source, and whether a second reader has checked it. |
| `data/decisions.csv` | Status decisions, append-only. The latest row for a lead is its status. |
| `data/scores.csv`, `data/searches.csv` | Scores and the search log. |
| `data/evidence_tiers.csv` | The vocabulary for how strong a stop cause's evidence is. |
| `data/cause_tiers.csv` | One row per lead with its derived tier. Rebuilt by `tier-causes.ps1`; never edited by hand. Corrections go in `data/cause_tier_overrides.csv`. |
| `submissions/round-NN/` | Raw batch files as agents wrote them. Never edited after import. |
| `scripts/` | `import-batch.ps1`, `check.ps1`, `check-evidence.ps1` (needs `curl` and `pdftotext`, both in Git for Windows), `tier-causes.ps1`, `test-scripts.ps1`, `mine-phrases.ps1`, `mine-ntrs.ps1`, `make-dashboard.ps1`. PowerShell 5.1. |
| `docs/` | Background documents, such as the daylighting proposal behind lead 002. |
| `mining/` | Lead discovery from records of stopping: phrase and query lists, raw run output under `runs/`, and `seeds.csv` for candidates not yet in the catalog. `mine-phrases.ps1` runs in GitHub Actions with the OpenAlex key (change `mining/run-request.txt` to start it). `mine-ntrs.ps1` runs locally with no key. |

## Rules

- Evidence is something you opened and read in this session. Memory can suggest a search. It is never evidence.
- Quote figures exactly, with a locator that says how much you read.
- A search that finds nothing does not show that nothing exists.
- Say so when a lead is in routine use or already being revisited. Most well-known "lost technologies" are.
- Stay out of fields that need special permissions to research, such as pathogens and antimicrobials, weapons and cryptanalysis. The earlier antibiotic screen sits on its own branch for that reason.
- Student and thesis work belongs to named people. Cite it, respect licences and embargoes, and never describe it as failed.
- A model's flag that a paper contains an error is a lead for a person to verify. Do not publish it as a finding.
- Send no personal details to outside services. Do not sign up for an API key on someone's behalf.
- Pushing a change to `mining/run-request.txt` starts a workflow that spends about 0.70 US dollars of the OpenAlex key's 1 dollar daily allowance. Change that file only when a run is wanted, and at most once a day.
- Log every search, including continuity checks on seeds, in `data/searches.csv`. Name the source for any modern work you say exists.

## Doing work

- New candidates: add them to `mining/seeds.csv` with a grade. A seed moves to `data/leads.csv` only at grade A or B, after a second reader has opened its anchor. A seed marked HOLD is not developed.
- New leads: follow `inclusion.md`, then add rows to `data/leads.csv` and `data/intake.csv` in one commit per batch. `query` and `result_label` can stay empty for these leads.
- Shallow pass: write `submissions/round-NN/batch-XX.json`, then run the import and check scripts as `shallow-pass.md` describes. The file needs a `model` with the exact model identifier.
- After changing a script, run `scripts/test-scripts.ps1`. It works on a temporary copy.
- After any change to the CSVs, rerun `scripts/make-dashboard.ps1` and commit `DASHBOARD.md` in the same commit.
- Open work is in the repository's GitHub issues. Pick one up there and say so in a comment before starting.
- Disagreeing with a decision: append a decision row under your own reviewer name and give the reason. Do not edit the earlier row.
- Work on a branch and pull with rebase before pushing. Commit only the files you changed.
