# Screening protocol

**Status: registered on OSF ([10.17605/OSF.IO/5A4NM](https://doi.org/10.17605/OSF.IO/5A4NM), 2027-01-02 UTC / 2027-01-01 PST), revised after piloting.** This protocol was
not written before extraction started. A pilot of eighteen compounds was
extracted first, and several decisions here — two reason codes, then a third, the
1909–1980 window, the two-mode screen — were shaped by what that pilot found.
`docs/amendments.md` records which, and when. Nothing in this document should be
read as prospectively specified unless that file says it was.

What *has* not happened is systematic screening of the harvested corpus. The
rules below are fixed before that begins, and `docs/screening-validation.md`
sets out how they may and may not be changed once it has.

## Question

For antibacterial compounds reported between 1909 and 1980 and not developed
into sustained clinical use: what reason is recorded for stopping, and does that
reason still hold under present-day conditions?

These are two questions with different evidence standards. Per the Q10 decision
(2026-12-30; `docs/decision-memo.md`), the historical evidence map is registered
as Primary Objective 1 (Paper 1, standalone) and present-day reassessment is
deferred to a separate staged future objective. The historical question is
answerable from the literature. The present-day question needs subject-matter
expertise this project does not have.

The window opens at 1909, with Ehrlich's salvarsan — the first deliberately
screened antimicrobial, and the start of the practice this review is searching
through. It takes in the 1920s and 1930s, which matter because that is where
phage therapy and the early antibacterial dyes were abandoned, and because
pyocyanase work goes back to 1899. It closes at 1980, after the large natural
product screening programmes wound down.

Volume is the only reason to have a window at all. The yield is expected to be
thin at both ends — before penicillin there is little to find, and after the
1960s little was being shelved — so findings are reported by decade, and the
thin decades are themselves a result worth stating.

## Unit of analysis

The proposed unit is a compound–region–indication development programme.
The current sheet is a pilot inventory of compounds only. Its unique compound
key cannot represent multiple programmes. Before registration resolve Q2 and
choose a key. Until then these are provisional labels, not analytic denominators.
Do not bury additional programmes in notes or count the pilot as search yield.

This needs saying because four units were previously mixed:

| Unit | Where it appeared | Status now |
| --- | --- | --- |
| Chemical compound | one row per compound | The row key |
| Development programme | implied by "development stopped" | What the coded reason describes |
| Compound in a region | fusidic acid "never approved in the US" | Recorded in `development_status` as `region_specific_use`, with the region in `notes` |
| Publication | the screening passes | A screening unit only; never an extraction unit |

The same compound may have different histories in different countries. Fusidic
acid was never approved in the United States and is in use elsewhere;
nitroxoline is used for urinary infection in parts of Europe; cycloserine is in
second-line tuberculosis use. A single global verdict on any of these would be
false. **Whether the review concerns global discontinuation, regional
discontinuation, or both, is the single most consequential open decision in the
project** and is Q2 in the decision memo. Cycloserine alone is flagged pending. Reassess every regional row before counting any of them.

### What "sustained clinical use" means

Under the provisional global definition, a compound is in sustained clinical use if it is currently used in routine
clinical practice for a bacterial infection in at least one jurisdiction with a
functioning regulator, continuously rather than as a recovered last resort.

By that definition colistin is **not** in sustained use for this review's
purposes: it was discontinued and brought back. That is why it is a
`revived_comparator` and not an exclusion. Cycloserine, by contrast, appears to
be in continuous second-line use and would be excluded — which is exactly why its
eligibility is flagged rather than quietly decided.

### What the date window applies to

**The window applies to the first published report of antibacterial activity for
the compound.** Not to the discovery, not to the historical decision, and not to
the publication date of the evidence we read about either.

This separation matters because evidence about an in-window event often sits
outside the window. The 1981 paper making water-soluble siomycin-A derivatives
is evidence about a compound first reported in 1961; a 2026 review of heliomycin
is evidence about 1951. Both are admissible as evidence and neither is in the
population.

So:

- `first_reported` is the year used for the window, and `first_reported_source`
  records how that year is known. Nine rows currently carry a year that has not
  been traced to a primary report, and the field says so.
- A **source** may be of any date. An out-of-window source used as evidence
  about an in-window compound is fine, and is recorded as such.
- A **record** matching a listed alias is kept by pass 1, whatever
  its year, but an out-of-window one is marked `control_out_of_window` and
  enters no review denominator.

## Denominators

Reported counts state which of these they are over. Nothing is reported over
"all rows in the table".

| Denominator | What is in it |
| --- | --- |
| Review population | `record_class = review_population`. The only denominator for prevalence claims. |
| Verified reasons | Rows at `reason_evidence_tier = primary_documented`. **Currently zero.** |
| Secondary-reported reasons | Rows at `secondary_reported`. Descriptive only, reported separately and never added to the verified count. |
| Revived comparators | `record_class = revived_comparator`. Proof cases. Reported separately. |
| Out-of-window controls | `record_class = out_of_window_control`. Audit and calibration only. |
| Pending eligibility | `record_class = pending_eligibility_decision`. In no denominator at all. |

## Sources

- PubMed / MEDLINE, including pre-1966 OLDMEDLINE records
- *The Journal of Antibiotics* archive (and its predecessor, Japanese-language)
- Soviet-era journals: *Antibiotiki*, *Antibiotiki i Khimioterapiya*
- Berdy's antibiotic compendia, as an index into the primary literature
- Patent records, for compounds that were claimed and never filed on again

Non-English sources are a deliberate target, not an afterthought. A compound
described only in Russian or Japanese in 1962 has had sixty years of the field
not reading it, and whether that contributed to its abandonment is one of the
questions this review asks — a hypothesis to be tested, not a premise.

## What counts as shelved

A compound is shelved if it was published with evidence of antibacterial
activity and development then stopped before sustained clinical use. The
development status is recorded in its own field and takes one of:

- `never_exploited` — published, showed activity, no development programme on
  record according to explicit historical evidence. No pilot case qualifies.
- `stopped_before_sustained_use` — development is documented as having begun and
  stopped.
- `withdrawn_after_clinical_use` — reached the clinic and was pulled. In scope,
  but flagged, because the evidence base is different.
- `revived_after_discontinuation` — discontinued and later returned. Retained as
  a proof case, never a candidate.
- `region_specific_use` — in use in some jurisdictions and not others.
- `sustained_current_use` — excluded from the review population.
- `undetermined` — the default, and the honest state for most rows.

**`undetermined` is not a weaker version of `never_exploited`.** The first says
we do not know what happened; the second asserts that nothing happened. Moving
between them requires evidence, and the previous vocabulary could not express
the difference.

## Evidence states

This is the part the review got most wrong, so it is specified in full. Six
situations were previously collapsed into `NONE`, `NEVER`, a blank field, or
"needs full text":

| Situation | How it is now recorded |
| --- | --- |
| A documented decision to stop, for a stated reason | `reason_codes` set, `reason_evidence_tier = primary_documented` |
| Documented cessation, no stated reason | `development_status = stopped_before_sustained_use`, tier `not_established`, leave codes blank |
| No continuation found in the searches we ran | `evidence_availability = not_located` — a fact about our search, not about the world |
| Primary material inaccessible or unread | `primary_identified_not_examined` or `inaccessible` |
| Conflicting historical accounts | `evidence_availability = conflicting`, both accounts in `notes` |
| Not enough evidence that cessation happened at all | `development_status = undetermined` |

Four fields carry this, and they are independent:

1. **`extraction_status`** — how far *we* have got. A workflow state.
2. **`development_status`** — what happened to the *compound*. A claim about history.
3. **`evidence_availability`** — what *evidence* we have in hand.
4. **`reason_evidence_tier`** — what the evidence we have can *support*.

Plus `reason_confidence`, which records how firm the classification is even when
the tier is met.

Selected structural implications are checked by `scripts/validate.py`:

- **An unsuccessful search never becomes affirmative evidence.**
  `not_located` cannot be reported as `never_exploited`.
- **A reason is verified only at `primary_documented`**, which requires a primary
  source that someone has actually read. The validator rejects the tier if
  `evidence_availability` is anything but `primary_examined`.
- **An inferred reason is never coded.** Tier `inferred` may carry no code at
  all; the inference goes in `notes`, named as an inference.
- **Unresolved rows never enter the verified count.** They are reported as
  unresolved, which is a finding.

### Secondary evidence

A reason stated only in a review or other secondary source is recorded at
`secondary_reported`. It is kept — discarding it would throw away the best
pointer to the primary record — but it is counted separately and never added to
the verified total.

Where sources disagree, record the earliest primary source's reason, set
`evidence_availability = conflicting`, and note the disagreement.

### Contributing reasons

Separate contributing codes with a pipe. Order alone does not identify a
principal reason. Count each mention once per eligible unit. Do not assign
a principal reason without explicit prioritization by the source. NONE and
NEVER are legacy status labels, never verified reasons. Leave reason codes
blank for undocumented cessation and record the development state separately.
The pilot colistin comparator refers to a class-level account only.

## Inclusion

- A natural-product, semi-synthetic, or wholly synthetic antibacterial compound
- With at least one published report of antibacterial activity
- First reported between 1909 and 1980
- That did not reach sustained clinical use, or reached it and was withdrawn for
  a reason other than lack of efficacy

## Exclusion

- Compounds in sustained current clinical use, as defined above
- Antifungals, antivirals, antiparasitics
- Compounds whose only report is a structure with no activity data
- Review mentions with no traceable primary source

Revived compounds are retained as `revived_comparator`, not excluded.

## Extraction

One row per compound in `data/candidates.csv`. `reason_codes` takes codes from
`data/reason_codes.csv` and nothing else; the state fields take values from
`data/evidence_states.csv` and nothing else.

`evidence_quote` holds a short verbatim line, 15 words at most, from the source
named in `quote_source`. `quote_supports` states what that quotation does and
does not establish — added because three of the four quotations in the pilot were
genuine and verbatim but did not fully support the claim beside them, which a
fabrication check does not catch.

Where a relevant passage runs past 15 words, paraphrase it in `notes` and cite
the location. Never trim a quotation if trimming changes its meaning.

## The three gates

| Gate | Test | Fails if |
| --- | --- | --- |
| 1. Blocker gone | Does the stated reason still apply in 2026? | Toxicity confirmed in modern terms; cost still prohibitive |
| 2. Nobody on it | Citations since 2015, trial registries, patent filings | An active program exists |
| 3. Evidence holds | Was the original work controlled, replicated, or single-shot? | Single small uncontrolled report only |

A row may be screened `in` only if its reason is at `primary_documented`. A
compound cannot clear gates built on a reason we have not established, and the
validator enforces this.

Gate 3 is the one most likely to be skipped, and the one that most protects the
review from enthusiasm. A compound did not necessarily lose the race fairly; it
may also never have been as good as it looked.

Gate 1 is a judgment about present-day pharmacology and is **outside this
project's competence to make alone**. See decision memo Q8.

## Limits to state in the paper

- Publication bias runs the wrong way: compounds dropped quietly leave no record
  at all, so the dataset undercounts the shelf.
- "Reason not stated" will likely be the largest category, and that is a
  finding, not a gap. It must be reported separately from "we did not find one",
  which is a different statement.
- No activity is re-tested here. Everything downstream of the screen needs a lab.
- The pilot is a purposive sample. Nothing about its composition — including its
  language distribution — estimates anything about the wider literature.

## On toxicity

"Too toxic" is a comparison, not a property of a molecule. It means too toxic
beside whatever else was on the shelf at the time, and the shelf has changed.
Colistin was dropped for nephrotoxicity and is now given deliberately because
the alternative became worse; the toxicity never improved, the comparator did.
Toxicity is also often routed around rather than removed — amphotericin B is the
same molecule, far better tolerated once it was delivered in a lipid.

So safety-shelved compounds are in scope on the same footing as the rest, and
carry two extra fields:

- `harm_type` — what the harm was, and to which organ system
- `route_around` — whether dose, delivery, or chemistry offers a way past it

A row coded `TOX` with no `harm_type` is incomplete, and the validator says so.
Gate 1 for a safety row is stricter than elsewhere: the question is not whether
the harm was real, but whether it is still disqualifying given the alternatives
and the delivery options available now.

## The language question

Roughly half the pilot's eighteen candidates have their primary literature in
Russian, Japanese, or French. **This is a hypothesis, and the pilot cannot test
it.** The eighteen were chosen purposively, partly *because* they looked like
language cases, so their language distribution says nothing about prevalence in
the wider literature. Any prevalence claim waits on the screened corpus.

Publication in a non-English language is **not** evidence that language caused
abandonment. These are different things and are now recorded separately:

| Field | What it records |
| --- | --- |
| `language_primary_publication` | Language of the compound's primary literature |
| `language_decision_evidence` | Language of the source that states the reason |
| `language_source_consulted` | Language of what we actually read |
| `full_text_access` | Whether the full text was obtainable |
| `translation_method` | How it was translated, and whether that was verified |
| `language_barrier_documented` | Whether a source *states* language was a barrier |

Only the last licenses the `LANG` code, and the validator refuses `LANG` without
it. Counting the first column is a descriptive result about the literature;
counting the last would be a finding about causation, and currently no row
supports it.

Albomycin remains the clearest instance of the pattern. Discovered by Gause's
group in Moscow in 1947, used clinically in the USSR, then dropped — and a 2007
mouse study found a single 1 mg/kg dose cleared *Streptococcus pneumoniae*. No
English-language source located so far states why it stopped. That is recorded
as `evidence_availability = not_located`: a statement about our search. It is in
the Russian literature, or it is nowhere, and we do not yet know which.

Reviews written from inside those literatures are the way in: the heliomycin
review comes from the Gause Institute itself, so its reference list is a reading
list for the Russian-language record.

Two practical rules follow:

1. Record each language field separately for every row. Counting
   `language_primary_publication` is a result in itself.
2. Where only a review states the reason, record `secondary_reported` rather
   than coding it as verified. Several of these reviews imply a reason — through
   what their derivative programmes are trying to fix — without ever stating one.
   Inferring from that is how a scoping review turns into a story.

### Translation

Any translated passage records the method in `translation_method` and is
verified by a second route before it supports a coded reason — a second
translation tool, a bilingual reader, or a published English abstract of the
same paper. A machine-translated passage that has not been verified may support
`secondary_reported` at most. Where a translation is uncertain, the uncertainty
is recorded in `notes` and reported.

## Screening

Three passes, each narrower, each recording what it cut.

**Pass 1 — structural.** A rules file applied mechanically: no model, no
reading, no judgment. Deterministic, so anyone rerunning it with the same rules
version lands on the same set. Recall-first: a record is excluded only on an
explicit signal, and a record matching nothing is kept. The ordering is tested:

- A record matching a listed alias is kept, whatever else it
  says **including its year**. Protection is evaluated before the window.
  The 1958 Soviet paper *Clinical study of albomycin, colimycin and terramycin*
  reads as a clinical report and would otherwise be cut.
- An out-of-window protected record is kept and marked `control_out_of_window`.
  Kept and counted are different decisions.
- A discovery signal outranks the in-use-compound exclusion, so a paper on
  isolating a new compound survives even when it names streptomycin as a
  comparator.

Six inherited watchlist terms also force retention. They are provisional,
require sourcing before formal screening and must be excluded from challenge
set construction. Route any protected match for review, never automatic inclusion.

Every run writes its own directory under `data/screen_runs/` with a manifest
recording the input and its checksum, the rules version and its checksum, the
code revision, the date, the counts, the exclusion reasons, whether it was a
sample or a complete run, and the run it follows. Nothing is overwritten.

**Pass 2 — reading.** Does the record name a specific compound, and is there any
sign of development stopping or never starting.

The mode is chosen by **whether the record actually carries an abstract**, read
from its metadata, not by its publication year. Pre-1966 PubMed records derive
from OLDMEDLINE and generally carry no abstract — every one of the thirty
Russian-language albomycin records returns "abstract not available" — but
"generally" is not "always", and a categorical date rule would mishandle both a
pre-1966 record that does have an abstract and a later one that does not.
Publication year stays as a historical variable, reported by decade. The
processing decision uses `has_abstract`.

Where there is no abstract, the whole machine-readable record is the title, the
journal and the MeSH terms, so the only possible output is *plausible* or *not*,
flagged for a person — never a coded reason.

**Pass 3 — full text.** A few hundred papers, read properly, coded against the
vocabulary. Inaccessible full texts are recorded as `inaccessible` with the
obstacle noted, and counted in the reporting; they are not silently dropped.

Every pass writes its decisions to the repository as it goes. That record is the
paper's flow diagram, and it is what makes the method rerunnable rather than a
set of conclusions to take on trust.

### Changing the rules

The previous protocol said that if too many records survive pass 1, the rules
would be tightened and the process rerun. That invites choosing a method to hit
a workload. `docs/screening-validation.md` specifies what evidence permits a
rule revision, how performance is measured, and how both sets of counts are
reported. The estimate that pass 1 cuts 187,815 to roughly 20,000–40,000 **has
not been run and is not a measurement.** It is labelled as an estimate wherever
it appears and stays labelled until the screen has been run.
