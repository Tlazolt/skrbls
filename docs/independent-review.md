# Independent review of PR 1 at 1063647 • 2026-12-22

Request changes before registration. These ratings concern the reviewed commit.
Corrections below describe subsequent branch work. The self-assessments are
historical claims. No formal corpus harvest or registration took place.

## Findings in request order

1. **Accepted — zero verified reasons.** No cited primary source documents a
   specific decision to stop. A primary publication for an observation is not
   necessarily primary evidence for the decision. PMID 2742419 covers isolation
   and characterization, not termination. PMID 29234001 cannot support NEVER.
   No other pilot row meets the full-text and human checks. Register once
   methods are fixed regardless of observed yield. Requiring a positive case
   would select on the outcome and distort the value of negative results.
2. **Partially accepted — quote support.** See [citation audit](citation-audit.md).
   All excerpts match. Distinguish class from compound and the excerpt from
   the rest of the source. Retain the independently located SMON passage as
   secondary support. Keep the negamycin excerpt as a clearly labelled example
   of insufficient evidence. No additional numeric per-source rule is needed
   for this pilot. Audit cumulative quotations before release.
3. **Partially accepted — model.** 29 columns, six controlled fields including
   confidence, 32 vocabulary entries. Distinguish no search from an unsuccessful
   dated search. An identified unread primary document is an evidence state.
   Waiting for full text is a workflow state and can coexist with secondary
   evidence. The 11 waiting rows do not all name a target. Require a retrieval
   target in notes or use in_progress. A pending row needs an owner (Duncan),
   cutoff (before freezing eligibility) and disposition (hold out if unresolved).
   Region-specific use and cessation can coexist. Conflict and access can coexist.
   Resolve by unit and keep disagreements in notes.

   **Simplification proposal, pending Q1/Q2.** Move blocker_still_holds,
   route_around, recent_citations, already_revived and screen_status to a later
   reassessment. Drop subjective reason_confidence and derive
   language_barrier_documented from LANG after establishing how to distinguish
   unknown from no. Replace class_origin and full_text_access with region and
   indication if programme keys are approved. Keep access detail in notes.
   This gives 22 columns. Retain the pilot schema until the unit is decided.
   At 10–20 seconds per field plus five minutes to check the row, allow
   10–15 minutes per row or 50–75 hours for 300, excluding reading, retrieval,
   translation and independent review. Time ten consecutive rows before budgeting.
