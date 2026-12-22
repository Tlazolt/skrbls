# OSF registration draft

Paste-ready answers for OSF Registries. One heading per form item. Edit freely —
this is a draft, not a submission.

**NOT YET SUBMITTED. No registration exists and no DOI has been assigned.**
Everything planned below is written in the future tense, because none of it has
happened. See `docs/registration-readiness.md` for what must be settled first.

**Where this goes.** The **Generalized Systematic Review Registration Form** is
a real OSF template and is described there as a general-purpose registration
form covering systematic reviews, scoping reviews and meta-analyses (confirmed
on OSF, 2026-12-22). Confirm the exact template name in the OSF interface before
starting; it has changed before.

**Two claims from the previous draft that we could not verify, and so no longer
assert:**

1. *That PROSPERO does not accept scoping reviews and points authors to OSF.*
   PROSPERO describes itself as a registry of systematic reviews with
   health-related outcomes. We could not read its current inclusion criteria
   programmatically on 2026-12-22, so whether it would accept this review is
   **unconfirmed** and must be checked at `crd.york.ac.uk/prospero` before
   choosing the venue.
2. *That every item on the OSF form is mandatory.* **Unverified.** Check it in
   the form itself. The practice of answering every item, and writing "not
   applicable, because…" rather than leaving a blank, is good regardless.

A public OSF registration is expected to receive a DOI, which becomes the
registration number cited in the paper — confirm in the interface. Once
registered the record is frozen; changes go in as an update with a written
justification, which is normal and expected for a scoping review, since these
are iterative by design.

---

## Title

Shelved antibacterial compounds, 1909–1980: a scoping review of why development
stopped and whether those reasons still hold

## Review type

Scoping review, reported against PRISMA-ScR.

A scoping review rather than a systematic review because the question is one of
breadth and mapping — what is in the shelved literature and why it was shelved —
not the effect of an intervention. No meta-analysis is planned and none would be
meaningful.

**On PRISMA-ScR compliance:** naming the guideline is not compliance. Before
submission the draft will be checked item by item against the PRISMA-ScR
checklist and the completed checklist deposited with the registration, with any
item marked not applicable carrying a stated reason. That check has not yet been
done.

## Background and rationale

Screening programmes between roughly 1909 and 1980 reported far more
antibacterial compounds than were ever developed. Many were set aside for
reasons unconnected to whether they worked: an adequate drug already existed,
the chemistry was awkward, the market was absent, or the work was published in a
language the field stopped reading. Antimicrobial resistance has changed the
comparison those decisions were made against. Colistin, shelved for
nephrotoxicity, is now a last-resort therapy — its toxicity never improved, the
alternatives got worse.

Individual compounds have been revisited, and one paper has argued the general
case on a single compound (γ-actinorhodin, Nass et al. 2017,
doi:10.1038/s41598-017-17232-1).

**On novelty.** A targeted PubMed search on 2026-12-22 returned 376 records
matching a broad query for reviews of abandoned, discontinued or unexploited
antibiotics. **These have not been screened.** We therefore make no claim about
whether a comparable review exists. PROSPERO and OSF Registries have not yet
been searched. The search, its queries and its date are recorded in
`docs/prior-review-search.md`, and this paragraph will be replaced by whatever
the screened search supports. The previous draft's statement that searches
"found none" described a search with no recorded date, database list or query
string, and has been withdrawn.

## Objectives and review questions

Primary: for antibacterial compounds first reported between 1909 and 1980 that
did not reach sustained clinical use, what reason is recorded for development
stopping, and does that reason still hold under present-day conditions?

These are **two questions with different evidence standards**. The historical
mapping is answerable from the literature by this team. The present-day
assessment requires subject-matter expertise in antimicrobial pharmacology that
this team does not currently have. Whether they remain one review or become two
is an open decision (`docs/decision-memo.md` Q1, Q10); the registration will
state the answer before submission.

Secondary:
1. How often is no reason recorded at all, and how often did we simply fail to
   locate one? These are reported as separate counts.
2. What proportion of the relevant primary literature is not in English?
3. **Hypothesis, not objective:** whether a documented language barrier is
   associated with abandonment. Tested only on the screened corpus and only on
   rows where a source *states* that language was a barrier. Publication in a
   non-English language is not itself evidence of this.
4. Which compounds clear all three screening gates and therefore merit
   laboratory re-evaluation.

### PCC

- **Population** — the development programme for an antibacterial compound, in a
  region and for an indication. Not the compound alone: the same compound can
  have different histories in different jurisdictions, and the previous draft's
  "bacterial pathogens" described neither what is sampled nor what is counted.
