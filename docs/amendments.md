# Development history and protocol amendments

An honest chronology. `docs/protocol.md` previously opened with "Written before
extraction starts, so the rules are not shaped by what we find", while the
registration correctly declared that piloting and extraction had already
happened. Both cannot be true. This file records what actually occurred, in
order, so that pilot-informed decisions are not presented as prospectively
specified.

**The distinction that matters.** Everything below dated on or before the day of
registration is a *pre-registration revision*: the protocol was still being
written, and the pilot shaped it. That is legitimate and normal, and it is only
a problem if it is later described as prospective design. Everything after
registration is a *post-registration deviation* and must be submitted to OSF as
a registration update with a written justification.

**Registration status: REGISTERED on OSF.** Registered `2027-01-02T07:18:48Z` UTC
(`2027-01-01` PST) under OSF Generalized Systematic Review Registration v6:
[https://doi.org/10.17605/OSF.IO/5A4NM](https://doi.org/10.17605/OSF.IO/5A4NM)
([osf.io/5a4nm](https://osf.io/5a4nm/)). Everything under *Pre-registration
history* predates registration; any material protocol change from this point
forward is a post-registration deviation recorded below with a matching OSF
registration update.

---

## Pre-registration history

### 2026-12-21 — Scaffold
Protocol, controlled vocabulary for why a compound was shelved, the extraction
table schema, and a validator. Window initially 1928–1970. Eight reason codes.

### 2026-12-21 — Window widened to 1909–1980; safety rows brought into scope
Opened at 1909 for salvarsan, closed at 1980 after the large natural-product
screening programmes wound down. Toxicity recorded as a comparison rather than a
verdict, so `TOX` rows gained `harm_type` and `route_around`.

**Pilot-informed.** Two codes were added because the first ten rows did not fit
the original eight: `EFF` (judged ineffective, possibly wrongly) and `REG`
(never filed in a given region). Nitroxoline forced `EFF`; fusidic acid forced
`REG`. These were derived from the data, not specified ahead of it.

### 2026-12-21 — Russian and Japanese pass; eight further candidates
Eight compounds added from the Soviet and Japanese literature, bringing the
table to eighteen rows. `NEVER` added as an eleventh code, for compounds never
exploited rather than stopped. The rule that a reason stated only in a review is
not coded was adopted here.

**Pilot-informed.** `NEVER` exists because gamma-actinorhodin did not fit
anything already in the vocabulary.

### 2026-12-21 — Corpus counted; harvester, index summary and parser tests
PubMed queried for real counts rather than estimates: 187,815 antibacterial
records to 1980, of which 13,118 Russian and 4,448 Japanese. The absence of
abstracts before 1966 was found here and split screening into title-only and
title-plus-abstract modes.

### 2026-12-21 — Pass-1 structural screening with a versioned rules file
Rules moved into `data/screen_rules.json` at version 1.0 and applied
mechanically. Tested against real Soviet albomycin records, including the 1958
paper that reads as a clinical report.

### 2026-12-21 — CI, review contract, optional agent review
Deterministic checks on every push, plus `docs/review-contract.md`.

### 2026-12-22 — Independent review; this revision
An independent review recommended changes before merge and before registration.
Every finding was evaluated; the response is in `docs/review-response.md`. The
amendments it produced:

| # | Amendment | Why | Kind |
| --- | --- | --- | --- |
| 1 | Verified shelving reasons corrected from three to **zero** | All three rested on reviews, which the protocol forbids coding from. The count contradicted our own standard. | Correction of fact |
| 2 | Reason codes gained an explicit `reason_evidence_tier`; only `primary_documented` counts as verified | "A citation exists" was being read as "the reason is verified" | Pre-registration revision |
| 3 | Reasons may now carry contributing codes, not one mutually exclusive code | The colistin source names toxicity *and* the availability of safer alternatives; a single code erased the second | Pre-registration revision |
| 4 | Extraction status, development status, evidence availability, reason classification and confidence separated into five fields | `NONE`, `NEVER`, blank and "needs full text" could not distinguish "documented as stopped with no reason given" from "we searched and found nothing" | Pre-registration revision |
| 5 | `record_class` added; out-of-window and revived rows no longer enter review denominators | An out-of-window 1987 record sat in the extraction table with no marking | Pre-registration revision |
| 6 | `LANG` code added, requiring documented evidence that language was a historical barrier | Stops the language-wall hypothesis being coded from the `language` column | Pre-registration revision |
| 7 | Twelfth code; count corrected everywhere (README said ten, registration said ten, the file held eleven) | Three documents disagreed | Correction of fact |
| 8 | Protection evaluated before the publication window in pass 1 | The protocol promised a tracked compound is never excluded; the code excluded two | Correction of code to match protocol |
| 9 | Screening runs write to their own directory with a manifest | Fixed filenames in a gitignored directory could not preserve before-and-after counts | Pre-registration revision |
| 10 | Unit of analysis defined; PCC restated | Compound, programme, region and publication were mixed | Pre-registration revision |
| 11 | Screening validation plan specified before screening | "Tighten the rules and rerun" invited selecting a method for a target workload | Pre-registration revision |
| 12 | Language fields split into five | One `language` column mixed publication language, decision-evidence language and the language of the source consulted | Pre-registration revision |
| 13 | Novelty claim qualified pending a screened prior-review search | The claim rested on a search with no recorded date, database or query | Correction of fact |
| 14 | Pre-1966 abstract rule changed from a date test to a metadata test | A categorical claim about all pre-1966 records, used as a processing rule | Pre-registration revision |
| 15 | Protocol's "written before extraction starts" removed | It was not true | Correction of fact |

---

### 2026-12-22 — Independent check of 1063647, before registration

The first revision added LANG in response to review, not during the pilot.
It requires affirmative evidence of a language barrier. The six commits were
9519c51, e80d32f, 3184cb4, b22125e, fd1ad13 and 1063647. The last updated
review instructions. Entry 14 describes planned pass 2, not implemented code.

This review withdrew one NEVER classification, retained class evidence as
context, documented contributing reasons without assuming priority, and
corrected the siomycin DOI audit. Four secondary rows remain, three within
the provisional fourteen. We corrected the PubMed cap and resume behavior,
replaced unsupported pass thresholds with descriptive checks, separated
overlapping strata, and corrected the solo-review fallback. No formal
screening occurred. The preliminary prior-review search is separate.

Rules 2.1 add the hyphenated Gramicidin-S form after a reproducible false exclusion. On the same 16 fixtures, kept counts changed from 10 to 11. No corpus run.

### 2026-12-30 — Principal researcher decisions (Q2, Q6, Q9, Q10) and OSF v6 mapping

Pre-registration decisions recorded before OSF submission:

- **Q2 (scope & denominators):** Include both global and regional abandonment; record region as a field rather than a filter, with global non-development as the primary denominator.
- **Q6 (reviewer staffing):** Register openly as a single-screener design (explicit departure from JBI dual screening) using deterministic Pass-1 rules (`scripts/screen1.py`), blinded delayed repeat self-audit for within-reader consistency, full public exclusion logs, and a verification cap keeping primary-source reasons marked *single-reader extracted, pending independent verification* until a second human checks the quoted passage.
- **Q9 (declarations):** Unfunded independent personal project; no competing financial or non-financial interests; affiliation listed as Independent Researcher (no university affiliation or unrelated business entity claimed; any future institutional library/ILL access acknowledged under resources without implying endorsement); AI assistance disclosed in Methods and never credited as an author.
- **Q10 (staging):** Primary Objective 1 is the historical evidence map and open bibliographic index (published first as a standalone contribution); present-day relevance reassessment (Gate 1) is registered as a separate, staged future objective requiring named subject-matter expertise.
- **OSF v6 submission draft:** Mapped all 61 required long-text blocks (and 2 optional file inputs) of OSF Generalized Systematic Review Registration v6 into `docs/osf-v6-submission.md`.

### 2027-01-02 UTC (2027-01-01 PST) — Public OSF registration minted

Submitted and publicly approved OSF Generalized Systematic Review Registration
v6 (`69cbc587cd7e8b69fa11ab52`):
- **DOI:** [10.17605/OSF.IO/5A4NM](https://doi.org/10.17605/OSF.IO/5A4NM) ([osf.io/5a4nm](https://osf.io/5a4nm/))
- **Timestamp:** `2027-01-02T07:18:48Z` UTC (`2027-01-01` PST)
- **Author / License:** Duncan Lawrence (Independent Researcher), CC-BY 4.0
- **Uploaded supporting files:** `docs/protocol.md`, `docs/screening-validation.md`, and `data/screen_rules.json` (Screening #33); `data/evidence_states.csv`, `data/reason_codes.csv`, and `scripts/validate.py` (Extraction #43).

## Post-registration deviations

None. This section stays empty until an OSF registration exists, and every entry
after that must record the date, what changed, why, and what it does to the
results, with a matching OSF registration update.
