# Round 1 shallow pass · independent audit · 2026-12-23

> **Counts here predate the review.** This audit read the batch files before import. Two of its suggested changes (090 and 022) were then adopted, so the current totals are Rediscovered 57, Refuted 33, Dormant 5, and 90 leads in use or revisited. A seventh score row (070) was also imported. Current figures are in [round-01.md](round-01.md).

**Covers all 100 leads.** Batch 07 (leads 061 to 070) finished after the first version of this report and was added the same day.

The auditor did not run the shallow pass or write its rubric. The audit read the ten batch files as the agents wrote them, before import into `data/`, and applied the checklist in [inclusion.md](../methodology/inclusion.md#auditing-a-shallow-pass).

## Verdict

The agents' work is careful and can be trusted as a first screen. The round's catalog was the problem: it held almost no research that was dropped prematurely.

- **No lead was marked Promising.** 91 of 100 are either in continuous use or already being revisited by others.
- **Cited figures checked out.** Twelve quoted claims from six sources were opened and all twelve were found as stated.
- **Search depth was short for 21 leads** because the shared search allowance ran out, not through agent error.
- **About eight statuses are debatable**, mostly at the line between Rediscovered, Refuted and Dormant. None of the changes would produce a Promising lead.

## Results

| Status | Leads |
|---|---:|
| Rediscovered | 59 |
| Refuted (all "never lapsed") | 32 |
| Screened | 3 |
| Dormant | 4 |
| Inconclusive | 2 |
| Promising | 0 |

The catalog link was rated weak for 36 leads and wrong for none.

Reviewers differed in where they drew the line between Rediscovered and Refuted. One batch marked 6 of 10 Refuted and two others 1 of 10. Part of that is the mix of leads, and part is that "stayed in use the whole time" and "came back" are hard to separate for devices that shrank to a niche. The two statuses lead to the same action, so this matters for the record and not for ranking.

## Checks

### Spot check of sources

Six sources behind five leads were downloaded and searched for the quoted figures.

| Lead | Claim | Found |
|---|---|---|
| 033 | Persian wheel output 8-10 m³/h at 9 m; "old-fashioned and low in output"; 153 m³/h and 75% for a modernised wheel (FAO paper 43) | Yes, all three |
| 033 | Animal power costs 10-20 times more than electric; 14,000-18,000 litres/hour (Indian Farming, 2022) | Yes, both |
| 037 | About 830 kJ/kg of cold wasted in LNG regasification (npj Clean Water, 2022) | Yes |
| 091 | Ragged Chutes 40,000 cfm at 120 psi; demonstrator at around 71% efficiency | Yes, both |
| 096 | 480 km of brushwood groynes; 260,000 bundles bought a year (state agency brochure, 2019) | Yes, both |
| 100 | Thorsminde gained 30 m³/m while neighbours lost 25 m³/m; Nantucket maintenance failures | Yes, both |

One claim for 037 (wash water at 40 to 50 percent of ice mass) was not located by a text search of the page. That is not evidence it is absent.

This is a sample of 5 leads in 100, chosen to cover the scored leads and three batches. It was not random.

### Evidence quality

- **Leads with fewer than two searches (21):** 002 to 010, 015, 034, 035, 036, 057, 060, 065, 068, 086, 087, 088, 089. Nine of these are in batch 01, which got one search for the whole batch. Treat these verdicts as provisional.
- **Leads where half or more of the evidence rows cite Wikipedia (15):** 016, 025, 030, 034, 038, 055, 056, 057, 058, 060, 076, 077, 078, 086, 092. For 057 every row does.
- **Leads with no primary-source row (22):** 005, 011, 027, 029, 034, 035, 037, 047, 050, 055, 056, 057, 058, 059, 067, 068, 077, 078, 084, 091, 092, 100.
- Agents labelled snippet-only and abstract-only rows as the rubric requires, and said so when a search did not run. Several reasons state "current work was not searched", which is the right thing to write.

### Statuses the audit questions

| Lead | Given | Issue | Suggested |
|---|---|---|---|
| 090 Drain-water heat recovery | Rediscovered | Its own reason says "no actual lapse was found" | Refuted, never lapsed |
| 022 Paris compressed-air utility | Rediscovered | The modern work named (grid storage) is a different use. The reason says nothing improves the case for piped air | Dormant |
| 059 Gravity slate trains | Rediscovered | Battery regenerative haulage is a different mechanism | Dormant or Refuted |
| 025 Weight-loaded accumulators | Rediscovered | Proposed gravity storage is a different use, and 7 of 10 rows are Wikipedia | Re-check |
| 057 Edison battery railcar | Rediscovered | All evidence is Wikipedia. Modern battery trains are not a reassessment of that design | Re-check |
| 001 Floodwater spreading | Screened | Only one search ran. A 1969 evaluation of spreaders was found and not read. Current work not searched | Finish the pass |
| 007 Anidolic ceilings | Screened | One search. Current work not searched | Finish the pass |
| 009 Light shelves | Refuted | Correct, but it records a gap that a 2018 review names as missing (life-cycle payback). The status hides it | Keep, and log the gap |

### Scores

Seven leads carry scores and only one (100) is complete enough to rank, at 46.25 out of 100. Six have blanks for `change` or `gap`, which is correct under the rubric because those searches did not run. No score looked inconsistent with the rubric's anchor descriptions, though only three scored leads were read row by row. Lead 100 has gap 3 on the strength of a 2022 review calling for more study, which is a fair reading.

## What round 1 found that is worth keeping

No lead is Promising, but 30 Rediscovered leads and 2 Refuted leads carry a specific open question, and the current statuses do not rank them. On this auditor's reading of the agents' evidence, without further checking, these fit the project's target best:

| Lead | Why it fits | Open question as the agent wrote it |
|---|---|---|
| 071 Salter's duck, 072 Cockerell raft | A public programme ended in 1982 on a contested cost assessment. The stop was a funding decision, not a failed test | Which cost items explain the gap between the consultants' capital costs and lower estimates of the time? |
| 100 Beach dewatering | Stalled on inconsistent field results, not on a refutation | Across installations with control reaches, is sand gain associated with grain size, tidal range or wave energy? |
| 036 Las Salinas solar still | The headline yield may not be physically consistent | Does the 1883 account's yield per square metre fit a single-effect basin at that site? |
| 012 Iranian ice houses | Sources disagree by an order of magnitude on nightly ice build-up | How much ice per night does a shaded shallow basin build at such a site? |
| 007 Anidolic ceilings | A named modern material may remove a stated limit | With 99.6% reflective film, how much shallower can the duct be for the same daylight? |
| 001 Floodwater spreading | Public imagery could answer it as a desk study | What share of the 1960 dikes is intact, and do intact cells show more growth? |

Four of the seven are questions about whether an old number or an old judgement was right. That is the same kind of work as the error checks in [literature-mapping.md](../methodology/literature-mapping.md).

## What this says about the method

1. **Source of leads.** The catalog was built from prompts about well-known old technologies. Well-known ideas have mostly been revisited. Round 2 should draw from records of stopping: terminated programmes, abandonment wording in full text, theses without papers. See the channels in [inclusion.md](../methodology/inclusion.md#where-to-look).
2. **Intake check.** A ten-minute continuity check before the shallow pass would have closed most of the 91 without spending the search allowance on them.
3. **Status set.** Rediscovered needs splitting, so that "others are active and a named gap remains" can be scored and ranked.
4. **Search allowance.** A cap shared across ten agents ran out partway. Give each batch its own allowance, or run batches in turns that each get a fresh one.
5. **Re-runs needed.** Batch 01 in full, and the leads listed under "fewer than two searches".

## Limits of this audit

One auditor. Twelve claims in five leads were opened out of several hundred evidence rows. Status judgements above rest on the agents' evidence rows and not on new searches.