- **Concept** — the recorded reason that development stopped, and whether it
  still holds.
- **Context** — published research literature, 1909–1980, any language. The
  window applies to the first published report of antibacterial activity; source
  documents may be of any date.

Whether the review concerns global discontinuation, regional discontinuation or
both is unresolved and is the most consequential open decision. Rows whose
eligibility turns on it are held out of every denominator until it is answered.

## Eligibility criteria

Include: natural-product, semi-synthetic or synthetic antibacterial compounds;
with at least one published report of antibacterial activity; first reported
between 1909 and 1980; that did not reach sustained clinical use, or reached it
and were withdrawn for a reason other than lack of efficacy.

Exclude: compounds in sustained current clinical use; antifungals, antivirals
and antiparasitics; compounds with a structure reported but no activity data;
review mentions with no traceable primary source.

**Sustained clinical use** means currently used in routine clinical practice for
a bacterial infection in at least one jurisdiction with a functioning regulator,
continuously rather than as a recovered last resort. A compound shelved and
later revived is retained as a proof case, not excluded.

**Shelved** means published with evidence of antibacterial activity, with
development then stopping before sustained clinical use. Seven development
states are coded separately — see `data/evidence_states.csv`.

No language restriction. This is a deliberate design choice: non-English
literature is a target of the review, because language is one of the
*hypothesised* contributors to abandonment.

## Information sources

PubMed/MEDLINE including pre-1966 OLDMEDLINE records; *The Journal of
Antibiotics* archive; Soviet-era journals (*Antibiotiki*, *Antibiotiki i
Khimioterapiya*, *Biokhimiia*, *Izvestiia Akademii nauk SSSR*); Berdy's
antibiotic compendia as an index into the primary literature; patent records for
compounds claimed and never filed on again; reference lists of reviews written
from inside the non-English literatures.

## Search strategy

The primary search is a MeSH-based PubMed query,
`"anti-bacterial agents"[Pharmacological Action]`, limited to publication dates
up to 1980. Run on 21 December 2026 this returned 187,815 records, of which
13,118 were Russian-language and 4,448 Japanese-language.

The full search **will be** executed by a published, resumable script
(`scripts/harvest.py`) against the NCBI E-utilities API. The script resolves the
query to a frozen list of PMIDs, records it with the query and retrieval date,
and fetches those records by identifier, so the harvested set is reproducible
and any later drift against the live count is reported rather than absorbed.

Retrieval limits were confirmed against the NLM *Insider's Guide to Accessing
NLM Data* on 2026-12-22: ESearch returns at most 100,000 UIDs per request and
EFetch at most 10,000 records per request, both paged with `retstart`. The
planned corpus is therefore retrievable in full by the documented route. Nothing
in the documentation guarantees stable result ordering between sessions, which
is why the harvest is keyed to identifiers rather than offsets.

**Last search update policy:** the search will be rerun immediately before
submission of the final review. Both counts will be reported, with their dates,
and any records added since the frozen harvest will be screened and reported as
a separate increment rather than merged silently.

### Deduplication and record linkage

Within PubMed, deduplication is by PMID at harvest; the harvester collapses a
PMID returned more than once and reports the count. Across sources, records are
linked by DOI where present and otherwise by title, first author and year, and
every merge is logged. Where a historical event is reported by several sources,
the compound row records the earliest primary source's account, lists the others
in `notes`, and sets `evidence_availability = conflicting` where they disagree —
so one event reported five times is one row, not five.

## Study records: selection process

Three passes, each narrower, each recording what it excluded and why.

**Pass 1 — structural.** A versioned rules file applied mechanically, with no
model and no human judgment. Deterministic and reproducible; every decision is
written out with the rules version and code revision that produced it.
Deliberately recall-first — a record is excluded only on an explicit signal.
A compound in the extraction table is never excluded, whatever the record says
and whatever its year.

**Pass 2 — title and abstract.** Whether the record names a specific compound
and shows any sign of development stopping or never beginning.

A constraint specific to this corpus governs pass 2: PubMed records published
before 1966 derive from OLDMEDLINE, which indexed titles only, and generally
carry **no abstract**. Every one of the thirty Russian-language albomycin
records returns "abstract not available". The processing decision is made on the
record's actual metadata rather than on its year, because a categorical date
rule would mishandle both a pre-1966 record that does carry an abstract and a
later one that does not; publication year is retained as a historical variable.
Where no abstract exists, records can only be sorted as plausible or not,
flagged for human review, never assigned a coded reason.

