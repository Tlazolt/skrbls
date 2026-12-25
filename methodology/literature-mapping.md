# Mapping the literature for dropped research · design v0.1 · 2026-12-23

**Status: a design, not a built system.** Updated 2026-12-24: the first two steps under "Suggested order of work" have each had a pilot, on [abandonment phrases](../reports/phrase-mining-pilot-01.md) and [terminated NASA programmes](../reports/ntrs-terminated-pilot-01.md). Nothing else here has been run beyond the counts under "What was measured today", which means 2026-12-23.

## The question

Can we work through the whole published scientific record, and then theses and unpublished work, in a way that finds research dropped prematurely and also finds errors that sent people in the wrong direction?

## Short answer

Partly, and enough to be worth doing.

- **The map exists and is free.** Open catalogues list about 300 million scholarly works with authors, dates, topics and who cites whom. That whole graph can be downloaded and analysed on one machine.
- **Reading everything is not possible.** About half of those works have an abstract and about a quarter have machine-readable full text. Most of the rest is behind paywalls or was never digitised well. Coverage is thinnest for 1950 to 1999, which is the period most likely to hold dropped work that modern tools could reopen.
- **So the method is a funnel, not a read-through.** Cheap signals computed over everything pick out a small share. Text is read only for that share. A language model or a person reads only what survives.
- **Unpublished work is reachable only at the edges.** Deposited theses, government technical reports, grant records and trial registries are open. Lab notebooks, rejected papers, failed theses that were never deposited and company research are not.
- **Error-finding is feasible for specific kinds of error**: reliance on retracted work, claims that changed as they were cited, and negative results that closed a topic but were too weak to do so. It cannot certify that a field is right.

## What can be accessed

Counts marked * were measured today from the OpenAlex API. Other figures come from the linked pages and were not re-checked.

