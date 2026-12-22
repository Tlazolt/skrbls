> Historical self-assessment at 1063647. Superseded by [independent findings](independent-review.md), including the PubMed cap, evidence totals and test failures.

# Response to the independent review

Reviewed commit: `fb019524ca57327ebd77ed25e9273bc96d01f8ad`
Response date: 2026-12-22
Recommendation received: REQUEST CHANGES before merge and before OSF registration

**We agree with the recommendation.** Every finding was independently checked
rather than taken on trust; where we disagree, the disagreement is stated with
evidence. Nothing in this branch has been merged, registered, deposited or
harvested.

Marking: **accepted** — finding confirmed and acted on. **partially accepted** —
confirmed in part, with a stated difference. **disputed** — we think the finding
is wrong, with evidence. **unresolved** — real, and not fixable by us.

Headline: nothing in the reviewed commit was fabricated, and that turned out not
to be the reassuring result it looks like. All eleven identifiers resolve, all
four quotations are verbatim, and **not one shelving reason was verified.** The
three the PR and registration claimed all rested on review articles, which our
own protocol forbids coding from.

---

## 1. Citation integrity — **accepted**

Audited every populated reference independently against PubMed and PMC. Full
record in `docs/citation-audit.md`, with the method and a reproduction recipe.

Confirmed by us:

- All eleven PMIDs resolve to real records. No fabricated identifiers.
- Every PMID/DOI pair that carries both names the same publication.
- All four quotations appear verbatim, at 14, 13, 8 and 7 words, inside the
  15-word limit, which is preserved.

What the audit added beyond the reviewer's finding:

- **Three of the four quotations do not fully support the claim beside them**,
  though all three are genuine. The colistin sentence also names the
  availability of safer antibiotics; the negamycin quote names no limitation at
  all, so it cannot support any code; the clioquinol `harm_type` asserts SMON,
  which the quoted sentence does not mention. A new `quote_supports` field now
  records, for every quotation, what it does and does not establish. This is the
  failure mode a fabrication check cannot see, and it was present in three of
  four rows.
- **One unrecorded identifier.** PMID 7287582 carries DOI
  `10.7164/antibiotics.34.800` in PubMed; the table gave none. Noted rather than
  silently added, so the next pass records it from the source.
- **Dates are weakly sourced throughout.** Nine rows carry a `first_reported`
  year never traced to a primary report, several taken from a modern review's
  account. A `first_reported_source` field now records this per row.

The audit distinguishes all seven states the review asked for: identifier
resolves, pair agrees, quotation verbatim, quotation supports the claim, source
type, primary or secondary **for that specific claim**, and whether full text was
examined. No verification result has been entered that was not performed.

---

## 2. Secondary evidence and historical reasons — **accepted**, with one correction to the review

Confirmed. All three coded reasons rested on secondary sources:

| Row | Source | PubMed publication type |
| --- | --- | --- |
| Colistin, `TOX` | PMID 33627412 | **Review** (Pharmacological Reviews) |
| Nitroxoline, `EFF` | PMID 35907036 | **Scoping Review** |
| Clioquinol, `TOX` | PMID 35907036 | **Scoping Review** |

Also confirmed: nitroxoline and clioquinol were marked `needs full text` while
already carrying reason codes *and* present-day blocker judgments (`no` and
`partly`). Both judgments are now `unknown`, because a gate-1 call on a
secondary-only row is exactly what the protocol reserves for a named adviser.

**The verified count is corrected from three to zero**, in the README, the
registration and the PR description. `reason_evidence_tier` now separates
provisional interpretation from verified extraction, and the validator refuses
`primary_documented` unless a primary source has actually been examined.
Secondary evidence is retained at `secondary_reported` — it is the best pointer
into the primary record — and counted separately, never added to the verified
total.

### Streptothricin — confirmed, and the note was wrong

