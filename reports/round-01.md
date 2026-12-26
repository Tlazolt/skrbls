# Round 1 · 2026-12-23, completed 2026-12-25

100 leads in 20 fields went through the shallow pass. **None came out Promising.** This page is the summary. The [independent audit](round-01-audit.md) examines the first pass in more detail, and its counts predate the changes described here.

## Result

| Status | Leads | Meaning here |
|---|---:|---|
| Rediscovered | 58 | It lapsed or stayed marginal, and others are already reassessing it |
| Refuted | 34 | Never lapsed: in continuous use or research |
| Dormant | 5 | The obstacle is documented and still holds: 022, 033, 070, 085, 100 |
| Inconclusive | 2 | Cause not established: 043, 055 |
| Screened | 1 | History holds, a Promising condition is missing: 058 |
| Promising | 0 | |

The counts are the latest decision per lead in [decisions.csv](../data/decisions.csv). `scripts/check.ps1` prints them.

## How the round ran

1. **First pass, 2026-12-23.** Ten agents each took ten leads (batches 01 to 10) under rubric v0.2. The shared allowance of 200 web searches ran out, and 21 leads got only one search.
2. **Review.** A second reviewer changed two statuses: 090 to Refuted, because its own reason says no lapse was found, and 022 to Dormant, because the modern work named is a different use. Both rows are under `claude:review`.
3. **Re-pass, 2026-12-25.** Four agents finished the pass for 27 leads (batches 11 to 14) with 84 further searches, under rubric v0.5. Batches 11 to 13 covered the 21 short leads. Batch 14 covered six leads that had a named unfinished item: 001, 012, 016, 071, 072 and 100. Every lead now has at least two logged searches.

The re-pass changed two statuses and confirmed 25:

- **001 Montana floodwater spreading, Screened to Refuted.** Water spreading never lapsed as a practice. The US Geological Survey evaluated the federal spreaders in 1961 to 1964, and the conservation service proposed revisions to its Waterspreading standard in June 2026. The condition of the Carter County dikes themselves is still undocumented.
- **007 Anidolic ceilings, Screened to Rediscovered.** A lighting firm and a chemical company built and monitored a ceiling daylight duct lined with film of more than 98% reflectance, 30 cm high, published in 2024. That duct depends on direct sun, so the overcast-sky case is still open.

## What this says about the catalog

Ninety-two of the 100 leads were in routine use or already being revisited. The catalog was built by naming well-known "lost technologies", and anything famous enough to be named that way has usually been picked up again. Round 2 leads should come from records of stopping, as [inclusion.md](../methodology/inclusion.md) sets out.

35 of the 100 catalog links were rated weak. The link is one unverified search hit per lead and should not be cited.

## Open questions worth a closer look

No lead is Promising, but 31 Rediscovered leads name a question that the modern work found does not answer. The re-pass scored those it covered. Scores are out of 100, from [scores.csv](../data/scores.csv), each by one reviewer.

| Lead | Score | Open question | Kind of work |
|---|---:|---|---|
| 006 Amunas (Peru) | 68.75 | What fraction of diverted wet-season water comes back as spring flow in the same dry season? The 2019 study assumed 0.5 and says recovery rates are unknown | Field gauging |
| 004 Johads (Rajasthan) | 67.5 | Do observed well levels through a drought show the buffer that the 2011 water-balance model predicts, against matched villages without johads? | Field data |
| 007 Anidolic ceilings | 63.75 | Under overcast sky, what daylight does an anidolic collector deliver through a 0.3 m duct lined with 98% film? | Desk study, ray tracing |
| 072 Cockerell raft | 55 | How much of the gap between the team's 1979 cost and the consultants' view comes from the assumed steel fabrication cost? The reports are digitised | Desk study |
| 071 Salter's duck | 55 | Which availability and cable-failure assumptions in the consultants' 1983 report separate its cost from the Edinburgh team's? A 1992 review computed 16.2% availability for that design against 52.9% for the 1991 design | Desk study, but the 1983 report was not found online |
| 100 Beach drainage (Dormant) | 55 | Across installations with control reaches, does sand gain track grain size, tide, waves or drain discharge? | Desk study from published site tables |
| 016 Einstein-Szilard refrigerator | 43.75 | Can a built unit hold below 0 °C with the condenser near 40 °C and report a measured efficiency? The only measured value is 0.25 at 8 to 14 °C | Bench test |
| 012 Iranian ice houses | 38.75 | How many millimetres of ice does a shaded basin make on a clear sub-zero night? No published figure is a measurement | One instrumented winter |
| 010 Sun-tracking daylighting | 36.25 | Annual lighting energy saved, measured over a full year and net of tracking power | Monitoring |

Four more carry a question but are not ranked:

- **036 Las Salinas solar still.** The output figure is settled: upwards of 5,000 gallons a day in summer when new, and the other figures in circulation are conversions of that number. What is open is why and when the plant closed, between 1902 and 1914. A 2015 thesis says historians have not established it.
- **002 Prism transoms.** How much light is lost when the awning sits above the transom instead of below it. One score is blank.
- **009 Light shelves (Refuted).** A 2018 review says no paper gives a cost-optimal, life-cycle analysis. Three searches found none since.
- **001 Floodwater spreading (Refuted).** What share of the 1960 Carter County dikes is intact in public imagery. A 2018 inventory did this for an Arizona watershed.

None of these is a recommendation. Each rests on one reviewer and a few searches.

## Limits of this round

- **One reviewer per lead.** The audit, the two review changes and the re-pass are the only second readings. The re-pass agents saw the first pass's evidence, so they were not independent of it.
- **Evidence checking.** [evidence-check.csv](evidence-check.csv) records a mechanical test on all 866 evidence rows: was the cited page fetched, and do the figures quoted in the claim appear on it. Figures were found for 486 rows. 250 rows quote no figures and 27 are inferences, so the test does not apply to them. 31 pages could not be fetched. 72 rows had figures missing, mostly on paywalled or script-rendered pages. Four rows were followed up by hand: two were confirmed (E0338 and E0818) and two could not be fetched. The test cannot tell whether a source supports a claim.
- **Sources.** Many rows rest on encyclopedia pages, abstracts or search snippets. Each row's `locator` says how much was read. No patent search, no non-English archives, no paywalled full text.

## Loose ends

- **058** (Screened) rests mainly on Wikipedia. **043** and **055** are Inconclusive.
- The audit questioned the Rediscovered status of **025** and **059**, where the modern work named may be a different use. Neither was re-passed.
- **071:** Salter's 2016 retrospective, the consultants' 1983 report and the Lords evidence (HL Paper 88, 1988) were not read.
- **001:** two percentages from the 1969 evaluation were read from damaged scan text and need a check against the page image.
- **007:** the 2024 paper's conclusion gives a daylight-autonomy figure that differs from its results section. A 2010 parametric study that may already cover duct size was read as an abstract only.
- 21 of the 31 Rediscovered leads with an open question are not scored, because they were not in the re-pass: 011, 013, 014, 017, 018, 032, 037, 041, 042, 044, 045, 048, 050, 051, 052, 054, 069, 074, 075, 080, 098.

## Next

Round 1 is closed. Open work is tracked in the repository's [issues](https://github.com/Tlazolt/skrbls/issues): the desk studies above, these loose ends, and round 2 from records of stopping. Two pilots ([phrase mining](phrase-mining-pilot-01.md), [NASA terminated programmes](ntrs-terminated-pilot-01.md)) have put six candidates in [mining/seeds.csv](../mining/seeds.csv).