4. **Partially accepted — harvest.** Original empty-response failure reproduced
   on fb01952 and rejected correctly at 1063647. However, scripts/harvest.py
   lines 324–359 ignored PubMed's specific 10,000-result ceiling, tolerated
   duplicate IDs and silently reduced expected membership. Lines 385–446
   mixed outputs across queries and omitted the sample limit. A digest was
   recorded but never checked. Lines 169–172 rejected BookDocument. Two such
   records occurred in the prior search. Lines 304–312 wrote plain text to a
   temporary .rebuild path for a gzip target. Corrected these cases, final set
   equality, count-only behavior and stale missing reports. New frozen metadata
   requires a new path for older sidecars. Year partitions stop on irreconcilable
   counts or an oversized year. Equal-size changes during collection remain possible.

   With 187,815 synthetic eight-digit IDs, list, set and sorted digest peaked
   at 27.5 MB of traced allocations in about 0.7 seconds here. IDs are about
   2.25 MB in uncompressed JSON. At 1063647 read_index retained decoded lines,
   twice during reconciliation. At 1 KiB per row that is roughly 367 MiB for
   two copies before object overhead. The corrected normal path retains IDs
   only. A local synthetic gzip scan of that size took 0.79 s with about 30 MiB
   process peak RSS. Highly repetitive text, not a real-world time estimate.
   Recovery still retains lines. Linear resume is reasonable on a laptop.

   One retry plus selective reruns is reasonable. Keep partial data and exit
   incomplete. Retry missing IDs later, distinguish withdrawals with independent
   evidence, and publish any exclusions in a dated reconciliation. Never reduce
   the frozen denominator automatically. Archive the ID sidecar with the query
   and timestamp. POST avoids long URLs, does not change request quotas and
   should not rely on shared caching. See [NLM](https://www.nlm.nih.gov/dataguide/eutilities/utilities.html),
   [PubMed limit](https://ncbiinsights.ncbi.nlm.nih.gov/2022/09/13/updated-pubmed-eutilities/)
   and [NCBI request limits](https://ncbiinsights.ncbi.nlm.nih.gov/2017/11/02/new-api-keys-for-the-e-utilities/).
5. **Partially accepted — protection.** Replayed both real PubMed XML records
   with fb01952 and 1063647. 2742419 (1989) and 7287582 (1981) changed from
   out_of_window exclusions to control_out_of_window. The through-1980 preset
   cannot retrieve those records itself. Later evidence needs a separate search.
   Structure and chemistry are discovery signals, not protected identities.
   Bare gramicidin no longer protects. Gramicidin-S failed despite Gramicidin S
   passing. Rules 2.1 add that spelling. On 14 fixtures plus that spelling and
   Gramicidin D, v2.0 kept 10, excluded 6. Version 2.1 kept 11, excluded 5.
   These are fixture counts. No corpus counts exist.

   Siomycin B is attributed to A through the broad siomycin alias. First match
   also hides subsequent mentions. Missing aliases, punctuation, transliteration
   and absent metadata can still cause loss. Treat these as routing hints only.
   All six watchlist names came from the earlier blanket list. No documented
   inclusion rationale was found. Source them or retire them before the formal
   run and compare counts. Keep the inexpensive probes for precedence, broken
   matching, collisions and wrong attribution. They cannot detect omitted aliases
   or confirm identity. Added empty-list rejection and independent spelling tests.
6. **Partially accepted — audit trail.** Separate directories prevent overwrite.
   In scripts/screen1.py:223–322 Git status was sampled after creating new files,
   so the run itself could mark a clean checkout dirty. A sample could be linked
   as baseline or supplied manually as input. Now record revision before writing,
   hash the script, flag dirty/unknown runs as unsuitable for release and reject
   sample baselines. A clean tree alone cannot certify the input. Before release
   reconcile the input against frozen membership. A sample supplied as a raw
   file is still indistinguishable without that check. Rerun dirty work from a
   clean commit. At 80–130 bytes/decision estimate 15–24 MB raw per run or
   75–122 MB for five before Git compression. Commit manifests and small logs.
   Archive larger logs and permitted frozen inputs with checksums. A hash and
   PMID list cannot reconstruct mutable titles, abstracts or indexing.
7. **Partially accepted — validator.** At scripts/validate.py:176–240 a blank
   secondary code, not_located plus never_exploited, or a primary NONE could
   pass. Corrected those, including the protocol contradiction at line 157.
   A primary citation string still cannot prove a human read it, or verify
   gates 2 and 3. Keep zero visible. CI now compares the designated README and
   registration totals to data, leaving historical narratives alone. It does
   not inspect arbitrary prose or the PR body.
8. **Disputed — thresholds as performance guarantees.** The earlier five groups
   overlapped. Any held-out miss triggered revision, making 80% redundant.
   See [revised design](screening-validation.md) for mutually exclusive sampling,
   exact detection probability, intervals, feasibility conventions and next actions.
9. **Partially accepted — practical scope.** Integrity tests, the audit, decision
   log and validation design earn their upkeep. Freeze the two self-assessments
   as history rather than maintaining parallel summaries. Retire them to PR
   history after review. Keep one checklist and fold scope estimates into the
   protocol next time. Do not build further stages until the feasibility check.
10. **Partially accepted — registration.** See [search](prior-review-search.md)
    and [readiness](registration-readiness.md). Public schema checked, no
    signed-in form submission tested. Two OSF results unresolved. No priority claim.
11. **Accepted for counts, disputed for interpretation.** At 1063647 there were
    18 rows, 14 labelled population, 2 comparators, 1 control, 1 pending, 11
    awaiting text, 7 unstarted, 12 codes and 0 verified. Five secondary included
    a comparator, leaving four of fourteen. After withdrawing NEVER there are
    four overall and three of fourteen. Labels do not prove eligibility.
    LANG is dated and justified in amendment 6. Six commits, not five as stated
    in the PR introduction. The amendments describe substantive changes, but
    pass 2 is a plan. Old filenames in historical comparisons do not describe
    active mechanisms. Current claims about full retrieval, guaranteed recall,
    missing DOI and unique coverage needed correction.
12. **Disputed — exactly three blockers.** The memo's broad direction is sound.
    The global sustained-use definition already favors one answer to Q2.
    The validator effectively adopts Q3 and Q4. Registration objectives assume
    Q1 and Q5. The pilot already treats some region-specific rows as eligible.
    The proposed sole-reader fallback still needed a second person. Resolve
    these defaults, Q7 chronology, pilot reuse, programme keys, search coverage,
    reason ranking and reviewer feasibility before registration. Keep Q9 with
    Duncan. Publish the historical map independently. It can report unsuccessful
    searches and uncertainty without requiring current expert adjudication or
    conditioning inclusion on later usefulness.

## Six contract verdicts on 1063647

| Question | Verdict | Basis at reviewed head |
| --- | --- | --- |
| 1 Fabrication and support | Fail on support | candidates.csv:2–4,10,12. IDs and excerpts check out. Scope of evidence does not. No fabrication identified. |
| 2 Inference | Fail | candidates.csv:10,12. Non-use or limitations became never-started assertions. |
| 3 Data loss | Fail | screen1.py:87–137 and screen_rules.json:177. Literal spelling misses despite 252 successful probes. |
| 4 Drift | Fail | protocol.md:39–51,157 and registration.md:271–293. Programme key, NONE and reviewer contradictions. |
| 5 Correctness | Fail | harvest.py:324–446 and test_harvest_integrity.py:215–262. Changed-date test swallowed an exception and accepted five records for three expected. |
| 6 Overclaiming | Fail | scope.md:53–57, registration.md:169–172,230 and screening-validation.md:45–59. Unverified uniqueness, pagination and recall claims. |

## Test record

All six requested entry points passed at 1063647. The legacy test alone could
pass on any exception. It now requires an incomplete-harvest error. Replayed
the final integrity suite against the original 1063647 harvester. Five failures
covered date partitions, book parsing, membership digest, query mixing and stale
missing reports. The final branch passed 17 integrity scenarios, legacy before
and after, two parser fixtures, 14 screening fixtures plus two spelling checks,
sample isolation, five evidence tests, the structural validator and 258 probes.
The revised parser also reconciled the 376 prior-search IDs offline. No
full-corpus performance or live harvester success is inferred.
