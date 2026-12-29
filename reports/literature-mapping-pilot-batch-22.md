# Literature mapping pilot, batch 22: the phrase index and retraction dependence · 2026-12-28

Two items from [issue #7](https://github.com/Tlazolt/skrbls/issues/7). Keyless free access only, one reader, no second check. The history test and the snapshot were not touched.

## Short answer

- **Phrase index.** The full-text set really is about 72 million works (71,859,767 today), and it matches a statement in running text well: 97.6% of one journal where the statement is expected in every article. It largely does **not** match running headers, page footers or author-affiliation lines. A phrase count is a count of works with the phrase in the indexed text, and a lower bound on works with it on the page.
- **Retraction dependence.** The join works with free data. From four retracted physics and engineering papers it gave seven works that used the retracted result in some way before the retraction, from three of the four. The fourth (an electrochemistry paper) gave none, mostly because citing sentences were not available. These are leads for a person to verify, not findings. A later retraction does not show that a citing work is wrong.

## 1. The phrase index

### Method

Following OpenAlex's [full-text counting reference](https://help.openalex.org/tutorials/measure-the-literature-reference/): `has_fulltext:true` with `fulltext.search.exact`, which matches title, abstract and full text, unstemmed. The frequency "established another way" is a journal's own requirement or page furniture: a phrase that should be on nearly every article. That expectation was then checked against the PDFs of works that did not match. Script: [mining/check-phrase-index.ps1](../mining/check-phrase-index.ps1).

### Counts

| Set | Phrase, and where it sits on the page | Full texts | Matched | Share |
|---|---|---:|---:|---:|
| *Energies*, 2019 to 2021 | "conflict(s) of interest", closing statement | 19,905 | 19,422 | 97.6% |
| *Energies*, 2019 to 2021 | "Creative Commons Attribution", first-page licence note | 19,905 | 178 | 0.9% |
| *Journal of Physics: Conference Series*, 2016 to 2018 | "Published under licence by IOP", first-page footer | 30,344 | 2,379 | 7.8% |
| *Journal of Research of the National Bureau of Standards* and its sections | "National Bureau of Standards", heading and running head | 4,307 | 1,542 | 35.8% |

The low shares are not empty records: the word "the" matches 4,306 of the 4,307 NBS full texts and 30,332 of the 30,344 conference papers.

### Checked against the PDFs

A seeded sample of 50 works from each of the three journals matched 15 (NBS), 49 (*Energies*) and 2 (conference series). PDFs of some misses were downloaded and converted with `pdftotext`.

| Misses opened | Phrase present in the PDF |
|---|---:|
| 8 NBS papers, 1934 to 1967 | 6 (the other 2 may be OCR damage; not examined) |
| 4 conference papers, 2016 to 2018 | 4 |
| 1 *Energies* paper, 2020 | 1 |

So the phrase is on the page and the search misses it. To see what is indexed, exact phrases from the same and similar works were then searched one work at a time:

- Body prose from 6 missed works: 5 matched. The one that did not came from a 1965 scan.
- Acknowledgement sentences from 5 matching *Energies* works: 5 matched.
- An affiliation line containing an institution's name ("Institute for Basic Standards"): not matched.
- In the one missed *Energies* paper, a closing thank-you to reviewers was not matched either, so single papers can have gaps at the end.

That headers and footers are dropped when PDFs are turned into structured text is my inference for the cause. OpenAlex says it extracts from PDFs; I did not inspect its extracted files, which are paid.

### The counts from 2026-12-23

| Phrase | 2026-12-23 | Today, exact, full-text works only |
|---|---:|---:|
| "work was discontinued" | 871 | 849 |
| "funding was withdrawn" | 728 | 699 |
| "was abandoned owing to" | 346 | 332 |
| "could not be pursued further" | 155 | 150 |

The design did not record the query form. The stemmed search with no full-text filter gives 1,390 and 1,486 for the first two today, so the 2026-12-23 figures look like the narrower form. `mine-phrases.ps1` already uses `fulltext.search.exact`.

**What this settles.** The low counts are not explained by the search covering only a small part of the 72 million. **What it does not settle.** How often these phrases really occur. There is no independent count for them, and recall on old scanned prose was tested on only six works.

**Practical consequence.** Do not use an affiliation, funder line or header as a search term. A stop statement in running text or acknowledgements is likely to be found.

## 2. Retraction dependence

### Method

1. Retraction Watch CSV from [Crossref's public repository](https://gitlab.com/crossref/retraction-watch-data): 74,980 rows. Retractions with a physics or engineering (PHY) subject and no life or health subject: 12,227. Of those, with a reason that bears on the reliability of results: 2,784.
2. Four picked **by hand** where a number or a model could be reused: not a random sample. Nothing in the excluded fields.
3. Citing works and citing sentences from the Semantic Scholar Graph API, keeping works dated before the retraction. Script: [mining/retraction-citers.ps1](../mining/retraction-citers.ps1). A keyword flag picks sentences to look at; it missed several of the works below, which were found by reading the sentences.

| Retracted paper | Retracted | Reason (Retraction Watch) | Citing works | Before retraction | Of those, no citing sentence | Flagged by keywords |
|---|---|---|---:|---:|---:|---:|
| Shorter half-life of samarium-146, [10.1126/science.1215510](https://doi.org/10.1126/science.1215510) | 2023-03-30 | Error in analyses and results; retraction recorded as "doing the right thing" | 144 | 132 | 91 | 8 |
| Imaged planet in the HD 131399 system, [10.1126/science.aaf9671](https://doi.org/10.1126/science.aaf9671) | 2022-04-14 | Error in analyses and results | 72 | 65 | 23 | 3 |
| Transport properties of iron at core conditions, [10.1038/nature14090](https://doi.org/10.1038/nature14090) | 2016-08-04 | Error in data and methods; not reproducible | 57 | 29 (1 undated) | 15 | 1 |
| Electrochemical ammonia synthesis in molten hydroxide, [10.1126/science.1254234](https://doi.org/10.1126/science.1254234) | 2020-08-14 | Contamination of materials; error in data | 646 | 350 | 326 | 0 |

The reasons are as the database records them. The publishers' notices were not opened.

### Leads

Each needs a person to read the work and judge how much its conclusions depend on the retracted result.

| Citing work | How it used the result | Read |
|---|---|---|
| Radiogenic p-isotopes from type Ia supernovae and galactic chemical evolution (2014), [10.1088/0004-637X/795/2/141](https://doi.org/10.1088/0004-637X/795/2/141) | States that all its calculations used the 68 Myr half-life. The same paper says the value was still debated and should be remeasured | Passages of [arXiv 1408.6643v1](https://arxiv.org/abs/1408.6643) |
| Formation age of the Nuvvuagittuq greenstone belt (2012), [10.1016/j.precamres.2012.07.009](https://doi.org/10.1016/j.precamres.2012.07.009) | States that all its samarium-neodymium ages are calculated with 68 Myr | Citing sentences only; the repository copy sits behind a bot check |
| Core formation and mantle differentiation on Mars (review, 2012), [10.1007/s11214-012-9935-8](https://doi.org/10.1007/s11214-012-9935-8) | States that the ages it presents were recalculated with the revised value | Citing sentence only; same obstacle |
| Stability of the planet in HD 131399 (2016), [10.1093/mnras/stw2821](https://doi.org/10.1093/mnras/stw2821) | Simulations adopt the discovery paper's orbit values. What they say about the system's fate assumes the object is a bound planet | Passages of [arXiv 1611.00007v1](https://arxiv.org/abs/1611.00007) |
| Formation of wide-orbit gas giants in multiple systems (2017), [10.3847/1538-3881/aa826e](https://doi.org/10.3847/1538-3881/aa826e) | A formation model worked through with this planet as its example | Abstract of [arXiv 1707.08127v2](https://arxiv.org/abs/1707.08127), and citing sentences |
| Formation models of the Kepler-11 planets (2016), [10.3847/0004-637X/828/1/33](https://doi.org/10.3847/0004-637X/828/1/33) | Interior model assumes the two kinds of electron scattering contribute equally to iron's resistivity, citing the retracted paper. One input among many | Passage of [arXiv 1606.08088](https://arxiv.org/abs/1606.08088) and its reference entry |
| Inner-core anisotropy from alloy plasticity (2016), [10.1002/2015GL067019](https://doi.org/10.1002/2015GL067019) | Weaker: cites it as indicating thermal convection is unlikely in the inner core, when choosing which models to focus on | Passage of [arXiv 1601.05674](https://arxiv.org/abs/1601.05674) and its reference entry |

arXiv versions may differ from the published ones. None of the seven has a retraction or correction row of its own in the CSV, checked by DOI.

**Already being revisited.** All three are known cases, not overlooked ones. Several citing works from before the retraction treat the half-life as disputed and quote both values or test both. Citing sentences from 2017 to 2020 say the HD 131399 object had already been reinterpreted as a background star. A half-life calibration dated 2026 exists ([10.1016/j.physletb.2025.140113](https://doi.org/10.1016/j.physletb.2025.140113)); title only, not read.

**Ammonia.** The citing sentences that were available repeat the reported efficiency or cite the work as background. I counted none of these as reliance. With 326 of 350 earlier citers lacking a sentence, this says little.

### What this shows about the method

- **It works for a reused number or a reused object**: a constant, an orbit, a coefficient. Citing sentences make the use visible.
- **Citation counts overstate dependence.** Many citers mention the paper in a list, or present it as one side of a dispute.
- **Missing citing sentences are the bottleneck**, unevenly by publisher and paper (35% to 93% of earlier citers had none). Closing it needs open full text of the citing works.
- **A keyword flag is too crude.** Scaling up needs each sentence classed as input, comparison, background or disputed, then a person on the "input" ones.
- **Nothing here is a dropped line of research.** It checks the error side of the design only. It did not look at whether a topic changed direction after the retracted paper, which is the second half of check 1.

## Limits reached

- OpenAlex without a key: 0.10 US dollars a day, shared by everyone on the IP address. A search call costs 0.001, so about 100 searches a day. This session stayed inside it, with 0.032 left at the end, including use by anything else on the same address. A larger test needs a key.
- PDFs refused to automated requests: Science, Nature, ScienceDirect, RSC, and bot checks at the HAL and BORIS repositories. None was worked around.
- No key was requested, no workflow run, and no email address or personal detail sent.

## Search log

Kept here and not in `data/searches.csv`, which records searches on catalog leads.

| Where | What | Coverage |
|---|---|---|
| OpenAlex works API | The counts, samples and one-work phrase tests above; source look-ups by journal name | As tabled |
| Publisher and repository PDFs | Misses and matches from the three journals; citing works | Where automated requests were served |
| Retraction Watch CSV | Filter by subject, nature and reason | Copy downloaded 2026-12-28 |
| Semantic Scholar Graph API | All citations of the four DOIs | Sentences missing as tabled |
| Crossref works API | "146Sm half-life measurement", from 2023 | 8 results, titles only |