| Source | What it holds | Access |
|---|---|---|
| [OpenAlex](https://developers.openalex.org/api-reference/authentication) | 301,410,013 works*. 156,121,143 with abstract*. About 71.8 million with searchable full text. 13,538,667 dissertations*. 93,020 flagged retracted*. Citation links, topics, authors, institutions, funders | Bulk snapshot is free. API is paid per call with a small free daily allowance. A free key needs an email address, so only the owner requests one. The repository now holds a key as an Actions secret |
| [Semantic Scholar datasets](https://api.semanticscholar.org/datasets/v1/release/latest) | Paper graph, abstracts, citation contexts with intent labels, ready-made SPECTER2 embeddings for about 120 million papers, parsed full text for open-access papers ([S2ORC](https://github.com/allenai/s2orc), 12.7 million or more) | Free with an API key. S2ORC by request |
| [CORE](https://core.ac.uk/services/dataset) | Open-access papers and repository deposits. Its pages give between 40 and 46 million full texts held directly | Older bulk datasets free on registration. Recent ones licensed |
| PubMed Central open-access subset, arXiv, bioRxiv and medRxiv | Full text for biomedicine, physics, mathematics, computing | Free bulk access |
| [Retraction Watch data via Crossref](https://crossref.org/documentation/retrieve-metadata/retraction-watch/) | Retractions, corrections and expressions of concern with reasons. A [public copy](https://datahub.io/core/retractions) lists about 75,000 notices | Free CSV, updated daily |
| OpenCitations, Crossref | Open citation links and publisher metadata | Free |
| Theses: OpenAlex dissertations, [OATD](https://www.oatd.org/faq.html), NDLTD, DART-Europe | Several million open theses. Sources disagree on the exact count | Free search. Harvest by OAI-PMH from repositories |
| Technical reports: OSTI.gov, NASA NTRS, DTIC public collection | Final and progress reports of public programmes, including cancelled ones | Free, with APIs |
| Grants: NIH RePORTER, NSF awards, EU CORDIS, UKRI Gateway to Research | What was funded, for how long, and whether it ended early | Free |
| ClinicalTrials.gov, ChEMBL, Open Targets | Trials with a stated reason for stopping. Drug candidates and how far they got | Free. Connectors are already available in this workspace |
| Patents: Google Patents public data, Espacenet | Full text, legal status, citations | Free, with query limits |

### Coverage by period

Measured today by the session that ran the round 1 shallow pass, from OpenAlex. I re-checked the four totals marked * above and not the breakdown.

| Period | Works (millions) | With abstract | With full text |
|---|---:|---:|---:|
| Before 1900 | 2.19 | 20% | 43% |
| 1900 to 1949 | 6.82 | 20% | 22% |
| 1950 to 1979 | 20.27 | 27% | 11% |
| 1980 to 1999 | 40.12 | 39% | 11% |
| 2000 to 2009 | 51.62 | 50% | 14% |
| 2010 to 2019 | 90.33 | 57% | 24% |
| 2020 to 2026 | 88.34 | 62% | 38% |

About 183 million works are closed access. Of 29.6 million works dated before 1980, about 19.1 million are English, 3.5 million German, 1.9 million Japanese, 1.8 million French and 0.53 million Russian. The Russian figure is far too low to represent Soviet science, so that literature is largely missing from the map.

### What cannot be reached

- Paywalled full text, unless the user has licensed text-mining access. Unlicensed copies are not an option for this project.
- Work that was never written up: negative results, abandoned experiments, notebooks.
- Rejected manuscripts and grant proposals that were not funded.
- Theses that failed or were never deposited. Most repositories hold only passed theses, and coverage before about 2000 depends on later scanning.
- Company research, apart from patents and the occasional published paper.
- Much pre-1990 non-English literature.

A search of this corpus that finds nothing therefore says little. The gaps are largest where dropped work is most likely to sit.

## What was measured today

Exact-phrase counts across the OpenAlex full-text set, one call each, no key:

| Phrase | Works |
|---|---:|
| "work was discontinued" | 871 |
| "funding was withdrawn" | 728 |
| "was abandoned owing to" | 346 (169 dated before 1980) |
| "could not be pursued further" | 155 |
| "beyond the scope of present instrumentation" | 0 |

Two things follow. Abandonment wording returns sets small enough to read in full, which makes channel A in [inclusion.md](inclusion.md) practical now. And the counts look low for a set of about 72 million texts, so the phrase index may cover less than the headline figure. Check that against a phrase with a known frequency before relying on it. The results themselves were not read.

## The funnel

Each layer is cheaper per item than the next and passes on a small share.

| Layer | Runs over | Does | Cost |
|---|---|---|---|
| 0. Graph | All 300 million records | Load the OpenAlex snapshot (about 755 GB as compressed JSON lines, per the other session's reading of the docs) into a columnar store such as DuckDB or Parquet files | One workstation with 2 TB of disk, or BigQuery. Days, not weeks |
| 1. Structure signals | All records | Compute the signals below from dates, citations, authors and funders. No text needed | Hours of batch queries |
| 2. Text signals | Works with full text, limited to layer 1 candidates and their neighbours | Find stop statements, stated limits, unfinished next steps | Phrase search first, then a small classifier |
| 3. Cause and lever | Tens of thousands of candidates | Code the stated cause. Join to a table of when each capability arrived | A cheap language model per candidate |
| 4. Continuity | Thousands | Look for the same idea later under another name, using embeddings, citations and patents | Embedding look-ups |
| 5. Shallow pass | Hundreds | The existing rubric, with sources opened | Agent or human time |

### Layer 1: signals that need no text

| Signal | Definition | Suggests |
|---|---|---|
| Stranded result | Cited steadily for some years, then citations fall to near zero with no later work by the authors on the topic | S3 |
| Topic collapse | A cluster of related works whose yearly output drops by most of its level within five years and stays down | S6. Then find the dated event |
| Lone-lab topic | A cluster where one group wrote most of the papers and that group's output ended | Cause P |
| Thesis orphan | A dissertation with no later work by its author that cites it or shares its topic | S5 |
| Funding cliff | Papers acknowledging one award, ending when the award ends, with no successor award | S2, cause F |
| Late citation | A paper ignored for decades that has begun to be cited. Known in bibliometrics as a "sleeping beauty" | Someone else has noticed. Useful as a control and as a pointer to still-ignored neighbours |
| Closing paper | A critical or negative paper that is the most-cited item in a cluster at the moment the cluster's output falls | Cause N. Candidate for the error audit below |
| Isolated literature | A cluster in one language or country with almost no citations from outside | Cause I |

None of these proves a stop was premature. Most collapsed topics collapsed because they were finished, absorbed or wrong. Expect low precision at this layer: the purpose is to shrink 300 million to something layers 2 to 4 can afford.

### Layer 3: matching causes to capabilities

Keep a small table of capabilities with the year each became practical and a source: for example cheap sequencing, GPU computing, additive manufacture, lithium cells, low-cost photovoltaics, cryo-electron microscopy, CRISPR editing, large public datasets. A candidate whose stated limit matches a capability that arrived after its stop date moves up. This is the step that turns "it stopped" into "the reason may have gone", and it is the one most exposed to wishful matching. Every match needs the limit quoted from the source.

### Layer 4: has it come back under another name?

Embed the candidate's abstract and search works published after the stop date for close neighbours that do not cite it. Semantic Scholar publishes ready-made embeddings, so this needs no model run for papers it covers. Close uncited neighbours mean either independent rediscovery (the lead is Rediscovered, and the pair is itself a finding worth recording) or a naming gap. No neighbours means the search found none, which is weak evidence given the coverage gaps.

## Finding errors that misdirected a field

Five checks, in order of how ready they are to run.

1. **Dependence on retracted or corrected work.** Join the Retraction Watch list to the citation graph. For each retracted paper, find works that cite it and were published before the retraction, and the topics whose direction changed after it appeared. Ready now: both datasets are free.
2. **Closing-paper audit.** Take the closing papers from layer 1. For each, record sample size, method, detection limit and what it claimed. Ask whether the method could have detected the effect, and whether later work contradicts it. This is where a weak negative result that ended a promising line would show up.
3. **Claim drift.** Follow one specific claim through its citations using citation-context data. Flag cases where the citing sentence states something stronger than, or contrary to, the cited paper. Works at small scale with a language model reading pairs of sentences. Needs full text on both sides.
4. **Statistical self-consistency.** Tools such as statcheck and the GRIM test recompute reported statistics and flag impossible values. They apply mainly to fields with standard reporting, such as psychology and medicine.
5. **Replication records.** Collected replication results show which headline findings failed on repetition. Coverage is narrow.

Candidate cases for calibrating these checks, to be verified against sources before use: the 1954 negative study that discouraged work on stomach bacteria and ulcers for decades, the human chromosome count of 48 that stood from the 1920s to 1956, and the 2006 Alzheimer's paper retracted in 2024. These are from memory and are not evidence until sourced.

These checks find specific, checkable faults. They do not find errors that were never written down, shared assumptions nobody states, or wrong results that are internally consistent.

## Testing whether any of this works

Before trusting the funnel, test it on history.

1. Build a list of ideas that were dropped and later revived, each with a sourced stop date and revival date. Candidates to verify: neural networks, mRNA therapeutics, phage therapy, sodium-ion batteries, molten-salt reactors.
2. Build a list of ideas that were dropped and stayed dropped for good reason. Candidates to verify: polywater, N-rays, cold fusion.
3. Freeze the data at a date before each revival. Run the funnel on only what was published by then.
4. Measure how many of the revived cases the funnel ranks in its top thousand, and how many of the rightly dropped cases it wrongly promotes.

If the funnel cannot recover known revivals from the data available at the time, its other output should not be trusted. This test needs only layers 0, 1 and 4 and no reading budget.

## Rough cost

These are arithmetic on stated assumptions, not quotes.

- **Graph and structure signals:** storage and one machine. No per-item cost.
- **Embeddings:** none for papers Semantic Scholar already covers.
- **A language model over every abstract:** 156 million abstracts at about 250 tokens is about 39 billion tokens. At an assumed 0.10 to 1.00 US dollars per million input tokens that is about 4,000 to 39,000 dollars. Not justified before the history test passes.
- **A language model over all open full text:** about 72 million texts at an assumed 8,000 tokens is about 570 billion tokens, or 57,000 to 570,000 dollars on the same assumption. Not sensible. Read full text only for layer 2 candidates.
- **OpenAlex API:** per the other session's reading of the docs, 0.0001 dollars per filter call and 0.001 per search call. A phrase-mining pilot of a few thousand calls costs a few dollars. The no-key allowance is 0.10 dollars a day shared by IP address.

## Suggested order of work

1. **Phrase mining pilot (channel A).** A few hundred abandonment phrases, pre-2000 results, read and graded with the inclusion rubric. Needs an OpenAlex key and a few dollars. Gives the first leads that start from a record of stopping.
2. **Terminated trials and programmes (channels B and C).** Structured stop reasons, free, connectors already present.
3. **Retraction dependence (error check 1).** One join of two free datasets.
4. **History test** on one field, using the snapshot.
5. Only then the full layer 1 signals across all fields.

Steps 1 to 3 need no large download and could run this week. Step 4 needs the snapshot and about 2 TB of disk.

## Decisions for the user

- Done: an OpenAlex key is held as a repository secret and used by the phrase-mining workflow.
- Whether to download the snapshot locally or use a cloud warehouse.
- Whether any licensed full-text access is available.
- Which field to use for the history test.
