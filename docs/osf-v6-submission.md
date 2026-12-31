# OSF Generalized Systematic Review Registration (v6) — Submission-Ready Draft

- **OSF Schema:** Generalized Systematic Review Registration, version 6 (`69cbc587cd7e8b69fa11ab52`)
- **Structure:** 61 required long-text blocks + 2 optional file uploads across 5 pages
- **Status:** Ready for researcher final check and paste into OSF (not yet submitted; no DOI assigned yet)
- **Before clicking Register on OSF:** Replace `[Author Full Name]` in the OSF contributor/metadata form (and in blocks #14–#16 if needed) and verify the actual submission date in block #4.

---

## Metadata (OSF Registration Form Header)

- **Title:** Shelved antibacterial compounds, 1909–1980: a scoping review and historical evidence map of why development stopped
- **Contributors / Author:** `[Author Full Name]` (Principal Researcher, Guarantor)
- **Affiliation:** Independent Researcher
- **License:** CC-BY 4.0 (recommended for open protocol and dataset)
- **Project Repository:** `https://github.com/Tlazolt/skrbls` (branch `screen-scaffold`)

---

## Page 1: Review Methods

### 1. Type of review (`376-8`)
Scoping review (evidence map), reported against the PRISMA Extension for Scoping Reviews (PRISMA-ScR). A scoping review rather than a conventional systematic review of intervention effectiveness is used because the objective is to map a historical body of literature—identifying pre-1980 antibacterial compounds that did not reach sustained clinical use and charting the primary-source reasons recorded for cessation—rather than pooling effect estimates. No meta-analysis is planned. PROSPERO explicitly excludes scoping reviews; therefore this protocol is registered on OSF.

### 2. Review stages (`376-10`)
1. Pre-registration pilot and protocol design (completed before registration; disclosed in `docs/amendments.md`).
2. Formal Stage 1 — Corpus harvest and bibliographic index deposition (freezing the PubMed PMID list, harvesting metadata via NCBI E-utilities, and generating abstract-availability statistics by decade).
3. Formal Stage 2 — Pass-1 deterministic structural screening (`scripts/screen1.py` with versioned `data/screen_rules.json`) plus exclusion audit and independent challenge-set check (`docs/screening-validation.md`).
4. Formal Stage 3 — Pass-2 title/abstract (or title-only where `has_abstract = false`) screening, followed by Pass-3 full-text retrieval and screening.
5. Formal Stage 4 — Data charting/extraction of historical development status, evidence availability, primary-source shelving reasons, and language/provenance metadata.
6. Formal Stage 5 — Descriptive synthesis, PRISMA-ScR reporting, and public release of the historical evidence map and dataset (Paper 1).
7. Staged Future Objective (outside Paper 1) — Expert-led present-day relevance reassessment (Gate 1), contingent on securing a named clinician or antimicrobial chemist adviser.

### 3. Current review stage (`376-12`)
Pre-registration / post-pilot. Piloting has taken place and is declared openly: 18 compounds were purposively seeded into `data/candidates.csv` (14 provisional `review_population`, 2 `revived_comparator`, 1 `out_of_window_control`, 1 `pending_eligibility_decision`; 11 awaiting full text, 7 not started; **0** primary-source verified reasons, 4 secondary-reported reasons). A preliminary PubMed count query (2026-12-21) and a targeted metadata prior-review screen (2026-12-22; `docs/prior-review-search.md`) were conducted. No formal corpus harvest, no formal screening of the harvested corpus, and no primary-source verification have begun. No pilot row enters a formal analytic denominator without passing through the registered screening and extraction workflow.

### 4. Start date (`376-14`)
Pre-registration protocol design and piloting began on 2026-12-21. Formal Stage 1 (corpus harvest) will begin immediately after this OSF registration is stamped and assigned a DOI (planned start: January 2027).

### 5. End date (`376-16`)
Estimated completion of Stage 1 (harvested bibliographic index with DOI): Q1 2027. Estimated completion of Stage 2–5 (historical evidence map and PRISMA-ScR manuscript, Paper 1): Q4 2027. Because this is an unfunded solo project, the timeline is staged so that Stage 1 (the frozen index) is a standalone deliverable regardless of downstream full-text retrieval speed.

### 6. Background (`376-18`)
Antibacterial screening programmes between 1909 (Ehrlich's salvarsan) and 1980 (the winding down of large natural-product screening campaigns) reported far more compounds with antibacterial activity than ever reached sustained clinical use. Many were set aside for reasons not necessarily tied to lack of antibacterial activity: an adequate comparator already existed, formulation or synthesis was difficult, commercial need was absent, regulatory filing never occurred in a given region, or results were published in non-English journals (such as Soviet *Antibiotiki* or Japanese *Journal of Antibiotics*) with limited international circulation.

Antimicrobial resistance has altered the clinical context against which some historical decisions were made (e.g., colistin and pleuromutilin/lefamulin). However, claims about "lost" or "shelved" antibiotics frequently rely on secondary reviews or retrospective inference rather than contemporaneous primary records. A targeted metadata screen on 2026-12-22 of 376 PubMed records, 304 OSF registrations, and 1 PROSPERO record (`docs/prior-review-search.md`) identified no clear equivalent systematic evidence map (two OSF records remained opaque at metadata level; no priority claim is made). Building a transparent, evidence-tiered historical map—separating primary-source documented cessation reasons from secondary reports, inferences, and missing records—is a foundational contribution regardless of how many compounds ultimately have documented reasons.

### 7. Primary research question(s) (`376-20`)
**Primary Objective 1 (Paper 1 — Historical Evidence Map):** For antibacterial compounds first reported in the published literature between 1909 and 1980 that did not reach sustained clinical use (globally, or in a specified region), what reason is documented in primary historical sources for development stopping or never beginning, and what is the state of the documentary evidence underlying each account?

**Staged Future Objective (separate from Paper 1):** For compounds with a primary-source documented cessation reason, does a subsequent expert-led review find that the historical blocker still holds under present-day conditions? This staged objective is explicitly separated from Paper 1 because it requires named domain expertise in antimicrobial pharmacology/clinical medicine not currently on the team.

### 8. Secondary research question(s) (`376-22`)
1. **Missingness vs. unlocated evidence:** Across eligible compounds, how often does a primary record state that work stopped without giving a reason (`NONE`), how often was a compound published with activity and never taken up (`NEVER`), and how often did our search fail to locate any decision record (`not_located` / `inaccessible`)? These are reported as separate counts.
2. **Non-English literature distribution:** What proportion of the screened records and eligible primary literature is published in languages other than English (with particular attention to Russian, Japanese, German, and French), and how does abstract availability vary by decade and language (reflecting pre-1966 OLDMEDLINE title-only indexing)?
3. **Documented language barriers (descriptive):** How often do historical or primary sources explicitly identify a language barrier (`LANG`) as a factor in non-adoption? (Descriptive count only; an abandoned-only sample cannot estimate whether publication language causally predicts abandonment.)
4. **Global vs. regional split:** How do cessation counts and reason distributions differ between the primary global non-development denominator and region-specific non-development cases (e.g., compounds used in one jurisdiction but never filed or approved in another)?

### 9. Expectations / hypotheses (`376-24`)
Because this is a descriptive scoping review, no formal statistical hypothesis tests are planned. Three prespecified expectations are documented to guard against post-hoc reframing:
1. **"Reason not stated" and unlocated evidence will be large categories.** Many early papers report activity without documenting subsequent development decisions; a high rate of `not_located` or `NONE` is an expected finding, not a methodological failure.
2. **Secondary-source claims will outnumber primary-source documented reasons.** In the 18-compound pilot, 0 reasons were verified from primary sources and 4 rested on secondary reviews.
3. **Pre-1966 records will largely lack abstracts** (OLDMEDLINE title-only indexing), requiring two-mode screening based on record-level `has_abstract` metadata rather than publication year.

### 10. Dependent variable(s) / outcome(s) / main variables (`376-26`)
Per eligible development programme (compound–region–indication unit), the main charted outcomes are:
- `development_status` (7 controlled states: `undetermined`, `never_exploited`, `stopped_before_sustained_use`, `withdrawn_after_clinical_use`, `revived_after_discontinuation`, `region_specific_use`, `sustained_current_use`).
- `reason_codes` (closed 12-code controlled vocabulary in `data/reason_codes.csv`: `TOX`, `ALT`, `NEED`, `FORM`, `COST`, `SPEC`, `PK`, `EFF`, `REG`, `LANG`, `NEVER`, `NONE`; multiple contributing codes allowed without forcing a single mutually exclusive code).
- `evidence_availability` (7 controlled states: `not_searched`, `not_located`, `secondary_only`, `primary_identified_not_examined`, `inaccessible`, `primary_examined`, `conflicting`).
- `reason_evidence_tier` (4 controlled tiers: `not_established`, `inferred`, `secondary_reported`, `primary_documented`).
- `reason_confidence` (`none`, `low`, `moderate`, `high`).

### 11. Independent variable(s) / intervention(s) / treatment(s) (`376-28`)
Not applicable in the intervention-trial sense. The scoping review maps historical antibacterial compounds/programmes stratified by:
- Decade of first published report of antibacterial activity (`first_reported`, 1909–1980).
- Primary publication language and source language fields (six separate language, access, and translation fields).
- Geographic/regulatory scope (global non-development vs. region-specific non-development).
- Chemical class and producing organism.

### 12. Additional variable(s) / covariate(s) (`376-30`)
- `record_class` (`review_population`, `revived_comparator`, `out_of_window_control`, `calibration_example`, `pending_eligibility_decision`) to enforce strict denominator separation.
- `has_abstract` metadata flag (governs two-mode Pass-2 screening).
- `first_reported_source` (documents whether the discovery/report year is traced to a primary report or a secondary source).
- `harm_type` and `route_around` (recorded for `TOX` rows as historical descriptions, without present-day clinical recommendation).
- Citations since 2015 and current revival activity indicators (contextual provenance fields).
- Verification status (distinguishing single-reader extracted rows from independently second-reader verified rows).

### 13. Software (`376-32`)
- **Custom Python 3.12 pipeline** (in `https://github.com/Tlazolt/skrbls`, branch `screen-scaffold`):
  - `scripts/harvest.py` (NCBI E-utilities PubMed harvester; freezes PMID lists, resumes by identifier, splits queries by year to stay below the 10,000-ID ESearch cap).
  - `scripts/index_stats.py` (computes corpus counts and `has_abstract` distributions by decade and language).
  - `scripts/screen1.py` (Pass-1 deterministic structural screening against versioned `data/screen_rules.json`, currently v2.1).
  - `scripts/validate.py` and `scripts/check_protection.py` (schema, controlled-vocabulary, and alias-protection validators, verified via `pytest` in GitHub Actions CI).
- **Version control & CI:** Git and GitHub Actions (Python 3.12).
- **AI assistance (disclosed method):** Large language models (Anthropic Claude, Opus 5 family; and Gemini / other models if used in later workflow steps, with exact model identifier and date logged per step) are used for protocol drafting, code authoring, bibliographic organization, and flagging discrepancies. Models are **not** used in Pass 1 (purely deterministic rules), may not unilaterally exclude records at Pass 2 without human audit, and never assign verified primary-source status.

### 14. Funding (`376-34`)
Unfunded independent personal research project (initiated during winter break, December 2026). No external grant, commercial sponsorship, or institutional funding was received. If institutional library subscriptions or interlibrary loan services are later used to obtain paywalled historical full texts, that access will be acknowledged in the final report without implying institutional sponsorship or endorsement.

### 15. Conflicts of interest (`376-36`)
The author (`[Author Full Name]`, Independent Researcher) declares no financial or non-financial competing interests. The author has no pharmaceutical, biotechnology, or antimicrobial commercial affiliations, patents, or financial stakes in any compound examined.

### 16. Overlapping authorships (`376-38`)
None. The author has not authored any primary or secondary studies eligible for inclusion in this review (1909–1980 antibacterial literature or subsequent compound reviews).

---

## Page 2: Search Strategy

### 17. Databases (`376-42`)
- **Primary electronic database:** PubMed / MEDLINE (including pre-1966 OLDMEDLINE records).
- **Targeted historical / specialist sources (supplementary):**
  - *The Journal of Antibiotics* archive (and its predecessor Japanese-language series).
  - Soviet-era antibiotic journals (*Antibiotiki*, *Antibiotiki i Khimioterapiya*, *Biokhimiia*, *Izvestiia Akademii nauk SSSR*) via indexed records and physical/interlibrary holdings where obtainable.
  - Berdy's antibiotic compendia (used strictly as an index/finding aid into primary literature, never as a primary source for cessation reasons).
  - Patent records (where compounds were claimed and never progressed) and reference lists of historical reviews written from within non-English literatures.

### 18. Interfaces (`376-44`)
- PubMed / MEDLINE accessed programmatically via the **NCBI E-utilities REST API** (`esearch.fcgi` and `efetch.fcgi`) using `scripts/harvest.py`.
- Supplementary archives accessed via publisher web archives (*The Journal of Antibiotics* / J-STAGE / Nature archive), PubMed Central (PMC), Europe PMC, and library/interlibrary loan catalogues as needed for full-text retrieval.

### 19. Grey literature (`376-46`)
Historical patent filings, institutional/departmental archival reports, and antibiotic compendia (e.g., Berdy) are used as supplementary pointers to locate primary reports or documented cessation decisions. Unindexed theses, unpublished pharmaceutical company internal files, and non-public regulatory dossiers are not systematically searched; where referenced in published literature, they are noted as inaccessible or unverified rather than assumed absent.

### 20. Inclusion and exclusion criteria (`376-48`)
**PCC Framework:**
- **Population:** Development programmes for antibacterial compounds (natural-product, semi-synthetic, or synthetic), indexed at the compound–region–indication level, with at least one published report of antibacterial activity first published between **1909 and 1980** (inclusive).
- **Concept:** The documented historical reason(s) development stopped before sustained clinical use, was withdrawn after clinical use, or never began; plus the evidence tier supporting that account.
- **Context:** Published research literature in **any language** (no language restriction). The 1909–1980 date window applies strictly to the **first published report of antibacterial activity** (`first_reported`); evidence sources documenting why development stopped may be of any publication date.

**Global vs. Regional Rule (Q2 Decision):** Both global and regional non-development are included. Region is recorded as a structured field rather than used as an exclusion filter, and **global non-development** serves as the primary analytic denominator, with region-specific non-development reported in a separate secondary stratum.

**Include:**
- Antibacterial compounds first reported 1909–1980 with published antibacterial activity data that did not reach sustained clinical use (globally or in a specified region), or reached clinical use and were withdrawn for a reason other than lack of efficacy.
- Revived compounds (shelved and later returned to clinical use, e.g., colistin, pleuromutilin) are retained strictly in a separate `revived_comparator` validation stratum and never folded into the main prevalence denominator.

**Exclude:**
- Compounds in continuous, sustained routine clinical use across major regulated jurisdictions without a documented discontinuation/revival gap.
- Antifungals, antivirals, antiparasitics, and antineoplastics without antibacterial activity data.
- Compounds with only chemical structure reports and no antibacterial activity data.
- Secondary review mentions that cannot be traced to a primary report (logged as unresolved/excluded from verified counts).

### 21. Query strings (`376-50`)
**Primary PubMed executable query:**
`"anti-bacterial agents"[Pharmacological Action] AND 1909:1980[dp]`

To comply with NCBI ESearch's 10,000-record retrieval cap per query, `scripts/harvest.py` partitions the query by single publication year (`"anti-bacterial agents"[Pharmacological Action] AND YYYY:YYYY[dp]`), reconciles the distinct union of PMIDs against the parent query count, and halts if any single year exceeds 10,000 records (requiring finer date splitting). Language slice counts verified on 2026-12-21 used the same base query with `AND russian[la]` (13,118 records) and `AND japanese[la]` (4,448 records) against a parent count of 187,815 records. Supplementary archive and compendium searches are targeted by compound name, synonym, and citation chasing and will be logged with exact query strings and dates in the repository.

### 22. Search validation procedure (`376-52`)
Search and Pass-1 screening validation follow `docs/screening-validation.md`:
1. **Independent challenge set:** Before applying frozen screening rules to the corpus, assemble up to 30 eligible compound–record pairs (one prespecified PMID each) drawn from independent catalogues, compendia, and review lists, checking for overlap with the 18 pilot compounds and separating retrieval failures (not in PubMed harvest) from screening exclusions.
2. **Harvester integrity checks:** Freeze the full PMID list with query string and retrieval date before fetching records; verify union count against the parent ESearch count; never silently treat an empty or partial fetch as complete (`tests/test_harvest_integrity.py`).
3. **Alias protection probes:** Verify that known compound names/aliases in `data/screen_rules.json` are routed correctly (tested as software verification only, never reported as corpus recall).

### 23. Other search strategies (`376-54`)
Backward citation chasing (reference lists of historical reviews and non-English papers) and forward citation tracking (to locate later accounts of discontinuation, withdrawal, or revival) will be used for compounds entering Stage 3 (full-text charting). Every source retrieved outside the frozen PubMed harvest is tagged by provenance so PubMed yield and supplementary yield are reported separately.

### 24. Procedures to contact authors (`376-56`)
Not planned as a routine procedure. Because the target literature spans 1909–1980, most primary authors are deceased or retired. Where a modern historian, archivist, or librarian is contacted solely to locate an unavailable historical full text, the request and outcome (obtained vs. unavailable) will be logged in the repository without sharing personal details publicly.

### 25. Results of contacting authors (`376-58`)
Not applicable at registration; any librarian or archival retrieval outcomes during Stage 3 will be reported in aggregate in the PRISMA-ScR flow diagram (as full texts obtained vs. `inaccessible` with obstacle noted).

### 26. Search expiration and repetition (`376-60`)
Because the target publication window (1909–1980) is historically closed, new records enter PubMed only through retrospective indexing or metadata corrections. The primary PubMed query will be frozen at Stage 1 with its exact retrieval date and PMID list. Immediately prior to final manuscript submission, the query will be rerun once; both dates and counts will be reported, and any newly indexed PMIDs will be screened and reported as a separate increment rather than merged silently into the frozen index.

### 27. Search strategy justification (`376-62`)
Using `"anti-bacterial agents"[Pharmacological Action]` in PubMed balances feasibility and breadth for an unfunded solo review: preliminary counts (187,815 records to 1980, including 13,118 Russian and 4,448 Japanese) show the corpus is tractable for deterministic Pass-1 filtering and staged human review. Relying on a single MeSH-based PubMed query is a known limitation (pre-1966 OLDMEDLINE indexing is uneven, and many Soviet and Japanese journals were never indexed in MEDLINE); this is mitigated by supplementary targeted searches in *The Journal of Antibiotics*, Soviet journals, and Berdy's compendia, and by reporting PubMed coverage limits transparently.

### 28. Miscellaneous search strategy details (`376-64`)
Within PubMed, deduplication is exact by PMID at harvest (`scripts/harvest.py` logs any duplicate PMIDs returned across year slices). Across databases/supplementary sources, records are linked by DOI where available and otherwise by normalized title, first author, and year, with every merge logged. Full texts are never redistributed; public dataset deposits will comply with NLM E-utilities redistribution terms (excluding abstracts unless redistribution is explicitly confirmed, while retaining PMIDs so any user can re-fetch them).

---

## Page 3: Screening

### 29. Screening stages (`376-68`)
Three sequential, logged screening stages:
1. **Pass 1 — Deterministic structural screen (`scripts/screen1.py`):** Applied mechanically to all harvested metadata using versioned `data/screen_rules.json` (v2.1). No LLM and no human judgment. Recall-first: excludes only on explicit non-target signals (e.g., clearly non-antibacterial classes, clinical guidelines/reviews with no compound-level discovery signal) while protecting listed compound aliases ahead of date-window checks.
2. **Pass 2 — Title/abstract (or title-only) human screen:** Governed by record-level `has_abstract` metadata (not publication year). Records with abstracts are screened on title + abstract; records without abstracts (common in pre-1966 OLDMEDLINE) are sorted coarsely on title only into *plausible* vs. *not plausible* and never assigned a coded reason at Pass 2.
3. **Pass 3 — Full-text eligibility screen:** Full texts of Pass-2 retained records are sought (open access, PMC, library/interlibrary loan). Unobtainable full texts are retained in the accounting as `inaccessible` with the specific obstacle logged rather than silently dropped.

### 30. Screened fields / blinding (`376-70`)
At Pass 1, deterministic rules inspect structured bibliographic metadata (PMID, publication year, title, abstract if present, MeSH terms, publication types, language). At Pass 2 and Pass 3, titles, abstracts (when present), authors, journal names, publication years, and languages are visible—blinding journal/year/language is not used because publication year (1909–1980 window) and language (non-English tracking) are core eligibility and classification variables.

### 31. Used exclusion criteria (`376-72`)
1. Outside the 1909–1980 window for first published report of antibacterial activity (note: out-of-window papers discussing an *in-window* compound are retained as evidence sources; out-of-window compounds are excluded or tagged `out_of_window_control`).
2. Not an antibacterial compound (antifungal, antiviral, antiparasitic, or non-antimicrobial agent).
3. No published antibacterial activity data (structure-only or purely theoretical mention).
4. Compound in continuous, sustained routine clinical use with no discontinuation/revival gap (per global definition; region-specific cases are tagged rather than silently excluded).
5. Secondary mention with no traceable primary source (excluded from verified counts; retained in unresolved log).

### 32. Screener instructions (`376-74`)
Screening rules and decision procedures are codified in `docs/protocol.md`, `data/screen_rules.json` (v2.1), and `docs/screening-validation.md`. Key instructions:
- Err on the side of inclusion (recall-first) whenever a title-only record is ambiguous.
- Never infer a shelving reason from a title or abstract alone.
- Record an explicit exclusion reason code for every excluded record; never drop a record silently.
- Never tighten Pass-1 rules solely to reduce workload; any rule revision requires a new version number, `--follows` run linkage, and reporting of before-and-after counts.

### 33. Screener instructions file (`376-76`, optional upload)
*Optional upload on OSF:* Upload `docs/protocol.md`, `data/screen_rules.json`, and `docs/screening-validation.md` from `https://github.com/Tlazolt/skrbls` (branch `screen-scaffold`).

### 34. Screening reliability (`376-78`)
**Explicit departure from JBI dual screening (Q6 Decision):** One human reviewer (`[Author Full Name]`) is currently available; independent dual screening at Pass 2 and Pass 3 is not staffed. No inter-rater reliability statistic (e.g., Cohen's kappa) will be claimed unless a second independent human reviewer joins the project.

To provide transparent auditability under a solo-screener design:
1. Pass 1 is 100% deterministic and reproducible via versioned code (`scripts/screen1.py`).
2. **Pass-1 exclusion audit (`docs/screening-validation.md`):** Stratified random sample of up to 300 excluded records (up to 60 non-English + up to 60 per English era stratum: pre-1940, 1940–55, 1956–65, 1966–80; plus census/separate audit of missing-language/date exceptions), with weighted estimates and 95% Wilson intervals reported.
3. **Solo within-reader consistency check:** At Pass 2, the solo screener will perform a delayed, blinded repeat screen on a random sample (10% or up to 200 records, whichever is smaller) after a minimum 14-day washout period, reporting intra-rater agreement transparently as within-reader consistency only (never as independent validation).
4. **Open logs:** Every screening decision and exclusion reason is published in the repository for external audit.

### 35. Screening reconciliation procedure (`376-80`)
For the solo-screener workflow, any discrepancy found during the Pass-1 exclusion audit or the delayed blinded repeat screen is logged with its PMID, original decision, repeat decision, and final resolution; uncertain cases default to inclusion for Pass-3 full-text review. If a second human reviewer is later recruited for dual screening or an audit sample, disagreements will be resolved by documented discussion and, if unresolved, conservatively retained for full-text review (or referred to an agreed third adjudicator if available).

### 36. Sampling and sample size (`376-82`)
All ~187,815 harvested PubMed records will pass through deterministic Pass 1 (no corpus subsampling at Pass 1). Because Pass 1 has never been run on the full corpus, the expected kept volume (previously rough-estimated at 20,000–40,000 records) is an unvalidated planning expectation; if Pass-1 retention is larger than solo screening capacity allows in one pass, Pass-2 screening will proceed in prespecified, randomly ordered or decade-stratified batches with exact coverage denominators reported (never cherry-picking compounds). Audit sample sizes (up to 300 Pass-1 exclusions; up to 30 independent challenge pairs) are feasibility conventions documented in `docs/screening-validation.md`.

### 37. Screening procedure justification (`376-84`)
A hybrid deterministic-plus-human staged workflow is necessary to handle ~188,000 historical records transparently without hidden black-box filtering. Splitting Pass 2 by `has_abstract` metadata prevents misclassifying pre-1966 OLDMEDLINE title-only records. Declaring the solo-screener limitation upfront, backed by deterministic Pass-1 rules, a stratified exclusion audit, a delayed self-audit, and full public logs, is more honest than claiming dual screening that does not exist.

### 38. Data management and sharing (`376-86`)
All screening scripts, versioned rule files, random seeds, run manifests, and PMID-level decision logs (excluding restricted full-text payloads or non-redistributable abstracts) will be stored in Git/GitHub (`https://github.com/Tlazolt/skrbls`) and archived with a DOI on OSF/Zenodo upon Stage 1 and manuscript completion.

### 39. Miscellaneous screening details (`376-88`)
AI tools may assist in organizing bibliographic metadata, translating non-English titles/abstracts for triage (with translations verified by a second route before any coded reason is assigned), and flagging potential duplicates or discrepancies, but may never unilaterally exclude a record without human audit or assign final eligibility.

---

## Page 4: Extraction

### 40. Entities to extract (`376-92`)
Extraction is recorded at the **compound–region–indication development programme** level (with a unique programme key resolving multi-region histories, extending the pilot's compound-level `data/candidates.csv` schema). Fields extracted:
- Identifiers & classification: `compound`, `region`, `indication`, `record_class`, `extraction_status`, `development_status`.
- Evidence & reason coding: `evidence_availability`, `reason_codes` (from the 12-code vocabulary in `data/reason_codes.csv`, allowing multiple contributing codes), `reason_evidence_tier`, `reason_confidence`.
- Historical metadata: `first_reported` (year), `first_reported_source`, chemical class, producing organism, `harm_type` and `route_around` (historical description for `TOX` rows).
- Provenance & quotations: verbatim supporting quotation, exact source locator (DOI/PMID/page/section), explicit note on what the quotation does and does not establish, primary sources, secondary sources.
- Language & access (6 fields): primary publication language, decision-evidence language, language of source consulted, access status, translation method/verification, `language_barrier_documented` (`yes`/`no`/`unknown`).
- Context: citations since 2015, current revival activity, `blocker_still_holds` (held at `unknown` in Paper 1 pending staged expert review), notes.

### 41. Extraction stages (`376-94`)
1. **Pilot calibration (pre-registration, completed):** 18 purposively selected compounds used to develop and test the schema and controlled vocabularies (0 primary-verified reasons).
2. **Pre-formal form check:** Test the updated programme-key extraction table on 10 additional full-text records before bulk extraction; record any schema refinements in `docs/amendments.md` and as an OSF update.
3. **Formal primary-source extraction:** Human extraction from full-text primary sources (and separate logging of secondary-only pointers), validated mechanically by `scripts/validate.py`.
4. **Independent verification stage (conditional on second reader):** Verification of quoted passages and reason codes by a second human reader before any row is promoted from *single-reader extracted* to *independently verified*.

### 42. Extractor instructions (`376-96`)
Codified in `docs/protocol.md`, `data/reason_codes.csv`, and `data/evidence_states.csv`. Core rules:
- Only a primary source examined in full may support `reason_evidence_tier = primary_documented`.
- Reasons stated only in review articles or modern retrospective summaries are coded at `secondary_reported` and never counted in the verified primary-source total.
- Reasons implied by later derivative programmes (e.g., a later paper making water-soluble derivatives) are recorded as `inferred` in notes and never coded as a documented reason.
- `LANG` requires an affirmative historical statement that language was a barrier; it may never be assigned solely because a paper was published in a non-English language.
- Missingness is coded explicitly (`NONE` vs. `NEVER` vs. `not_located` vs. `inaccessible`), never imputed.
- Non-English decision passages must be verified via a second translation route (e.g., independent translation tool + glossary check, or bilingual reader) before coding.

### 43. Extractor instructions file (`376-98`, optional upload)
*Optional upload on OSF:* Upload `data/reason_codes.csv`, `data/evidence_states.csv`, and `scripts/validate.py` from `https://github.com/Tlazolt/skrbls` (branch `screen-scaffold`).

### 44. Extractor masking (`376-100`)
No blinding of bibliographic metadata or hypotheses during extraction; the sole extractor is also the protocol author. To mitigate confirmation bias, extraction requires verbatim quotations, explicit "what this quote does and does not establish" fields, strict controlled vocabularies enforced by `scripts/validate.py`, and separation of primary vs. secondary evidence tiers.

### 45. Extraction reliability (`376-102`)
**Single-extractor design with strict verification cap (Q6 Decision):** Because only one human extractor is currently available, no inter-extractor reliability statistic is claimed. All primary-source rows extracted by the sole researcher carry an explicit status of **single-reader extracted, pending independent verification**. No row will be reported as independently verified unless a second human reader opens the primary source, verifies the verbatim quotation against the source, and confirms the assigned reason code(s).

### 46. Extraction reconciliation procedure (`376-104`)
When a second human reader is available to audit extracted rows (either during the study or prior to journal submission), any discrepancy in quotation accuracy, evidence tier, or reason code is logged in the repository with both readers' assessments and resolved by documented discussion; unresolved disagreements are recorded as `conflicting` (for source disagreement) or retained at the more conservative evidence tier.

### 47. Extraction procedure justification (`376-106`)
Separating `extraction_status`, `development_status`, `evidence_availability`, `reason_evidence_tier`, and `reason_confidence` prevents the conflation observed during piloting (where secondary review claims were initially misread as verified reasons). Allowing multiple contributing reason codes prevents erasing co-occurring historical causes (e.g., toxicity alongside safer alternatives).

### 48. Data management and sharing (`376-108`)
The extraction table (`data/candidates.csv` and formal Stage-4 tables), controlled vocabularies, validation scripts, and citation audit logs are maintained as UTF-8 CSV/Markdown files under Git version control and will be released publicly under CC-BY 4.0 alongside a versioned OSF/Zenodo archive upon completion. Full-text PDFs of copyrighted articles will not be redistributed.

### 49. Miscellaneous extraction details (`376-110`)
AI tools may assist in drafting initial structured metadata from open-access texts or organizing bibliographic fields, but every quotation, locator, evidence tier, and reason code entering the final dataset must be checked directly against the source by a human reader. All AI-assisted steps are logged with model name and date.

---

## Page 5: Synthesis and Quality Assessment

### 50. Planned data transformations (`376-114`)
No statistical effect-size transformations or pooling are planned. Structured data transformations are limited to:
- Grouping `first_reported` years into decades (1909–1919, 1920–1929, …, 1970–1980).
- Aggregating multi-code `reason_codes` into both principal-reason counts (only where a source explicitly ranks one cause as primary; otherwise unranked) and any-mention counts.
- Stratifying counts by `record_class`, global vs. regional scope, `reason_evidence_tier`, `evidence_availability`, primary publication language, and `has_abstract` status.

### 51. Missing data (`376-116`)
Missing data are never imputed and never collapsed into adjacent categories. Every form of missingness is reported as an explicit primary finding:
- `NONE` (primary record confirms development stopped, gives no reason).
- `NEVER` (published with activity; no development programme recorded).
- `not_located` (searched and no decision record found).
- `inaccessible` (primary source identified but full text unobtainable, with obstacle logged).
- `undetermined` (development status not yet established).

### 52. Data validation (`376-118`)
Mechanical validation runs automatically via `scripts/validate.py` and `pytest` on every commit, enforcing:
- Closed controlled vocabularies for all status, tier, availability, confidence, and reason-code fields.
- Cross-field invariants (e.g., `primary_documented` rejected unless `evidence_availability = primary_examined` and a primary source locator + verbatim quote are present; `LANG` rejected without affirmative documentation).
- Citation/identifier verification (DOI/PMID resolution checks and manual quotation-vs-source audit, following `docs/citation-audit.md`).

### 53. Quality assessment (`376-120`)
Formal risk-of-bias tools for randomized trials (e.g., RoB 2) are not applicable to a historical scoping review. Instead, source-level documentary quality is appraised through two explicit mechanisms:
1. **Evidence-tier classification (`reason_evidence_tier` and `evidence_availability`):** Distinguishes contemporaneous primary records examined in full from secondary accounts, inferences, and unexamined sources.
2. **Historical evidence scrutiny (Gate 3, descriptive):** Records whether the original antibacterial activity report was controlled, replicated, or a single small uncontrolled report, and notes any conflicting accounts (`evidence_availability = conflicting`).

### 54. Synthesis plan (`376-122`)
Primarily descriptive, tabular, and narrative, reported against PRISMA-ScR. **Strict denominator rule:** every reported count explicitly states its denominator; nothing is reported over "all rows combined."

Planned denominators (reported separately):
1. Primary global `review_population` (compounds not in sustained clinical use globally).
2. Secondary regional `review_population` (region-specific non-development programmes).
3. `primary_documented` reasons (distinguishing single-reader extracted vs. independently verified).
4. `secondary_reported` reasons (descriptive only, never summed with primary-documented counts).
5. `revived_comparator` validation stratum (e.g., colistin, pleuromutilin).
6. `out_of_window_control` audit stratum.

Planned outputs for Paper 1:
- PRISMA-ScR flow diagram from frozen PubMed harvest through Pass 1, Pass 2 (split by `has_abstract`), and Pass 3.
- Corpus abstract-availability profile by decade and language.
- Distribution of `development_status`, `evidence_availability`, `reason_evidence_tier`, and 12-code `reason_codes` (any-mention and explicitly ranked principal), stratified by decade, language, and global vs. regional scope.
- Narrative evidence map highlighting documented cessation patterns and major documentary gaps.

*Staged Future Objective (excluded from Paper 1):* Present-day relevance assessment (Gate 1: whether a documented blocker still holds) will not be synthesized in Paper 1; `blocker_still_holds` remains `unknown` unless a named clinician or antimicrobial chemist reviews and signs off on individual primary-documented rows in a subsequent study.

### 55. Criteria for conclusions / inference criteria (`376-124`)
No inferential statistical cutoffs or p-value thresholds are used. Epistemic conclusions are governed by strict reporting rules:
- Only `primary_documented` rows (and only those independently verified by a second reader, if available) may be described as verified historical cessation reasons.
- A high proportion of `not_located`, `inaccessible`, or `NONE` rows—or even zero independently verified reasons—will be reported transparently as a substantive finding about the historical record.
- No causal inference will be drawn about whether language or chemical class predicts abandonment from an abandoned-only sample.
- No clinical or laboratory recommendation to re-test any compound will be made in Paper 1.

### 56. Synthesist blinding (`376-126`)
Not applicable / unblinded. The sole researcher conducting extraction also conducts the descriptive synthesis. Guardrails against selective reporting include this preregistration, strict denominator separation, automated validation of evidence tiers, and public release of the complete underlying dataset.

### 57. Synthesis reliability (`376-128`)
Because synthesis consists of deterministic descriptive tabulations generated directly from validated CSV files (`data/candidates.csv` and formal Stage-4 tables), all counts and tables will be script-generated and reproducible from the public repository. Narrative interpretations will be tied explicitly to table denominators and quotation IDs.

### 58. Synthesis reconciliation procedure (`376-130`)
Not applicable for solo descriptive synthesis; if a second human reviewer or domain adviser later joins and disagrees with a narrative interpretation or classification, the disagreement will be logged in the repository and reported transparently (with conflicting primary accounts coded as `conflicting`).

### 59. Publication bias analyses (`376-132`)
Quantitative publication-bias tests (e.g., funnel plots, Egger's test) are not applicable because no effect sizes are pooled. Structural historical publication bias is central to the review and is addressed qualitatively and descriptively:
- Compounds abandoned quietly in industrial or academic screening without publication leave no bibliographic record; our index maps only the *published* antibacterial literature.
- Pre-1966 MEDLINE/OLDMEDLINE indexing gaps and non-English journal omissions are documented explicitly via decade/language coverage tables and supplementary archive searches.

### 60. Sensitivity analyses / robustness checks (`376-134`)
Four descriptive robustness checks are planned:
1. **Global vs. regional sensitivity:** Compare reason distributions under the primary global non-development denominator vs. including region-specific non-development programmes.
2. **Evidence-tier sensitivity:** Compare distributions restricted to `primary_documented` rows vs. including `secondary_reported` rows (reported side by side, never merged).
3. **Abstract-availability sensitivity:** Report Pass-2 retention and Pass-3 yield separately for `has_abstract = true` vs. title-only (`has_abstract = false`) records.
4. **Rule-version & audit sensitivity:** If Pass-1 rules are revised after audit, report before-and-after counts across linked runs (`--follows`) alongside weighted false-exclusion estimates and 95% Wilson intervals from the Pass-1 audit sample.

### 61. Synthesis procedure justification (`376-136`)
Descriptive mapping with strict denominator separation and evidence-tier stratification directly matches the scoping review objective (Q10: publish the historical evidence map independently first). Separating primary-documented reasons from secondary claims and missingness prevents overclaiming and ensures the dataset remains useful even if a subsequent expert-led relevance reassessment never occurs.

### 62. Synthesis data management and sharing (`376-138`)
All synthesis scripts, generated summary tables, PRISMA-ScR checklist, frozen PMID lists, and versioned datasets will be deposited publicly in the GitHub repository (`https://github.com/Tlazolt/skrbls`) and archived with persistent DOIs on OSF/Zenodo. Post-registration protocol changes will be logged in `docs/amendments.md` and submitted as OSF registration updates.

### 63. Miscellaneous synthesis details (`376-140`)
The 18 compounds from the pre-registration pilot (`data/candidates.csv`) are a purposive calibration sample and will never be presented as representative of the wider pre-1980 corpus or its language distribution. They will be rescreened under the registered workflow before entering any formal denominator, and the pilot history will be reported separately in the final manuscript.
