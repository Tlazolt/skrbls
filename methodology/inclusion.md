# Lead inclusion rubric v0.3 · 2026-12-26

This rubric decides what enters the catalog and how a lead is found and vetted before anyone spends a shallow pass on it. It was written independently of [shallow-pass.md](shallow-pass.md), which governs what happens after a lead is in. The differences between the two are listed at the end with how each was settled.

## Target

The project looks for **research that was dropped prematurely**: a line of work that showed promise, then stopped or was lost for a reason that is worth re-examining with present-day abilities.

That target has four parts, and a lead needs all four.

1. **A line of research.** Someone was investigating a question and producing results. An old device, craft or farming practice is not a lead by itself. It becomes one only if a research question about it was opened and then left.
2. **Promise.** An identifiable source reports a measured result, a working demonstration or a reasoned prediction that was not answered.
3. **A stop.** The work ended, shrank to nothing or was never followed up, and the stop can be dated at least to a decade.
4. **A reason worth reviewing.** The stop was not a settled refutation of the idea. It came from a limit of the time (tools, money, people, institutions, fashion) or from a negative result that may itself have been weak.

Round 1 shows why the first part matters. Of the 100 leads in that round, the shallow pass marked none Promising, and 91 were either in continuous use or already being revisited by others. See the [audit](../reports/round-01-audit.md). Those leads were named from general knowledge of "lost technologies". Anything well enough known to be named that way has usually been revisited already. Leads should come from records of stopping, not from fame.

## The lead record

A lead is one row that states a claim someone could check. Record these fields at intake, in [data/intake.csv](../data/intake.csv), one row per lead. The row also holds `seed`, the seed it came from if any, and `second_reader`, who opened the anchor to confirm it. `scripts/check.ps1` requires a row for every lead numbered above 100. Unknown is an allowed value. A guess is not.

| Field | Content |
|---|---|
| `claim` | One sentence: who showed what, when. |
| `anchor` | The source that reports the result: DOI, report number, patent number, thesis record or archive locator. |
| `stop_signal` | What indicates the work stopped (codes below) and the source for it. |
| `stop_cause` | Cause code below, with the tier of the evidence under it: `primary_documented`, `secondary_reported` or `inferred`, as defined in [evidence-tiers.md](evidence-tiers.md). `stated` is no longer a value — it did not distinguish a minute written at the time from a review written in 2019. |
| `modern_lever` | The present-day ability that might remove the cause (codes below), or `none identified`. |
| `found_via` | The discovery channel (A to K below) and the exact query or record that surfaced it. |
| `aliases` | Other names for the same idea, including modern terms and other languages. |
| `grade` | A, B or C as defined under Gates. |

### Stop signals

| Code | Signal |
|---|---|
| S1 | A source says the work was discontinued, cancelled or shelved. |
| S2 | A funded programme, grant, trial or contract was terminated before its planned end. |
| S3 | The authors or lab stopped publishing on it and nobody else took it up (citation and authorship record). |
| S4 | A stated next step ("further work will...") has no later work carrying it out. |
| S5 | A thesis or report with a positive result has no derived publication. |
| S6 | Publication volume on the topic collapsed after a dated event. |

S3 to S6 are bibliometric. They suggest a stop but do not prove one. A lead that rests only on them is grade B at best.

### Stop causes and what to check for each

| Code | Cause | What "changed" would look like | Evidence to look for |
|---|---|---|---|
| T | Tool limit: instrument, computing, material, fabrication method or data did not exist | The missing tool now exists at usable cost | A source stating the limit, and a dated source for the tool |
| E | Economic: an input was too dear or a rival was cheaper | A price series for the input or the rival that has moved | Cost figures from the time and now, same basis |
| F | Funding or programme ended for budget or political reasons | Nothing needs to change. The question is whether results at termination were positive | Final reports, termination memos, budget records |
| P | People: death, retirement, lab closure, a student who left | Same as F | Obituaries, oral histories, lab pages, thesis records |
| I | Institutional: war, secrecy, company failure, blocking patent, language or regional isolation | Records declassified, patent expired, text translated or digitised | Declassification dates, patent status, translations |
| C | The field moved to a competing approach | The rival has hit a limit, or the neglected approach suits a new need | Reviews that compare the two, then and now |
| N | A negative result or critique ended it | The negative result was underpowered, used a method since shown to be unable to detect the effect, or was later contradicted | The negative paper itself, its sample and method, later re-tests |
| R | Regulatory, safety or ethical barrier | Rule changed, or a safer route now exists | The rule and its revision |
| X | Refuted on the merits by independent, repeated evidence | Not applicable | Replication failures, physical impossibility |
| U | Unknown | Not applicable | Record what was searched |

F, P and I are the most valuable causes because the idea was never tested against reality and lost. N is the route to the question of errors that misdirected a field: the audit is of the negative paper, not of the original idea. X leads are kept in the catalog as Refuted and as controls. They are not worked.

### Modern levers