The reviewer is right. We read the full text of Franck and Crofts (PMID
39843956, PMC11702664) and it **does** state the historical reason. Per PubMed,
the review describes streptothricin-induced nephrotoxicity in the renal cortex
developing around 48 hours after administration, and a Merck human trial in which
all four volunteers lost the ability to urinate
([DOI](https://doi.org/10.1038/s44259-023-00020-5)). It also records agricultural
nourseothricin use and its discontinuation as a separate strand, so more than one
contributing factor is documented.

The note claiming otherwise is corrected and dated in the row. The row is coded
`TOX` at `secondary_reported`, not verified: the review attributes the toxicity
work to Inamori et al., and those primary sources have not been read. The
relevant passage runs well past 15 words, so it is paraphrased in `notes` with
the location cited rather than trimmed — trimming it would change its meaning.

### Single mutually exclusive codes — accepted

`reason_codes` now takes a pipe-separated list, principal reason first.
Colistin carries `TOX|ALT`, because the quoted sentence names both and the single
code was erasing the second. Counts are reported both as principal-reason counts,
which sum to the row count, and as any-mention counts, which do not.

### One correction to the review

The review describes the out-of-window record as a **1987** record. The record
actually cited, PMID 2742419, is from **1989** (*Antibiot Khimioter*
1989;34(5):348-52). The table's `first_reported` said 1987 with no source
attached; a 1987 discovery date is commonly given but we could not trace it to
one. The field now records 1989 — the year of the record in hand — and
`first_reported_source` states the discrepancy. This does not change the
finding: the row is out of window on either date.

---

## 3. Evidence states and missingness — **accepted**

We agree this is the central methodological concern, and all six states were
being conflated. They are now separable, with four independent fields plus a
confidence field:

| State the review named | How it is recorded now |
| --- | --- |
| A. Documented decision, stated reason | `reason_codes` set, tier `primary_documented` |
| B. Documented cessation, no reason | `development_status = stopped_before_sustained_use`, code `NONE`, tier `primary_documented` |
| C. No continuation located in our searches | `evidence_availability = not_located` |
| D. Primary material inaccessible or unread | `primary_identified_not_examined` / `inaccessible` |
| E. Conflicting accounts | `evidence_availability = conflicting` |
| F. Insufficient evidence that cessation occurred | `development_status = undetermined` |

The two rules the review asked for are enforced in `scripts/validate.py`:

- **An unsuccessful search never becomes affirmative evidence.** `not_located`
  is a fact about our search. It cannot be reported as `never_exploited`, which
  asserts that nothing happened.
- **Unresolved rows never enter the verified count.** Only
  `primary_documented` does, and it requires `evidence_availability =
  primary_examined` and `extraction_status = extracted`.

### The three rows flagged for unsupported certainty — all confirmed

- **Line 5, albomycin.** "No English source states why it was dropped" asserted
  something about the world from the absence of a result in our search. Now
  `evidence_availability = not_located`, and the note says explicitly that this
  is a statement about our search, not evidence that no reason exists.
  `development_status` is `undetermined`, because whether clinical use and
  cessation are documented at all is itself unresolved — previously the row
  implied both.
- **Line 12, gamma-actinorhodin.** "Never exploited rather than shelved" was
  stated as settled fact. `NEVER` is now recorded at `secondary_reported`, with
  the note saying the 2017 paper is primary for its own activity data and
  secondary for the historical claim. Its `blocker_still_holds` has also gone
  from `no` to `unknown`: where the reason is `NEVER`, the blocker is
  non-exploitation itself, which has not changed.
- **Line 19, fusidic acid.** "Regulatory, not scientific" was a coded conclusion
  in prose with no source. The row now carries no reason code, and the note
  records that which denominator it enters depends on decision memo Q2.

---

## 4. Harvester data loss and resumability — **accepted**, with a note on the demonstration

Reproduced exactly. Against the reviewed commit, with a mocked ESearch reporting
two records and a syntactically valid empty `PubmedArticleSet`:

```
2 records match
  2/2 (100.0%) · 0 written
done: 0 records
```

checkpoint `done=2, total=2`, exit status 0. A later resume reads that as a
finished harvest and fetches nothing, permanently. Cause confirmed: `done` was
incremented by the requested batch size regardless of what came back.

Progress is now measured by PMIDs actually written. Every item on the list is
handled, each with a test: empty responses, partial responses, NCBI errors
carried inside valid XML, non-XML error pages, records with no usable PMID,
duplicate identifiers, writes interrupted mid-record, checkpoint and output
disagreement (the output wins), corrupt or truncated compressed output, result
sets changing between sessions, and completion with records unaccounted for.
Anything unresolved goes to a `.missing.json` and the run exits non-zero.

**`mindate` joins the resume key** alongside term, db and maxdate.

### The offset problem — accepted, and it needed a redesign rather than a patch

The review asks us to explain and address how changes in result ordering or
membership affect reproducibility. Our answer is that **a numeric offset into a
live history server cannot be made reproducible by any amount of retry logic**,
because the offsets address a set that can change underneath them. So the
harvest now runs in two phases: resolve the query to a frozen PMID list, stored
with the query, the retrieval timestamp and a digest; then fetch those PMIDs
explicitly by identifier. An interrupted run resumes exactly where it stopped
even if PubMed has been reindexed, and `--verify` rechecks a finished index and
reports drift against the live count instead of silently re-harvesting.

### NCBI limits — accepted and verified

Checked against the NLM *Insider's Guide to Accessing NLM Data* on 2026-12-22:
ESearch returns at most **100,000 UIDs** per request and EFetch at most
**10,000 records** per request, both paged with `retstart`. **The planned corpus
of 187,815 records is therefore retrievable in full by the documented route**, so
we do not dispute the feasibility claim — but the documentation guarantees
nothing about stable ordering between sessions, which is the reason for the
redesign above. Batch size is now checked against the 10,000 limit.

### Partial disagreement: what the before/after comparison proves

The review asks us to demonstrate that the tests fail against the old
implementation and pass against the revision. We did, and **the naive version of
that comparison overstates the result.** The old harvester pages by offset; the
new one fetches by identifier. Pointing the new test suite at the old module
makes most scenarios collapse into the empty-response case, so a bare "12 of 12
fail" is true but proves less than it appears to.

So there are two files. `tests/test_harvest_integrity.py` drives the new
protocol (14 scenarios, all passing; 12 fail against the old module, with that
caveat recorded in the file). `tests/test_harvest_legacy_repro.py` mocks the
**old** protocol faithfully — ESearch with `usehistory` returning Count, WebEnv
and QueryKey, then EFetch by `retstart` — and shows the original failure exactly,
beside the revision refusing to report success on the same input. That second
file is the honest demonstration.

No live harvest was performed.

---

## 5. Screening rules and audit preservation — **accepted**

**The policy contradiction is real and the code was wrong.** The protocol
promised a tracked compound is never excluded whatever else the record says; the
window was applied first. Two real records prove it — both excluded as
`out_of_window` by the reviewed commit:

```
PMID 2742419 (1989, eremomycin)   -> exclude / out_of_window
PMID 7287582 (1981, siomycin-A)   -> exclude / out_of_window
```

Both are in the extraction table. Protection now runs first, and both are
regression cases in `tests/test_screen1.py`.

Resolved explicitly, as asked: **keeping a record and counting it are different
decisions.** A protected out-of-window record is kept and marked
`control_out_of_window`, reported separately and entering no review denominator.
`record_class` separates historical eligibility from controls, calibration
examples and rows whose eligibility awaits a decision, so audit history is
preserved without anything being silently absorbed into the review population.

### The CI protection check — accepted, and it was worse than described

Confirmed and demonstrated. The old check reported **PASS (green build)** on the
reviewed commit while the screen was excluding both records above. Two
mechanisms:

1. It never ran the screening code, so an ordering bug was invisible to it by
   construction — and ordering was the exact thing it existed to catch.
2. Substring matching gives false positives in both directions. An invented
   "Totally Made Up Gramicidinoid Compound" satisfies it.

Replaced by `scripts/check_protection.py`, which runs the real screen over
**252 probe records** — every identity term for every tracked compound, in
records built to be excluded on every other ground: reading as clinical reports,
naming in-use comparators, pure methodology, out of window, and missing a year.
Each must be kept **and attributed to the right compound by name**. It also
asserts that an ordinary in-use clinical paper is still excluded, so a pass
cannot come from nothing ever being cut. `never_exclude_compounds` is replaced by
`compound_identity`, an explicit name-to-terms map validated against the
extraction table in both directions.

### Output directory and overwriting — accepted

Confirmed: the default output directory was the gitignored index directory, with
fixed filenames overwritten on every run. **A sample run could overwrite a
complete run's results**, which is now a regression test.

Each run writes a new `data/screen_runs/<run-id>/`, named for its start time, the
rules digest and whether it was a sample, and the script refuses to reuse one.
The manifest records every item the review listed: input identity and checksum,
rules version and checksum, code revision, execution date, counts and exclusion
reasons, the decision log, whether the run was a sample or complete, and a link
to the preceding run. Large and potentially restricted material — the kept and
excluded record bodies — stays in a gitignored `records/` subdirectory; the audit
record itself is tracked.

---

## 6. CSV and validator correctness — **accepted**

Reproduced exactly. With Python's own `csv` reader, `data/reason_codes.csv` line
8 (`PK`) parsed as **5 fields** and line 9 (`EFF`) as **4**, against an expected
3, from unquoted commas in the definitions. The old validator passed because it
read only the `code` field. Both lines are repaired and all rows now parse to
exactly 3 fields, checked in CI for both vocabulary files.

The validator now checks everything on the list: exact expected header and field
count, unexpected extra fields, missing required fields, duplicate codes,
duplicate compound identifiers, invalid evidence-state combinations, verified
reasons without appropriate supporting evidence, inconsistent eligibility and
screening states, and unsupported final gate judgments.

**"Clean" is now defined explicitly**, in the script's own docstring and in its
output. It means the table is well formed and internally consistent. It says
nothing about whether any citation resolves or any quotation is real, and the
output says so in those words, pointing to `docs/citation-audit.md`. The run
prints the record-class, extraction-status and evidence-tier distributions and
states the verified count — which is zero, with the line "Any document claiming
otherwise is wrong."

It earned its keep immediately: on first run it caught two inconsistencies we had
introduced ourselves — pleuromutilin left in the review population while recorded
as revived, and cycloserine recorded as in sustained current use while still
counted as eligible.

---

## 7. Protocol and registration consistency — **accepted**

Every discrepancy confirmed against the data and corrected. The actual
distribution, which differs from the PR's claim:

| Claim in the reviewed commit | Actual |
| --- | --- |
| README: ten seeded compounds | **18 rows** |
| PR and registration: eighteen | 18 — correct |
| PR: fifteen rows `needs full text` | **11 awaiting full text, 7 not started** |
| Registration: ten reason codes | **the file held 11**; now 12 |
| README: two codes added to the original eight | **three** were (`EFF`, `REG`, `NEVER`) |
| Protocol line 3: written before extraction starts | **Not true** |

`data/reason_codes.csv` is named as the authority for the count. The twelfth code
is `LANG`, added in this revision and requiring documented evidence that language
was a historical barrier.

**Chronology.** The protocol's opening claim is removed. `docs/amendments.md` is
a dated development history that separates pre-registration revisions from
post-registration deviations, marks which decisions were pilot-informed and
which were prospective, and states plainly that nothing is registered, so no
post-registration deviation can exist yet. Each of the fifteen amendments in this
revision is listed with its reason and its kind.

**Definitions reconciled**, with which records enter which denominator stated
explicitly in `docs/protocol.md`: never developed, withdrawn after clinical use,
revived following discontinuation, sustained current use, region-specific use,
historical controls and out-of-window controls are now seven values of
`development_status` plus `record_class`, each defined in
`data/evidence_states.csv`.

---

## 8. Research question and eligibility — **accepted**

The research question is preserved. The units were genuinely mixed, and
`docs/protocol.md` now states: **the unit is the compound–region–indication
development programme**, with the row keyed on the compound, the coded reason
describing the programme, region recorded in `development_status`, and the
publication a screening unit only — never an extraction unit.

- **"Sustained clinical use" is defined**: in routine clinical practice for a
  bacterial infection in at least one jurisdiction with a functioning regulator,
  continuously rather than as a recovered last resort. Colistin is therefore not
  in sustained use for this review's purposes, which is why it is a comparator
  rather than an exclusion.
- **Global or regional** is decision memo **Q2** and blocks registration. One row
  (cycloserine) is held at `pending_eligibility_decision` and sits in no
  denominator until it is answered.
- **The date window applies to the first published report of antibacterial
  activity**, not to the discovery, the decision, or the evidence we read. This
  is what licenses out-of-window evidence about in-window compounds, which two
  rows already rely on — the 1981 siomycin-A paper and the 2026 heliomycin review.
  `first_reported_source` records how each year is known.
- **Revived examples are a separate comparison group**, and decision memo Q3
  recommends using them as the method's validation set, since they are the only
  rows whose answer is known.
- **PCC restated.** "Population: bacterial pathogens" described neither what is
  sampled nor what is counted. It is now the development programme.

---

## 9. Language bias and missing abstracts — **accepted**, one part **partially accepted**

The language wall is kept as a hypothesis and labelled one. Stated explicitly:
the eighteen are a purposive pilot, chosen partly *because* they looked like
language cases, so their language distribution estimates nothing about the wider
literature, and no prevalence claim is made before the screened corpus.

Publication in a non-English language is not treated as evidence that language
caused abandonment. The single `language` column became five fields —
publication language, decision-evidence language, language of the source
consulted, full-text accessibility and translation method — plus
`language_barrier_documented`, which alone licenses the new `LANG` code. The
validator refuses `LANG` without it. **No row currently qualifies.**

Translation verification is specified: method recorded per row, verified by a
second route before supporting a coded reason, and uncertainty reported.
Inaccessible full texts and unresolved classifications are reported as their own
categories rather than imputed.

### Partially accepted: the pre-1966 abstract claim

We accept the finding and changed the design, but we want to be precise about
what we did and did not establish. **We did not test the categorical claim
empirically** — doing so needs the harvested corpus, and harvesting is out of
scope for this revision. What we did instead is remove the project's reliance on
it:

- The claim is softened to "generally carry no abstract" in `docs/scope.md`,
  with the thirty Russian-language albomycin records cited as the observation it
  rests on.
- **The processing decision now reads each record's own `has_abstract`
  metadata**, not its year, exactly as the review asks. A date rule would
  mishandle both a pre-1966 record that does carry an abstract and a later one
  that does not.
- Publication year is retained as a separate historical variable, reported by
  decade.
- `scripts/index_stats.py` already reports abstract availability by decade, so
  the actual distribution replaces the assumption as soon as an index exists.

The categorical claim is therefore no longer load-bearing anywhere, which we
think is the right resolution, but it remains untested and we are not claiming
otherwise.

---

## 10. Screening validation and researcher degrees of freedom — **accepted**

The risk is real: "if too many records survive, tighten the rules and rerun" lets
the method be chosen to produce a workload, which then looks like a finding.
`docs/screening-validation.md` is specified before screening and answers each
item the review listed — how performance is evaluated, how excluded records are
independently audited, how false exclusions are estimated, how periods and
languages are represented, what evidence permits a rule revision, how pilot and
validation records are separated, how rule changes and their effects are
reported, and how disagreements are adjudicated.

Two points worth drawing out:

- **Workload is explicitly not a permitted trigger for a rule change.** The four
  permitted triggers are a false exclusion rate above 5% in any stratum, recall
  below 80% on the held-out set, a demonstrated misfiring rule, or a tracked
  compound being excluded. A kept fraction far above the estimate is a finding
  about the corpus, to be reported.
- **Known examples cannot evaluate the screen.** The eighteen tracked compounds
  are protected by name, so recall on them is 100% by construction;
  `check_protection.py` verifies that the protection works and **must never be
  reported as a recall figure.** A held-out validation set of 30 compounds,
  deliberately absent from `compound_identity`, is specified for the honest
  estimate.

The 187,815 → 20,000–40,000 reduction is labelled an unvalidated estimate
wherever it appears, including a blockquote in `docs/scope.md` stating that the
screen has never been run, and expected workload is distinguished from measured
results throughout.

---

## 11. OSF registration readiness — **partially accepted**, two items **unresolved**

Accepted and acted on:

- The registration is rewritten in the **future tense** for planned activities.
- **The claim that the index has been deposited and assigned a DOI is
  withdrawn.** Nothing has been harvested, deposited or assigned a DOI.
- All sixteen items the review asked us to add or clarify are addressed:
  reviewer roles and responsibilities; number of independent human reviewers
  (**one**, declared); role and limits of AI assistance; model and version
  documentation; human verification requirements; conflict resolution; charting
  procedures; deduplication and record linkage; search dates and last-search
  update policy; handling of inaccessible full texts; translation verification;
  missing data and unresolved classifications; multiple sources reporting the
  same historical event; protocol amendment procedures; planned descriptive
  denominators; data sharing and redistribution permissions; and funding and
  competing interest confirmations — the last marked as the researcher's to make.
- **The novelty claim is withdrawn and qualified.** `docs/prior-review-search.md`
  records a dated, reproducible search: PubMed on 2026-12-22 returned **376
  records** matching a broad prior-review query, **none of them screened**, and
  PROSPERO and OSF have not been searched. The registration now says we make no
  claim until that search is screened. The previous "searches found none"
  described a search with no recorded date, database list or query string.
- **Compliance is not claimed from naming the guideline.** The registration
  states that the PRISMA-ScR checklist will be completed item by item and
  deposited, and that this has not yet been done.

**Unresolved — two claims we could not verify, and so no longer assert:**

1. **That PROSPERO does not accept scoping reviews.** PROSPERO's own home page
   describes it as a registry of systematic reviews with health-related
   outcomes, which is suggestive but not the categorical statement the draft
   made. Its inclusion-criteria page is JavaScript-rendered and could not be
   read programmatically on 2026-12-22. The registration now marks this
   unconfirmed and says to check it at `crd.york.ac.uk/prospero` before choosing
   the venue. **Requires a human to open the page.**
2. **That every item on the OSF form is mandatory.** Unverified; the
   registration says so and recommends answering every item regardless. We did
   confirm that the **Generalized Systematic Review Registration Form** exists on
   OSF and is described there as a general-purpose form covering systematic
   reviews, scoping reviews and meta-analyses. The template name should still be
   confirmed in the interface, since it has changed before.

Both are in `docs/registration-readiness.md` under "requires independent
verification".

---

## 12. Questions requiring Duncan's decision — **accepted**

`docs/decision-memo.md` answers all ten with a recommendation, reasoning,
trade-offs and the consequence for the registered protocol. None has been
decided silently; where the repository had to behave one way or the other
meanwhile, it takes the conservative option and records it in the row.

Three block registration: **Q2** (global or regional), **Q6** (independent
reviewer), **Q9** (funding, competing interests, authorship — a personal
declaration the previous draft should not have asserted on your behalf).

The strongest recommendation in the memo is **Q10: publish the historical
evidence map independently of any present-day relevance assessment.** It is the
part that can be finished, the part nobody has done, the part that survives
being wrong, and the part that removes the incentive to overclaim.

---

## 13. Deliverables — **accepted**

| # | Deliverable | Where |
| --- | --- | --- |
| 1 | Finding-by-finding response | this file |
| 2 | Corrections in logical commits on the existing branch | five commits on `screen-scaffold` |
| 3 | Updated tests and actual execution results | `tests/`, results below |
| 4 | Reconciled extraction table and vocabulary with explicit evidence states | `data/candidates.csv`, `data/reason_codes.csv`, `data/evidence_states.csv` |
| 5 | Revised protocol and OSF registration draft | `docs/protocol.md`, `docs/registration.md` |
| 6 | Dated record of pilot work and methodological changes | `docs/amendments.md` |
| 7 | Updated README and accurate project status | `README.md` |
| 8 | Concise decision memo | `docs/decision-memo.md` |
| 9 | Registration-readiness checklist, by category | `docs/registration-readiness.md` |
| 10 | Fresh answers to the six review-contract questions | `docs/review-contract-answers.md` |

### Execution results

```
scripts/validate.py              18 rows, 12 codes, structurally clean; verified reasons: 0
scripts/check_protection.py      18 compounds, 42 terms, 252 probes, all protected
tests/test_parse.py              2 records parsed, pre-1966 case and error paths pass
tests/test_harvest_integrity.py  14 scenarios, all pass (12 fail against the old module)
tests/test_harvest_legacy_repro.py  original failure reproduced; revision refuses it
tests/test_screen1.py            14 cases, all pass, including the two regressions
```

### On scope

We kept to literature review methodology, evidence provenance, research
integrity and software correctness, and did not stray into experimental
procedures or laboratory optimisation. We did not merge, register with OSF,
publish a dataset, or run any live harvest. The branch is `screen-scaffold` and
is ready for your review, not for merge.

### What we changed that the review did not ask for

Two things, both consequences of positions we took in answering it:

- **Clioquinol's `blocker_still_holds` went from `partly` to `unknown`**, and
  **gamma-actinorhodin's from `no` to `unknown`.** Having argued in Q8 that
  gate-1 judgments need a named subject-matter adviser, we could not leave
  present-day blocker judgments sitting on rows with no primary evidence behind
  them. Colistin keeps `no`, because its return to clinical use is an observable
  fact rather than our inference.
- **A `LANG` reason code**, which raises the vocabulary to twelve. It exists to
  give the language hypothesis somewhere legitimate to be recorded, gated on a
  source that states language was a barrier — so that the `language` column can
  never quietly become the finding. No row currently qualifies.
