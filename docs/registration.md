# OSF registration draft

Pre-registration summary draft (updated 2026-12-30). **The complete 61-block copy-paste submission for OSF Generalized Systematic Review Registration (v6) is in [docs/osf-v6-submission.md](osf-v6-submission.md).** No OSF registration or DOI has been minted yet. The active [OSF schema](https://api.osf.io/v2/schemas/registrations/69cbc587cd7e8b69fa11ab52/) lists **Generalized Systematic Review Registration** (v6), with 61 required long-text answers and two optional uploads. [Public registrations receive a DOI](https://help.osf.io/article/330-registrations). PROSPERO currently excludes scoping reviews. See the dated checks and settled decisions in [registration readiness](registration-readiness.md) and [decision memo](decision-memo.md).

## Title

Shelved antibacterial compounds, 1909–1980: a scoping review and historical
evidence map of why development stopped

## Review type

Scoping review, reported against PRISMA-ScR.

A scoping review rather than a systematic review because the question is one of
breadth and mapping — what is in the shelved literature and why it was shelved —
not the effect of an intervention. No meta-analysis is planned and none would be
meaningful.

Use PRISMA-ScR for the completed review. The protocol-stage assessment is in the readiness checklist. Results and discussion await the review.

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

**Prior reviews.** On 2026-12-22 a targeted metadata screen of 376 PubMed records, 304 OSF registrations and one PROSPERO record identified no clear equivalent. Two OSF records remain unresolved. We make no priority claim. See [queries and limitations](prior-review-search.md).

## Objectives and review questions

Primary (Paper 1 — Historical Evidence Map, per Q10 decision 2026-12-30): for
antibacterial compounds first reported between 1909 and 1980 that did not reach
sustained clinical use (globally, or in a specified region), what reason is
documented in primary historical sources for development stopping or never
beginning, and what is the state of the documentary evidence underlying each
account?

Staged future objective (separate from Paper 1): whether a documented historical
blocker still holds under present-day conditions. This requires named
subject-matter expertise in antimicrobial pharmacology/clinical medicine and is
deferred to a subsequent study so that Paper 1 stands on its own.

Secondary:
1. How often is no reason recorded at all, and how often did we simply fail to
   locate one? These are reported as separate counts.
2. What proportion of the relevant primary literature is not in English?
3. How often do sources explicitly identify a language barrier? Report
   missing decision evidence separately. An abandoned-only sample cannot
   estimate whether language predicts abandonment.
4. Pending Q1 and Q8, should an expert-led review later reassess these accounts?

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

**Global vs. regional scope (Q2 decision 2026-12-30):** Both global and regional
discontinuation are included, with region recorded as a structured field rather
than a filter. **Global non-development** is the primary analytic denominator;
region-specific non-development is reported in a separate secondary stratum.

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

[PubMed ESearch](https://ncbiinsights.ncbi.nlm.nih.gov/2022/09/13/updated-pubmed-eutilities/) limits retrieval to the first 10,000 IDs per query. We will split large searches by publication year, reconcile the distinct union to the parent count and stop if a single year exceeds that cap. [EFetch](https://www.nlm.nih.gov/dataguide/eutilities/utilities.html) permits up to 10,000 records per request. We request 200. We will archive the frozen identifiers and query bounds. Coverage remains untested at full scale. Identical counts do not guarantee identical membership.

**Last search update policy:** the search will be rerun immediately before
submission of the final review. Both counts will be reported, with their dates,
and any records added since the frozen harvest will be screened and reported as
a separate increment rather than merged silently.

### Deduplication and record linkage

Within PubMed, deduplication is by PMID at harvest; the harvester collapses a
PMID returned more than once and reports the count. Across sources, records are
linked by DOI where present and otherwise by title, first author and year, and
every merge is logged. Where a historical event is reported by several sources,
the pilot row records the earliest primary account provisionally, lists the others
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

See [validation plan](screening-validation.md) for an exclusion audit of up to 300 main records plus exceptions, a 30-pair challenge sample, uncertainty intervals and discrepancy handling. Protection probes test software only. Report all rule versions and counts. Workload alone cannot justify tightening.

## Data extraction / charting

A single extraction table, one row per compound, charted into a fixed field set
covering: compound; record class; extraction status; historical development
status; evidence availability; reason shelved as a closed vocabulary of **twelve
codes**; the evidence tier supporting that reason and the confidence in it;
whether the blocker still holds; harm type and route around it for
safety-shelved compounds; year first reported and how that year is known;
chemical class and producing organism; a verbatim supporting quotation, its
source, and what it does and does not establish; primary and secondary sources;
six language, access and translation fields; citations since 2015; current revival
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

Confirmed 2026-12-30 (see `docs/decision-memo.md` Q6 and Q9):

| Role | Who | Responsibility |
| --- | --- | --- |
| Principal researcher | `[Author Full Name]` (Independent Researcher; full legal name entered on OSF) | Protocol, eligibility decisions, screening, primary-source extraction, guarantor |
| Second reviewer | **None currently staffed** (solo-screener design registered openly) | If recruited later: independent audit/verification of primary quotations and codes |
| Subject-matter adviser | **Deferred to staged future objective** (not required for Paper 1 historical map) | Gate 1 present-day judgments only (see Q8, Q10) |

**Solo-screener design (explicit departure from JBI dual screening).** One human reviewer is currently available. No independent inter-rater agreement statistic is claimed. Auditability relies on: (1) deterministic Pass-1 rules (`scripts/screen1.py`), (2) a stratified Pass-1 exclusion audit (`docs/screening-validation.md`), (3) a delayed blinded solo repeat screen at Pass 2 (10% or up to 200 records after a 14-day washout, reported strictly as within-reader consistency), (4) full public exclusion logs, and (5) a strict verification cap keeping primary-source claims marked *single-reader extracted, pending independent verification* until a second human checks the quoted passage.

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

Planned outputs: counts by explicitly ranked principal reason (otherwise unranked) and by any-mention
reason, by decade, and by language of primary source; cross-tabulation of reason
against whether the blocker still holds; counts of each evidence state,
including unresolved ones; and a narrative account of compounds clearing all
three gates.

Proposed subsequent assessment, pending Q1 and Q8. The three gates: (1) the stated blocker no longer applies; (2) no current
clinical or preclinical programme exists; (3) the original evidence withstands
scrutiny. A compound may clear gate 1 only on a reason at `primary_documented`.

## Current status and timeline

Classes below are provisional workbook labels. No pilot row enters a formal denominator without rescreening.

**Piloting has already taken place and is declared here.** Eighteen compounds
have been seeded into the extraction table. Of those: 14 are in the review
population, 2 are revived comparators, 1 is an out-of-window control and 1 is
held pending an eligibility decision. Eleven are awaiting full text and seven
have not been started.

Pilot totals — 18 rows, 0 verified, 4 secondary.

**Reasons verified against a primary source: zero.** Four rows carry a reason
reported by a secondary source only. The previous draft stated that three
reasons had been verified; that was wrong, and `docs/citation-audit.md` shows
why. The screening rules were piloted against real records from the Soviet
albomycin literature, and three codes arose during piloting. LANG followed independent review.

No systematic screening of the harvested corpus has begun. The corpus has not
been harvested.

Planned sequence: resolve the open decisions in `docs/decision-memo.md`; follow up
the unresolved OSF records; assemble the validation set; harvest and deposit the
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

Confirmed 2026-12-30 (see `docs/decision-memo.md` Q9):
- **Funding:** Unfunded independent personal project (begun during winter break, December 2026). If institutional library subscriptions or interlibrary loan are later used to retrieve paywalled historical full texts, that access will be acknowledged under resources without implying institutional endorsement.
- **Competing interests:** None (no financial or non-financial competing interests).
- **Affiliation:** Independent Researcher (no university affiliation or unrelated business entity claimed).
- **AI disclosure:** AI assistance (Anthropic Claude and other LLMs, logged with model and date) is disclosed transparently in Methods and never credited as an author.