`compute` (simulation, optimisation) · `ml` (pattern-finding in data the original workers could not analyse) · `sensing` (instruments, imaging, cheap sensors) · `materials` · `fabrication` (CNC, additive, microfabrication) · `bio` (sequencing, synthesis, gene editing) · `power` (cheap photovoltaics, batteries, power electronics) · `data` (records now public or digitised) · `rule` (regulation changed) · `cost` (an input became cheap) · `need` (a new problem makes an old answer relevant).

A lever must be named with a date and a source before it supports a Promising verdict. "Modern computing could help" is a hypothesis, not evidence.

## Gates

Each gate is pass, fail or unchecked. A pass needs a source that was opened.

| Gate | Question | Fail means |
|---|---|---|
| G1 | Is this a research line with an identifiable anchor source? | Reject, or rewrite as a narrower lead that does have one |
| G2 | Does the anchor report a result or an unanswered prediction? | Reject |
| G3 | Is there at least one stop signal? | Reject as "no stop found". Keep the row |
| G4 | Does a quick continuity check (below) find the same work under way now? | Enter as Rediscovered without a shallow pass |
| G5 | Is the cause something other than X? | Enter as Refuted, keep as a control |
| G6 | Is it specific: a named result, people or programme, and a decade? | Send back to be narrowed |
| G7 | Is it in scope for safety (below)? | Reject and do not develop |

**Grades.** A: G1 to G6 pass with sources, and the stop signal is S1 or S2. B: G1 to G3 pass, something else is unchecked or the stop signal is bibliometric only. C: an idea from memory or a list with no anchor yet. Grade C entries go to the seed list, [mining/seeds.csv](../mining/seeds.csv), and are not counted as leads or given a shallow pass until they reach B.

**Safety scope (G7).** Leave out any lead whose revival would mainly provide a means of mass harm: weapons work, enhancement of pathogens, toxic agent production. Old weapons programmes are a rich source of terminated research, so this needs saying. Spin-off results from such programmes with ordinary civil use are in scope.

### Continuity check for G4

Ten minutes, three look-ups, all logged:

1. Works citing the anchor in the last ten years (OpenAlex or Semantic Scholar `cited_by`). Read the titles.
2. One search of the modern functional description, not the historical name. The idea may live under another name.
3. One search for a review from the last ten years.

If these show an active field, the lead is Rediscovered at intake. That costs ten minutes instead of a shallow pass.

## Where to look

Each channel finds a different kind of stop. Record the channel for every lead so that yield can be compared between channels later.

| | Channel | Finds | Where | Typical query or filter |
|---|---|---|---|---|
| A | Abandonment wording in full text | S1, S4 | OpenAlex full-text search, CORE, PubMed Central, Internet Archive Scholar | Exact phrases: "was discontinued", "work was not continued", "funding was withdrawn", "was abandoned owing to", "beyond the capabilities of", "awaits the development of", "no further work was", "could not be pursued" |
| B | Terminated public programmes | S2, cause F | OSTI.gov (US energy), NASA NTRS, DTIC (US defence, civil topics only), UK National Archives, EU CORDIS, NSF and NIH award records | "final report" with "terminated", "cancelled", "phase II was not funded"; awards that ended early |
| C | Terminated trials and shelved compounds | S2, causes E, F | ClinicalTrials.gov `why_stopped`, ChEMBL and Open Targets for candidates dropped in development | Status terminated or withdrawn, reason not efficacy and not safety: "sponsor decision", "funding", "slow accrual", "business reasons" |
| D | Citation patterns | S3, S6 | OpenAlex snapshot, OpenCitations | See [literature-mapping.md](literature-mapping.md): uncited positive results, papers cited only decades later, topics whose output collapsed |
| E | Theses without papers | S5, cause P | OpenAlex dissertations, OATD, NDLTD, DART-Europe, national repositories | Dissertations with no later work by the same author on the same topic |
| F | Field-ending negatives | cause N | Citation contexts, reviews, histories of a field | "was shown not to", "failed to confirm", "laid to rest", followed by a drop in output |
| G | People and memory | causes P, I | Obituaries, festschrifts, oral histories (AIP, Caltech, Royal Society memoirs), Nobel and prize lectures | "never returned to", "had to abandon", "regretted", "ahead of its time" |
| H | Patents | S3, cause E or I | Google Patents public data, Espacenet | Lapsed for non-payment, never assigned, then cited by patents decades later |
| I | Other languages and regions | cause I | Pre-1980 German, Russian, Japanese and French literature. Translation journals. J-STAGE, CyberLeninka, Gallica | The modern functional term translated, with pre-1990 date limits |
| J | Reference chaining | any | The references and citing works of each included lead | One generation each way |
| K | Revived cases as templates | any | Histories of ideas that did come back | Ask what the analogous neglected neighbour is today |

Rules that apply to every channel:

