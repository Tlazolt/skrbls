# Registration-readiness checklist

As of 2026-12-22. **Not ready to register.** Three items block: Q2, Q6 and Q9 in
`docs/decision-memo.md`.

The categories are the review's. An item sits in the hardest category that
applies to it.

---

## Ready

Settled, internally consistent, and needing nothing further before registration.

- [x] Research question and objectives, with the historical and present-day
      questions separated and given different evidence standards
- [x] Unit of analysis defined — the compound–region–indication development
      programme — and PCC restated to match
- [x] "Sustained clinical use" defined
- [x] Date window defined, and what it applies to (first published report of
      antibacterial activity), with out-of-window evidence about in-window
      compounds explicitly admissible
- [x] Inclusion and exclusion criteria
- [x] Evidence-state vocabulary, distinguishing all six missingness states
- [x] Reason-code vocabulary, 12 codes, versioned, with the file named as the
      authority for the count
- [x] Contributing reasons recordable alongside the principal one
- [x] Verified-reason standard: primary source, examined, enforced by the
      validator
- [x] Denominators named, with every reported count stating which it is over
- [x] Language fields separated into five, with `LANG` gated on documented
      evidence
- [x] Translation verification procedure
- [x] Search strategy, query string, and the date it was run
- [x] NCBI retrieval limits verified against official documentation
      (ESearch 100,000 UIDs, EFetch 10,000 records, both paged with `retstart`)
- [x] Harvest reproducibility: frozen PMID list, resume by identifier, drift
      reported rather than absorbed
- [x] Last-search-update policy
- [x] Deduplication and record linkage, including multiple sources reporting one
      historical event
- [x] Three-pass screening design, with pass 2's mode chosen by record metadata
      rather than publication year
- [x] Pass-1 rules versioned, with protection evaluated before the window
- [x] Per-run audit records that are never overwritten, with manifests carrying
      input and rules checksums, code revision, date, counts and lineage
- [x] Screening validation plan, specified before screening, with pre-specified
      triggers for rule revision and workload excluded as a trigger
- [x] Held-out validation set design, kept separate from the protected pilot
- [x] Handling of inaccessible full texts
- [x] Missing data and unresolved classifications reported as their own
      categories
- [x] Protocol amendment procedure, with pre- and post-registration changes
      separated
- [x] Role and limits of AI assistance, with model and version recording
- [x] Human verification requirement for the verified tier
- [x] Data and code availability
- [x] Redistribution permissions policy for the deposited index
- [x] Known limitations, including the unvalidated kept-fraction estimate and the
      purposive pilot
- [x] Citation audit, reproducible, with the verified count corrected to zero

---

## Requires researcher decision

Cannot be registered until Duncan answers. **Three of these block.**

- [ ] **Q2 — global, regional, or both abandonment. BLOCKS.** Determines
      eligibility, the denominators, and whether cycloserine is in the review at
      all. One row sits at `pending_eligibility_decision` awaiting it.
- [ ] **Q6 — the independent human reviewer. BLOCKS.** The form asks for a
      number; the honest answer today is one. Either name a second reader or
      register the single-reviewer fallback openly. Three rows of the
      reviewer-roles table read "not yet identified".
- [ ] **Q9 — funding, competing interests, authorship, institutional
      affiliation. BLOCKS.** Personal declarations. The previous draft asserted
      "No funding. No conflicts of interest to declare." on the researcher's
      behalf, which it should not have done.
- [ ] Q1 — one objective or two linked questions
- [ ] Q3 — revived compounds in the main analysis or as a comparison group
- [ ] Q5 — language hypothesis as a prespecified secondary question or a
      follow-up study
- [ ] Q7 — confirm the record of work performed to date, especially whether any
      primary source has in fact been read by a human
- [ ] Q10 — whether to publish the historical map independently of the
      present-day assessment
- [ ] Whether the eighteen pilot rows are retained as the review's first
      extracted records or re-extracted from scratch under the new evidence
      states

---

## Requires independent verification

True or false regardless of what we decide, and we could not establish them.

- [ ] **Whether PROSPERO accepts scoping reviews.** Its inclusion-criteria page
      is JavaScript-rendered and could not be read programmatically on
      2026-12-22. Needs a human to open `crd.york.ac.uk/prospero`. Determines
      the venue.
- [ ] **Whether every item on the OSF form is mandatory.** Check in the form.
- [ ] Confirm the exact OSF template name in the interface. The **Generalized
      Systematic Review Registration Form** exists and is described as
      general-purpose, confirmed on OSF 2026-12-22, but the name has changed
      before.
- [ ] Confirm that a public OSF registration receives a DOI.
- [ ] **Screen the 376 prior-review records** (`docs/prior-review-search.md`),
      and search PROSPERO and OSF Registries. Until then the registration makes
      no novelty claim.
- [ ] Complete the PRISMA-ScR checklist item by item and deposit it. Naming the
      guideline is not compliance.
- [ ] Verify NLM's terms for redistributing E-utilities output before depositing
      the index, and restrict the deposit to the fields they permit.
- [ ] Human verification of the five `secondary_reported` rows against primary
      sources, starting with Inamori et al. for streptothricin and the
      Gause Institute review's reference list for heliomycin.
- [ ] Record the DOI `10.7164/antibiotics.34.800` for PMID 7287582 from the
      source, rather than from this audit.
- [ ] Trace the nine weakly-sourced `first_reported` years to primary reports.

---

## Requires external expertise

Outside this project's competence. Needs a named person.

- [ ] **All gate-1 present-day blocker judgments.** Whether a historical
      toxicity, formulation or spectrum problem still disqualifies a compound
      needs current pharmacology, resistance and formulation knowledge. A false
      positive sends someone into a lab after a compound that was correctly
      abandoned. `blocker_still_holds` stays `unknown` until an adviser signs
      off per row.
- [ ] Clioquinol in particular: SMON was severe and well documented, and
      `harm_type` currently asserts it on general knowledge rather than from the
      quoted source.
- [ ] Any claim that a specific compound merits laboratory re-evaluation
- [ ] Reading and coding Russian-language primary sources, if no verified
      translation route is available — albomycin, heliomycin, gramicidin S and
      eremomycin all turn on this
- [ ] Japanese-language primary sources for negamycin and siomycin A
- [ ] Whether the institution requires ethics or supervisory sign-off for a
      publicly registered undergraduate project

---

## Can be completed after registration

Legitimately sequenced after registration, as long as the registration says so.

- [ ] Harvesting the corpus
- [ ] Depositing the index and obtaining its DOI
- [ ] Running pass 1 and reporting the measured kept fraction against the
      estimate
- [ ] Assembling the 30-compound held-out validation set
- [ ] The stratified false-exclusion audit of 300 excluded records
- [ ] Measuring screening accuracy on title-only records
- [ ] Counting German, French and Chinese slices of the corpus
- [ ] Passes 2 and 3
- [ ] Extracting the eleven rows awaiting full text
- [ ] Testing the language hypothesis on the screened corpus
- [ ] Reporting abstract availability by decade from the real index
- [ ] Blind re-extraction of colistin as a method validation (decision memo Q3)

---

## The one-line summary

The methodology is in good order and the software is now honest about what it
does and does not know. What stands between here and registration is not more
code: it is three decisions only the principal researcher can make, two facts
that need a browser, and one person with antimicrobial expertise willing to look
at a gate-1 judgment.