**Pass 3 — full text.** Expected to be a few hundred records. Full texts that
cannot be obtained are recorded as inaccessible, with the obstacle stated, and
are counted in the reporting rather than dropped.

Screening decisions, including every exclusion and its reason, will be published
in the project repository as they are made.

### Screening validation

Specified in advance in `docs/screening-validation.md`: a stratified hand-audit
of 300 excluded records for the false exclusion rate, a held-out validation set
of 30 compounds that are deliberately **not** protected by name, pre-specified
triggers for revising a rule, and a requirement that both sets of counts be
reported whenever a rule changes. Workload is explicitly not a permitted reason
to tighten the rules.

Recall against the eighteen already-known compounds is 100% by construction,
since they are protected by name, and will never be reported as a recall figure.

## Data extraction / charting

A single extraction table, one row per compound, charted into a fixed field set
covering: compound; record class; extraction status; historical development
status; evidence availability; reason shelved as a closed vocabulary of **twelve
codes**; the evidence tier supporting that reason and the confidence in it;
whether the blocker still holds; harm type and route around it for
safety-shelved compounds; year first reported and how that year is known;
chemical class and producing organism; a verbatim supporting quotation, its
source, and what it does and does not establish; primary and secondary sources;
five separate language and access fields; citations since 2015; current revival
activity; screen status; and notes.

The closed vocabulary for "reason shelved" is the central design decision: it is
what makes the result countable rather than a collection of anecdotes. Codes are
versioned. Three were added during piloting when the first rows did not fit the
original eight — `EFF`, `REG` and `NEVER` — and a twelfth, `LANG`, was added
before registration and requires documented evidence that language was a
historical barrier. `data/reason_codes.csv` is the authority for the count.

**Charting procedure.** One extractor charts a row from the source; a second
reader verifies the quotation against the source and the code against the
quotation before the row may reach `primary_documented`. The charting form will
be piloted on ten further records before formal extraction and revised if the
two readers disagree on more than two of them; the revision will be recorded in
`docs/amendments.md`.

A reason stated only in a secondary source is recorded at `secondary_reported`
and **never counted as verified**. A reason suggested by what a later derivative
programme is trying to fix is recorded as an inference in notes and is never
coded. Several modern reviews imply a historical reason this way without ever
stating one.

**Missing data and unresolved classifications** are reported as their own
categories, never imputed and never collapsed into a nearby one. "We searched
and found no stated reason" and "the record states the work stopped and gives no
reason" are different findings and are counted separately.

## Reviewer roles and responsibilities

**To be completed before submission — see decision memo Q6 and Q9.** The form
requires real names and real roles, and this project currently has one named
researcher.

| Role | Who | Responsibility |
| --- | --- | --- |
| Principal researcher | Duncan (confirm full name and affiliation) | Protocol, eligibility decisions, final gate judgments, guarantor |
| Second reviewer | **not yet identified** | Independent screening of the validation sample; adjudication |
| Third reviewer / adjudicator | **not yet identified** | Resolves disagreement between the first two |
| Subject-matter adviser | **not yet identified** | Gate 1 present-day judgments (see Q8) |

**Number of independent human reviewers: currently one.** If a second cannot be
secured, the fallback design in `docs/screening-validation.md` applies — dual
screening of a 10% sample with kappa reported, plus publication of the complete
decision log — and the registration will say so plainly rather than implying a
dual-reviewer process that does not exist.

**Conflict resolution:** disagreements go to a third reading, and the
disagreement and its resolution are logged. With a single reviewer, unresolved
judgment calls are recorded as unresolved in the row's notes and reported.

## Role and limits of AI assistance

Declared, because it is substantial and because the form asks.

AI assistance (Anthropic Claude, Opus 5 family; the model and version are
recorded for each assisted step, with the date) has been used for: drafting the
protocol and this registration; writing the harvesting, screening and validation
code; the pilot literature search; drafting candidate rows; and the citation
audit in `docs/citation-audit.md`.

Limits, enforced in `docs/screening-validation.md`:

- Pass 1 uses **no model at all** — a deterministic rules file only.
- A model may not exclude a record unilaterally at pass 2; exclusions are
  human-checked in the audit sample.
- Assigning `primary_documented` — the judgment that a reason is verified — is
  **human-only**.
- Gate 1 present-day judgments are **human-only** and need subject-matter
  expertise.
- Translations are verified by a second route before supporting a coded reason.

**Human verification requirement.** No AI-drafted row enters the verified count
until a human has read the primary source, checked the quotation against it, and
confirmed the code. As of 2026-12-22 that has happened for **zero rows**, which
is why the verified count is zero.

