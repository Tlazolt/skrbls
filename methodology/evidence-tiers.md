# Evidence tiers for stop causes v0.1 · 2026-12-26

Round 1 recorded a cause for most leads and had no way to say how much any of
them rested on. A sentence in a 2019 review and a departmental minute from 1982
both became a `cause` row, and both read the same way in a report. This rubric
separates them, and fixes what the project may call verified.

It adds two fields to the lead record, defined in
[data/evidence_tiers.csv](../data/evidence_tiers.csv) and derived from evidence
rows that are already in the catalog by
[scripts/tier-causes.ps1](../scripts/tier-causes.ps1), which writes
[data/cause_tiers.csv](../data/cause_tiers.csv).

The model is ported from the shelved-antibiotics screen on the `screen-scaffold`
branch, where it is `reason_evidence_tier` and `evidence_availability` over
compounds. Here the unit is the lead and the thing being evidenced is its stop
cause. The counting rule is taken unchanged; the derivation and the
`not_applicable` state are new, because this catalog already holds the evidence
rows the tier can be read off.

## The two fields

**`cause_tier`** — how strong the basis for the recorded cause is.

| Value | Meaning |
|---|---|
| `not_established` | No cause is recorded. `cause_evidence` says whether anyone looked. |
| `inferred` | The reviewer's reading of the record, or a cause suggested by context. Never a finding. |
| `secondary_reported` | A later account states the cause, or a source from the time states it in an abstract or snippet that was read no further. |
| `primary_documented` | A source from the time states the cause and the passage itself was read. |

**`cause_evidence`** — what the search for a cause has actually turned up.

| Value | Meaning |
|---|---|
| `not_searched` | No search for the cause has been run. |
| `not_located` | Searched, no statement of a cause found. Records the search, not an absence in the world. |
| `secondary_only` | A cause is stated only in a later account or review. |
| `primary_identified_not_examined` | A source from the time likely to carry the cause has been identified and read no further than its abstract or a snippet. |
| `inaccessible` | Identified and not obtainable. Record the obstacle. |
| `primary_examined` | A source from the time has been read at the passage that states the cause. |
| `conflicting` | Two or more sources give irreconcilable causes. Record both. |
| `not_applicable` | The lead is Refuted, so no stop is established and there is no cause to evidence. |

The two fields are separate because a lead can have a strong source and no
coded cause, or a coded cause and a weak source, and the next action differs.
`primary_identified_not_examined` means go and read it. `not_located` means
search differently or record that the record is silent.

## The counting rule

**Only `primary_documented` counts as verified, and only after a second reader
has opened the source and agreed.** Everything else is a pointer to work still
to do.

- `secondary_reported` rows are kept and are useful — a review naming a cause is
  usually the best route to the record from the time — but they are counted in
  a separate descriptive table and never reported as a finding.
- `inferred` never enters either count. It is the reviewer thinking, recorded
  honestly so that it is not mistaken later for something read.
- A lead with no cause row is not evidence that no cause exists. `not_searched`
  and `not_located` are different claims and are kept apart.
- The verified count may stay low for a long time. That is the point of
  measuring it. A low count is a finding about this catalog's evidence, not a
  reason to loosen the tier definitions.

Rule changes are permitted for a definition that is wrong or ambiguous. Wanting
a larger verified count is not a permitted trigger.

## How the tier is derived

Nothing is re-entered by hand. `scripts/tier-causes.ps1` reads each lead's
`cause` rows in [data/evidence.csv](../data/evidence.csv) and applies the first
rule that matches.

| The lead's `cause` rows | `cause_tier` | `cause_evidence` |
|---|---|---|
| none, and the lead is Refuted | `not_established` | `not_applicable` |
| none, and no search is logged for the lead | `not_established` | `not_searched` |
| none, and searches are logged | `not_established` | `not_located` |
| at least one `primary` whose locator is a page or section | `primary_documented` | `primary_examined` |
| a `primary` whose locator is `abstract only` or a snippet | `secondary_reported` | `primary_identified_not_examined` |
| `retrospective` rows only | `secondary_reported` | `secondary_only` |
| `inference` rows only | `inferred` | `not_located` |

Two things this uses that the catalog already carries: `source_type`, where
`primary` means a record from the time or a study reporting its own
measurements, and `locator`, which says how much was read. A locator naming
only an abstract or a search snippet means the passage was not read, whatever
kind of document it came from — so an abstract of a 1951 paper is
`secondary_reported`, not `primary_documented`.

