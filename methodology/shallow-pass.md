# Shallow pass rubric v0.6 · 2026-12-26

The shallow pass decides which leads deserve a closer look. It does not validate any discovery. It adds to [screening.md](screening.md) and replaces two of its rules for this round: leads are worked in parallel batches instead of rotating field order, and a search budget replaces the 20-minute box.

## Questions for each lead

1. What was built or demonstrated, where and when, and what performance was measured?
2. Did it lapse? When, and what does a source say about why? Start the `cause` claim with the cause code from [inclusion.md](inclusion.md#stop-causes-and-what-to-check-for-each) and a colon, for example `F: ...`. Do not write `stated` or `inferred`: `source_type` and `locator` already say how the cause is known, and [evidence-tiers.md](evidence-tiers.md) derives the tier from them. Rows from batches 11 to 18 keep the older `F stated:` form.
3. Has that constraint changed?
4. Who works on it now? Research, products, restoration programmes, patents if they surface.
5. What is the narrowest open question that could be tested?

## Budget

Two to four web searches per lead: original work and performance, why it stopped, current work. Give each batch its own allowance before it starts. A session allows 200 web searches per turn, shared by every agent in it, so one turn covers at most 50 leads at four searches each. Round 1 ran 100 leads in one turn and ran out: see the [round report](../reports/round-01.md). A lead with fewer than two searches is provisional, and its decision says so. Open at least one source for the claim that decides the status. A claim that rests on a search snippet is labelled as such.

## Evidence

- One claim per row, saying no more than its source supports.
- `claim_type`: `performance`, `history`, `interruption`, `cause`, `changed_constraint`, `current_activity`, `contrary`.
- `source_type`: `primary` (a record from the time, or a study reporting its own measurements), `retrospective` (a later account or review), `inference` (the reviewer's reasoning).
- `locator` says how much was read: a page or section, `abstract only`, or `search snippet only`. This field decides the lead's evidence tier, so it is not optional and not approximate.
- Memory can suggest what to search for. It is never evidence.
- A search that finds nothing does not show that nothing exists.

### Tier of the cause

`source_type` and `locator` on the `cause` rows set the lead's `cause_tier` and `cause_evidence`, derived by `scripts/tier-causes.ps1` into [cause_tiers.csv](../data/cause_tiers.csv). The rubric is [evidence-tiers.md](evidence-tiers.md). Nothing extra goes in the batch file.

Only a cause read in a source from the time, in a passage a second reader has opened, counts as verified. A cause taken from a later account is `secondary_reported`: kept, useful as the route to the record from the time, and never reported as a finding. A reason that turns on a cause states the tier, as in `cause secondary_reported: ...`.

## Status

Each lead gets exactly one.

| Status | Use when |
|---|---|
| Promising | All three hold: a source documents why it lapsed or stalled, a source indicates that constraint has changed, and a specific testable question is not covered by the modern work found. |
| Screened | The history holds up and there may be an open question, but a Promising condition is missing. The reason names which. |
| Rediscovered | It lapsed or stayed marginal, and others are now pursuing the obvious reassessment. |
| Refuted | The premise fails. The reason starts with `never lapsed:` (continuous mainstream use or research) or `claim contradicted:`. |
| Dormant | The obstacle is documented and still holds. Record what would trigger a second look. |
| Inconclusive | Accessible sources did not establish the history or the cause. |

## Scores

Score Promising, Screened and Dormant leads, and Rediscovered leads that name an open question (others are active but a stated gap remains). The import script refuses scores on any other lead. Use whole numbers from 0 to 4 and leave unknowns blank.

| Criterion (weight) | 4 | 2 | 0 |
|---|---|---|---|
| impact (20) | Could materially help very many people | Meaningful for a niche or region | Negligible |
| change (20) | Documented barrier, documented as removed | Removal plausible or partial | Barrier still holds |
| gap (15) | A source says the reassessment has not been done | Modern work leaves a specific stated gap | Actively pursued |
| evidence (15) | Measured original performance is accessible | Later accounts with some figures | Original claim contradicted |
| feasibility (10) | Desk study with public data | Bench test or small field trial | Needs large infrastructure |
| affordability (10) | Cheap local materials | Moderate cost | Very expensive |
| access (5) | Original records are public and digitised | Partly available | None found |
| transfer (5) | Applies across many sites or fields | Some reuse | One-off |

A search miss alone earns no gap rating. A gap of 3 or 4 needs a source that says the work is missing.

Confidence is `low`, `medium` or `high`, with a one-sentence justification.

## Known limits

One reviewer per lead. Round 1 had an audit after the fact and no second reading of sources beyond a sample: 862 of its 866 evidence rows are still `unchecked`, so no cause in the catalog is verified. No systematic patent search, no non-English archives, no paywalled full text.

## Submitting a batch

1. A lead must pass the gates in [inclusion.md](inclusion.md) before it gets a shallow pass. Round 1 leads predate that rubric.
2. Write one JSON file per batch to `submissions/round-NN/batch-XX.json`, in the shape that the existing files use, plus a top-level `model` with the exact model identifier (for example `claude-opus-5-5`). It is recorded as the reviewer, `<model>:batch-XX`. Do not edit `data/*.csv` by hand and do not assign evidence IDs.
3. Run `scripts/import-batch.ps1 -Path <file> -CheckOnly` to validate it, then without `-CheckOnly` to append it to the tables.
4. Run `scripts/check.ps1`, then `scripts/check-evidence.ps1` for the mechanical figure check, then `scripts/tier-causes.ps1` to rebuild the cause tiers and print the verified count.
5. A second reviewer appends a row to `data/decisions.csv` only where they disagree. The latest row for a lead is its status.

### Re-passing a lead

A lead that already has a decision can go into a later batch, for example to finish a pass that ran short of searches. Judge the status on the old and new evidence together. List in `prior_evidence` the IDs of earlier evidence rows for that lead that still support the decision, and put only new rows in `evidence` and only new queries in `searches`. On import the new decision becomes the lead's status and any earlier score row for it is replaced. Batches 11 to 14 of round 1 are examples.

`scripts/check-evidence.ps1 -NewOnly` checks only the rows added since the last run and keeps the earlier results.

## Changes

- v0.6: evidence tiers for stop causes, in [evidence-tiers.md](evidence-tiers.md). Derived from existing rows, so no change to the batch format.
- v0.5: re-pass rules and the `prior_evidence` field. Scores for Rediscovered leads with an open question now apply at once and are enforced by the import script. Used for the round 1 re-pass.
- v0.4: cause codes on `cause` rows, settling the differences listed in inclusion.md. Applied from round 2.
- v0.3: per-batch search allowance and the provisional rule, scoring for Rediscovered leads with an open question, the submission steps. Changed after round 1 and applied from round 2.
- v0.2: first version, used for round 1.