The pilot demonstrates why this matters: every identifier in the pilot table
resolves and every quotation is verbatim, yet no reason was verified, three
quotations did not fully support the claims beside them, and one note asserted
the opposite of what its source says. Fabrication checks do not catch any of
those.

## Appraisal of individual sources

Not applicable in the conventional sense, as this is a scoping review and no
effect estimate is pooled. In its place, gate 3 asks whether the original
evidence was controlled, replicated, or a single small uncontrolled report, and
that judgment is recorded per compound.

## Synthesis plan

Primarily descriptive and tabular. Every count states its denominator
(`docs/protocol.md`, "Denominators"); nothing is reported over "all rows".

Planned descriptive denominators: the review population; verified reasons;
secondary-reported reasons; revived comparators; out-of-window controls; and
rows pending an eligibility decision. The last four are reported separately and
never folded into a prevalence figure.

Planned outputs: counts of compounds by principal reason and by any-mention
reason, by decade, and by language of primary source; cross-tabulation of reason
against whether the blocker still holds; counts of each evidence state,
including unresolved ones; and a narrative account of compounds clearing all
three gates.

The three gates: (1) the stated blocker no longer applies; (2) no current
clinical or preclinical programme exists; (3) the original evidence withstands
scrutiny. A compound may clear gate 1 only on a reason at `primary_documented`.

## Current status and timeline

**Piloting has already taken place and is declared here.** Eighteen compounds
have been seeded into the extraction table. Of those: 14 are in the review
population, 2 are revived comparators, 1 is an out-of-window control and 1 is
held pending an eligibility decision. Eleven are awaiting full text and seven
have not been started.

**Reasons verified against a primary source: zero.** Five rows carry a reason
reported by a secondary source only. The previous draft stated that three
reasons had been verified; that was wrong, and `docs/citation-audit.md` shows
why. The screening rules were piloted against real records from the Soviet
albomycin literature, and the vocabulary was revised three times as a result.

No systematic screening of the harvested corpus has begun. The corpus has not
been harvested.

Planned sequence: resolve the open decisions in `docs/decision-memo.md`; screen
the prior-review search; assemble the validation set; harvest and deposit the
index; run pass 1 and report the counts, with before-and-after counts if the
rules are revised; pass 2; pass 3; write-up.

## Known limitations, stated in advance

- PubMed is not the whole literature. Pre-1966 indexing is uneven and some
  Soviet and Japanese journals were never indexed, so the index undercounts by
  an unknown amount.
- The 187,815 figure depends on one MeSH-based definition of "antibacterial". A
  different definition moves it substantially.
- The estimate that pass 1 reduces 187,815 to 20,000–40,000 is **an unvalidated
  estimate and has never been run.** It is a workload expectation, not a result.
- Screening accuracy on title-only records is unmeasured and will be estimated
  from a hand-checked sample before any count resting on it is reported.
- Publication bias runs against the review: compounds abandoned quietly leave no
  record at all.
- "Reason not stated" is expected to be the largest category. That is a finding,
  not a gap — and it is reported separately from "we did not locate one".
- The eighteen pilot compounds are a purposive sample and estimate nothing about
  the wider literature, including its language distribution.
- The present-day relevance question needs expertise the team does not yet have.

## Deviations from protocol

Tracked and dated in `docs/amendments.md`, which separates pre-registration
revisions from post-registration deviations. Material changes after registration
will be submitted to OSF as a registration update with a written justification.

## Data, code and materials availability

All of it public: protocol, screening rules, extraction table, scripts, the
citation audit and the decision logs, in the project repository.

The harvested index **will be** deposited as a citable dataset with its own DOI,
so that anyone can rerun the screen or start from the index without repeating
the harvest. **This has not happened. No index has been harvested, deposited or
assigned a DOI.** The previous draft's wording implied otherwise.

**Redistribution permissions.** The index will carry PubMed/MEDLINE bibliographic
metadata. NLM's terms for E-utilities output will be checked before deposit and
the deposit restricted to the fields those terms permit; abstracts will be
excluded from the public deposit unless that check confirms they may be
redistributed, with the record pointer retained so anyone can fetch them
themselves. Full texts are never redistributed. Screening-run record payloads
are kept out of the public repository for the same reason.

## Funding and competing interests

**To be confirmed before submission — see decision memo Q9.** The previous draft
stated "No funding. No conflicts of interest to declare." as settled fact. The
principal researcher must confirm, in their own words, that this is accurate,
along with authorship and institutional affiliation. These statements are
personal declarations and cannot be drafted on someone's behalf.
