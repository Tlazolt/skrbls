# Round 1 · 2026-12-23

100 leads in 20 fields went through the shallow pass under [rubric v0.2](../methodology/shallow-pass.md). **None came out Promising.** This page is the summary. The [independent audit](round-01-audit.md) examines the batches in more detail.

## Result

| Status | Leads | Meaning here |
|---|---:|---|
| Rediscovered | 57 | It lapsed or stayed marginal, and others are already reassessing it |
| Refuted | 33 | Never lapsed: in continuous use or research |
| Dormant | 5 | The obstacle is documented and still holds: 022, 033, 070, 085, 100 |
| Screened | 3 | History holds, a Promising condition is missing: 001, 007, 058 |
| Inconclusive | 2 | Cause not established: 043, 055 |
| Promising | 0 | |

The counts are the latest decision per lead in [decisions.csv](../data/decisions.csv). `scripts/check.ps1` prints them.

Ten agents each took ten leads. A second reviewer then changed two statuses: 090 from Rediscovered to Refuted, because its own reason says no lapse was found, and 022 from Rediscovered to Dormant, because the modern work named is a different use. Both rows are in the decisions table under `claude:review`.

## What this says about the catalog

Ninety of the 100 leads were in routine use or already being revisited. The catalog was built by naming well-known "lost technologies", and anything famous enough to be named that way has usually been picked up again. Round 2 leads should come from records of stopping, as [inclusion.md](../methodology/inclusion.md) sets out.

35 of the 100 catalog links were rated weak. The link is one unverified search hit per lead and should not be cited.

## Closest to an open question

These are not recommendations. Each needs the missing searches before anyone relies on it.

| Lead | Open question | What is missing |
|---|---|---|
| 001 Montana floodwater spreading | What share of the dikes recorded in the 1960 survey is still intact, and do intact cells stay greener than nearby ground? | No source says the system lapsed. Current work was not searched. A 1960 evaluation by Miller and others was found and not read. |
| 007 Anidolic ceilings | Would modern high-reflectance film allow a much shallower duct for the same daylight? | The link to newer film is the reviewer's inference. Current work was not searched. |
| 100 Beach drainage | Across installations with control reaches, does sand gain track grain size, tide or waves? | Dormant. Newer work was not adequately searched. |
| 036 Las Salinas solar still | Two sources give output figures that cannot both be right. | An 1883 account and a 2016-17 article on the closure were found and not read. |
| 016 Einstein-Szilard refrigerator | Reported efficiency is far below the theoretical figure. | Prototypes after 2008 were not checked. |

The audit adds three Rediscovered leads whose open question is whether an old figure or judgement was right: 071 and 072 (the cost assessment that ended the UK wave programme in 1982) and 012 (sources disagree tenfold on nightly ice yield). Under rubric v0.4 these are scored in round 2.

## Limits of this round

- **Search budget.** A session allows 200 web searches per turn, shared by all agents. It ran out. Leads 002-010, 015, 034, 035, 036, 057, 060, 065, 068 and 086-089 have fewer than two logged searches and are provisional. Batch 01 ran a single search for its ten leads.
- **One reviewer per lead.** The audit and the two changed statuses are the only second reading.
- **Evidence checking.** [evidence-check.csv](evidence-check.csv) records a mechanical test on all 682 evidence rows: was the cited page fetched, and do the figures quoted in the claim appear on it. Figures were found for 392 rows. 210 rows quote no figures and 13 are inferences, so the test does not apply to them. 20 pages could not be fetched. 47 rows had figures missing, mostly on paywalled or script-rendered pages. Three of the 47 were followed up by hand: one was confirmed (E0338, where the page spells the number out), and two could not be fetched at all. The test cannot tell whether a source supports a claim.
- **Sources.** Many rows rest on encyclopedia pages or abstracts. Each row's `locator` says how much was read. No patent search, no non-English archives, no paywalled full text.
- **Scores.** Only seven leads carry scores, and two have a complete set. The ranking is not meaningful yet.

## Next

1. Top up the provisional leads, at most 50 leads per turn.
2. Build round 2 from stop records, under the inclusion rubric. Two pilots have started this: [phrase mining](phrase-mining-pilot-01.md) and [NASA terminated programmes](ntrs-terminated-pilot-01.md). Their six candidates are in [mining/seeds.csv](../mining/seeds.csv) and none is a lead yet.
3. Read the sources already identified for 001 and 036.
4. Score 012, 071 and 072.
