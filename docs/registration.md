# OSF registration draft

Paste-ready answers for OSF Registries. One heading per form item, in the order
the form asks. Edit freely — this is a draft, not a submission.

**Where this goes.** PROSPERO does not accept scoping reviews and points authors
to OSF instead, so OSF Registries is the right venue. Use the **Generalized
Systematic Review** template, which covers systematic reviews, scoping reviews
and meta-analyses. Confirm the template name in the OSF interface before you
start — it has changed before.

**Three things to know before registering.** Every item on the form is
mandatory; if one does not apply, write that it does not and say why rather
than leaving it blank. A public registration receives a DOI, which becomes the
registration number you cite in the paper. And once registered the record is
frozen — changes go in as an update with a written justification, which is
normal and expected for a scoping review, since these are iterative by design.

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
doi:10.1038/s41598-017-17232-1). No systematic screen of the shelved literature
appears to have been registered or published, and searches of OSF, PROSPERO and
the literature found none — though absence of evidence is weak here, since a
registry search only finds what someone registered.

## Objectives and review questions

Primary: for antibacterial compounds reported between 1909 and 1980 that did not
reach sustained clinical use, what reason is recorded for development stopping,
and does that reason still hold under present-day conditions?

Secondary:
1. How often is no reason recorded at all?
2. What proportion of the relevant primary literature is not in English, and
   does the recorded reason differ by language of publication?
3. Which compounds clear all three screening gates and therefore merit
   laboratory re-evaluation?

Framed as PCC — Population: bacterial pathogens. Concept: antibacterial
compounds whose development stopped, and the recorded reason. Context:
published research literature, 1909–1980, any language.

## Eligibility criteria

Include: natural-product, semi-synthetic or synthetic antibacterial compounds;
with at least one published report of antibacterial activity; reported between
1909 and 1980; that did not reach sustained clinical use, or reached it and were
withdrawn for a reason other than lack of efficacy.

Exclude: compounds in sustained current clinical use; antifungals, antivirals
and antiparasitics; compounds with a structure reported but no activity data;
review mentions with no traceable primary source.

A compound that was shelved and later revived is retained in the dataset and
recorded as failing gate 2. Those are the proof cases, not the candidates.

Shelved is defined as: published with evidence of antibacterial activity, and
development then stopped before sustained clinical use. Three sub-cases are
coded separately — stopped for a stated reason, never exploited with no decision
on record, and withdrawn after clinical use.

No language restriction. This is a deliberate design choice, not an aspiration:
non-English literature is a target of the review, because the language barrier
is itself one of the hypothesised reasons compounds were abandoned.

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

The full search is executed by a published, resumable script
(`scripts/harvest.py`) against the NCBI E-utilities API, and the harvested index
is deposited as a citable dataset. The exact query, the date it was run and the
record count are recorded with it.

## Study records: selection process

Three passes, each narrower, each recording what it excluded and why.

**Pass 1 — structural.** A versioned rules file applied mechanically, with no
model and no human judgment: publication window, discovery signals, and
exclusions for clinical-only reports, pure methodology, and compounds in
everyday current use. Deterministic and reproducible; every decision is written
out with the rules version that produced it. Deliberately recall-first — a
record is excluded only on an explicit signal, and a record matching nothing is
retained.

**Pass 2 — title and abstract.** Does the record name a specific compound, and
is there any indication that development stopped or never began?

A constraint specific to this corpus governs pass 2: **PubMed records published
before 1966 carry no abstract.** They derive from OLDMEDLINE, which indexed
titles only. For those records the entire machine-readable content is the title,
the journal and the MeSH terms. Pass 2 therefore runs in two modes, and
pre-1966 records can only be sorted as plausible or not, flagged for human
review, never assigned a coded reason.

**Pass 3 — full text.** Expected to be a few hundred records.

Screening decisions, including every exclusion and its reason, are published in
the project repository as they are made.

## Data extraction / charting

A single extraction table, one row per compound, with a fixed field set:
compound; reason shelved (a closed vocabulary of ten codes); whether the blocker
still holds; harm type and route around it for safety-shelved compounds; year
first reported; chemical class and producing organism; a verbatim supporting
quotation; source identifier; language of the primary source; citations since
2015; current revival activity; screen status; notes.

The closed vocabulary for "reason shelved" is the central design decision: it is
what makes the result countable rather than a collection of anecdotes. The codes
are versioned, and two were added during piloting when the first ten compounds
did not fit the original eight.

A reason stated only in a secondary source is not coded. Such rows are marked as
requiring full text. Several modern reviews imply a historical reason through
what their derivative programmes are trying to fix, without ever stating one;
inferring from that is excluded by protocol.

## Appraisal of individual sources

Not applicable in the conventional sense, as this is a scoping review and no
effect estimate is pooled. In its place, gate 3 asks whether the original
evidence was controlled, replicated, or a single small uncontrolled report, and
that judgment is recorded per compound.

## Synthesis plan

Primarily descriptive and tabular: counts of compounds by reason shelved, by
decade, and by language of primary source; cross-tabulation of reason against
whether the blocker still holds; and a narrative account of compounds clearing
all three gates.

The three gates: (1) the stated blocker no longer applies; (2) no current
clinical or preclinical programme exists; (3) the original evidence withstands
scrutiny.

## Current status and timeline

**Piloting has already taken place and is declared here.** Eighteen compounds
have been seeded into the extraction table, three with the reason verified
against a source, and the screening rules were piloted against real records from
the Soviet albomycin literature. The vocabulary was revised twice as a direct
result. No systematic screening of the harvested corpus has begun.

Planned sequence: harvest and deposit the index; run pass 1 and report both the
pre- and post-tightening counts if the rules require adjustment; pass 2; pass 3;
write-up.

## Known limitations, stated in advance

- PubMed is not the whole literature. Pre-1966 indexing is uneven and some
  Soviet and Japanese journals were never indexed, so the index undercounts by
  an unknown amount.
- The 187,815 figure depends on one MeSH-based definition of "antibacterial". A
  different definition moves it substantially.
- Screening accuracy on title-only records is unmeasured and will be estimated
  from a hand-checked sample before any count resting on it is reported.
- Publication bias runs against the review: compounds abandoned quietly leave no
  record at all.
- "Reason not stated" is expected to be the largest category. That is a finding,
  not a gap.

## Deviations from protocol

Tracked and dated in the repository as they occur, and reported in the final
review with the reason for each. Material changes are submitted to OSF as a
registration update with a written justification.

## Data, code and materials availability

All of it public: protocol, screening rules, extraction table, scripts and the
decision logs, in the project repository. The harvested index is deposited
separately as a citable dataset with its own DOI, so that anyone can rerun the
screen or start from the index without repeating the harvest.

## Funding and conflicts of interest

No funding. No conflicts of interest to declare.