`inaccessible` and `conflicting` cannot be derived. They, and any correction a
reader makes, go in
[data/cause_tier_overrides.csv](../data/cause_tier_overrides.csv) with a
reviewer, a date and a reason, and win over the derived value. Do not edit
`data/cause_tiers.csv` by hand; it is rebuilt from scratch on every run.

## What derivation cannot see

The script reads what kind of document was used and how much of it. It cannot
read whether the passage supports the cause it is attached to. Lead 010's
basis row says in its own text that the quotation is about daylighting in
general and not about heliostats; it still derives as `primary_documented`.
Lead 033's source is undated and lead 094's is OCR text with damaged figures.

So **the derived `primary_documented` count is an upper bound and a reading
list.** It names the small set of leads where a second reader opening one
source would settle the question. The `second_reader_checked` column in
`data/cause_tiers.csv` is what turns a candidate into a verified cause, and it
is the figure to quote.

## Round 1 under this rubric

Run on 2026-12-26 against 100 leads and 866 evidence rows.

| | Leads |
|---|---:|
| With a stop to explain (not Refuted) | 66 |
| Cause documented in a source from the time, second reader still to check | 8 |
| **Cause verified — second reader opened the source and agreed** | **0** |

By tier, across all 100 leads: `secondary_reported` 58, `not_established` 32,
`primary_documented` 9, `inferred` 1. Of the 116 `cause` evidence rows in the
catalog, 97 are retrospective.

Two readings of that. The project's conclusions about why work stopped rest
almost entirely on later accounts, which is the failure mode the
[round 1 audit](../reports/round-01-audit.md) found case by case and this
counts in one line. And the work needed to change the headline is small and
named: eight leads, one source each, one second reader.

Nine `primary_documented` leads appear in the tier table but only eight are in
the headline, because lead 079 is Refuted and so has no stop to explain. It
keeps its derived tier; it is out of the denominator.

## Second reading, 2026-12-28

One second reader (an agent, `claude-opus-5-6`) opened the sources behind the
eight leads. **Two causes are verified: 071 and 098.** The other six were
downgraded in `data/cause_tier_overrides.csv`, each with its reason. In every
source that could be opened the quoted passage was accurate. It just did not
say why that work stopped: it was about a wider subject (010, 072), a different
machine (070), a design limit (094), or it was a later account (033, 074). One
source, for 070, could not be opened.

So a page locator on a `primary` row shows that something was read, not that it
states the cause. When writing a `cause` row, quote the words that give the
reason. If there are none, use another claim type.

The two verified causes are narrow. 071 documents the reason the department
gave, which others dispute. 098 covers the flexible-sided prototype only.

## Using it

- Every batch submission is scored by `scripts/tier-causes.ps1` after import.
  Nothing new goes in the JSON: the tier comes from the `cause` rows the batch
  already writes, so the way to raise a lead's tier is to open the source from
  the time and record a locator that names the passage.
- A status reason that turns on a cause states the tier, for example
  `cause secondary_reported:` before the reason text. A Dormant lead whose
  obstacle is only `secondary_reported` says so in its `revisit_trigger`.
- Any count of causes published in a report cites both figures: how many are
  documented in a source from the time, and how many of those a second reader
  has confirmed. Never publish the first alone.
- A second reader confirming a basis row sets its `check` field in
  `data/evidence.csv` from `unchecked`, which is what moves a lead into the
  verified count. The value must start with `confirmed by`.

## Known limits

- The tier is about the cause only. The same distinction would be worth having
  for `performance` and `changed_constraint` claims and is not implemented.
- `not_located` is assigned to any lead with searches logged and no cause row.
  Its searches may not have targeted the cause. The value is right in substance
  for round 1, where every shallow pass was asked question 2, and should be
  corrected by override where it is not.
- `source_type` was assigned one reviewer deep and is not itself second-read.
  A tier is only as good as that field.
- Round 1 predates the cause-code prefix from
  [shallow-pass.md](shallow-pass.md) v0.4: 97 of 116 `cause` rows are
  unprefixed, so the cause code is not available for counting alongside the
  tier.

## Changes

- v0.1: first version. Ported from the shelved-antibiotics screen and applied
  to round 1.