- Log every query with date, index, result count and how many results were read, in `data/searches.csv`. For a candidate that is still a seed, put its seed ID in the `lead` column.
- Fix a stopping rule before searching: the first N results, or all results if fewer.
- A hit is a pointer. Open the source before recording a claim from it.
- Memory may suggest a query. It is never an anchor and never evidence.
- No one channel may supply more than a third of a round. Channels A to E must together supply at least half, because they start from a record of stopping and not from a name someone already knows.

## Vetting a candidate for inclusion

About fifteen minutes per candidate, in this order. Stop at the first failure and record it.

1. **Existence.** Open the anchor. Confirm author, date and that it says what the hit suggested. Record the locator.
2. **Result.** Copy the key figure or claim exactly as written, with its conditions and comparator if given.
3. **Stop.** Find the stop signal. For S1 and S2, quote the sentence. For S3 to S6, record the counts and the date range checked.
4. **Cause.** Code it, and tier it by [evidence-tiers.md](evidence-tiers.md). Only a passage read in a source from the time is `primary_documented`. Later accounts often give a tidy reason that the records of the time do not support, which is why a review naming a cause is `secondary_reported` and is treated as the route to the record from the time rather than as the answer. If no source states a cause, record whether you searched and found nothing or did not search.
5. **Aliases.** List at least two other names, including the modern functional term.
6. **Continuity.** Run the three look-ups under G4.
7. **Duplicate check.** Search the catalog for the aliases. Link related leads instead of adding a second row.
8. **Grade and enter**, including rejected candidates with the gate that failed.

## Guarding against our own bias

- **Fame.** Record `found_via` honestly. If a lead was named from memory, it is grade C until a channel A to J record supports it.
- **Good stories.** A neat account of a lone inventor ignored by the establishment is a reason for more checking, not less. Seek the dullest explanation first: it did not work well enough.
- **Search misses.** Finding nothing shows that the search found nothing. Record the search and its limits.
- **Seeded controls.** Put known cases into each round without marking them: a few that were dropped and later revived (they should come out Rediscovered) and a few that were rightly abandoned (they should come out Refuted). If reviewers get the controls wrong, the round's other verdicts are suspect. Choose controls from sourced histories and keep the list out of the reviewers' brief.
- **Second reader.** A second reviewer re-checks one lead in ten, chosen at random, plus every Promising lead. They open the sources and record agreement or disagreement per field. Report the agreement rate with each round.
- **Yield by channel.** After each round, tabulate status by `found_via`. Move effort toward channels that yield Promising and Screened leads.

## Auditing a shallow pass

Used for the [round 1 audit](../reports/round-01-audit.md) and reusable for later rounds.

| Check | Pass condition |
|---|---|
| Status follows from evidence | Every condition the status definition requires has an evidence row of the matching `claim_type` |
| Deciding claim was read | The row that decides the status has a locator that is a page or section, not `abstract only` or `search snippet only` |
| Source strength | The deciding row is not from a general encyclopedia. Wikipedia can point to a source but should not be the source |
| Cause is sourced | A `cause` row exists and is not `inference`, or the reason says the cause is unknown |
| Cause tier is stated | Any claim that the cause is known names its tier, and a verified claim names a `primary_documented` basis row that a second reader has checked |
| "Never lapsed" is dated | A Refuted lead shows use or research at two or more dates spanning the supposed gap |
| "Rediscovered" is specific | The modern work named addresses the same question, not only the same device family |
| Open question is narrow | It names what would be measured and against what |
| Scores match anchors | Each score agrees with the rubric's 0, 2 and 4 descriptions. Gap of 3 or 4 has a source saying the work is missing |
| Budget met | The lead had the minimum number of searches. If not, the shortfall is stated |
| Spot check | For a sample, the reviewer opens the URL and confirms the claim is there |

## Differences from the shallow pass, and how they were settled

Raised against shallow-pass v0.2. Settled on 2026-12-24 in shallow-pass v0.4 unless marked open.

1. **Scope.** Settled. From round 2 a lead must pass the gates here before it gets a shallow pass. Round 1 leads predate this, and most would have stopped at G1 or G4.
2. **Rediscovered is too wide.** Settled without a new status. A Rediscovered lead that names an open question is scored, so it can be ranked. A separate `Active-gap` status would need the import and check scripts changed and can follow if the scored set grows.
3. **Cause codes.** Settled. A `cause` evidence row starts with the cause code and a colon. The tier is derived, not written into the claim.
4. **Intake check.** Settled. The continuity check under G4 runs at intake.
5. **Scoring impact.** Open. Impact is scored before anyone knows whether the idea works. The suggestion is to score it only for Promising leads and rank the rest on change, gap and evidence. Round 1 has two complete score sets, too few to judge, so decide after round 2.

## Changes

- v0.3: `stop_cause` carries an evidence tier instead of `stated` or `inferred`. See [evidence-tiers.md](evidence-tiers.md).
- v0.2: seed list named, differences from the shallow pass settled or marked open.
- v0.1: first version.
