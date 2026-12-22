# Decision memo for Duncan

Ten questions that need the principal researcher, not more code. Each has a
recommendation, the reasoning, the trade-off, and what it does to the registered
protocol. **None of these has been decided for you.** Where the repository had to
behave one way or another in the meantime, it takes the conservative option and
says so.

The three that block registration are **Q2, Q6 and Q9**. The rest can be settled
in parallel.

---

## Q1. Is the primary objective historical mapping, contemporary reassessment, or two linked questions with separate evidence standards?

**Recommendation: two linked questions with separate evidence standards, both
registered, and reported so that the first stands without the second.**

The two halves are not equally answerable by this team. "What reason is recorded
for stopping" is a literature question: hard, slow, but tractable with the
method here. "Does that reason still hold in 2026" is a judgment about current
pharmacology, resistance patterns, formulation science and regulatory practice.
The pilot shows the asymmetry plainly — the historical side produced eighteen
rows with real citations, and the present-day side produced a
`blocker_still_holds` column that reads `unknown` on fifteen of them.

**Trade-off.** Registering both is more to answer to, and gate 1 judgments will
be the thinnest part of the review. Registering only the historical half is
cleaner and less interesting, and loses the thing that makes the project worth
doing — the question nobody has asked systematically.

**Consequence for the protocol.** The objectives section separates them
explicitly, with different evidence standards: the historical reason needs a
primary source; the present-day judgment needs a named subject-matter adviser
(Q8). The synthesis plan reports the evidence map complete on its own, with the
gate-1 assessment as a clearly-labelled second layer.

---

## Q2. Worldwide abandonment, regional abandonment, or both? **(blocks registration)**

**Recommendation: both, with region as a field rather than a filter — and the
primary analysis run on global non-development.**

This is the most consequential question in the project and the pilot cannot
avoid it. Fusidic acid was never approved in the United States and is used
elsewhere. Nitroxoline is used for urinary infection in parts of Europe.
Cycloserine is in second-line tuberculosis use. Pristinamycin has French
derivatives. A single global verdict on any of them would be false, and a purely
regional frame makes the central claim — that compounds were lost to the world —
unstatable.

**Trade-off.** "Both" roughly doubles the extraction burden on any row with a
split history, and raises the real risk of a review that never finishes. A
global-only frame is cheaper and would exclude several of the most interesting
rows. A regional frame is more accurate and much weaker as a finding.

**Consequence for the protocol.** The unit becomes the compound–region–indication
programme, which the protocol now states. One row remains
`pending_eligibility_decision` until you answer: **cycloserine**, which is in
continuous second-line use and would be excluded under a global frame but is
exactly the kind of neurotoxicity-limited compound the review is about. It is in
no denominator until you decide.

---

## Q3. Should revived compounds be in the main analysis or a separate comparison group?

**Recommendation: a separate comparison group, as now — and name them the
validation set, because that is what they are.**

Colistin and pleuromutilin are the project's evidence that the premise is true:
compounds really do get shelved for reasons that stop applying. That argument is
circular if they also sit in the population whose size the review is estimating.

They are also the only rows where the *answer* is known, which makes them the
natural test of the method. If the method cannot recover the colistin story from
the literature, it will not recover an unknown one.

**Trade-off.** It shrinks the headline population, and a reader may ask why the
clearest cases are excluded. The answer is in the method section and is a
strength, not a weakness.

**Consequence for the protocol.** `record_class = revived_comparator` on
colistin and pleuromutilin, reported separately and in no prevalence
denominator. Worth adding to `docs/screening-validation.md`: run the full
extraction procedure blind on colistin and check whether it reproduces the known
reason.

---

## Q4. Require explicit primary historical evidence for every verified reason, keeping secondary evidence in a separate descriptive category?

**Recommendation: yes, and this is already implemented — it is the single most
important change in this revision.**

Your protocol already said this. The table did not do it: all three "verified"
reasons rested on review articles, so the honest verified count was zero, not
three. That gap is how a scoping review becomes a story, and it had already
produced one factual error — a note asserting that the streptothricin review does
not state the historical reason, when its full text describes the nephrotoxicity
and the Merck trial in detail.

Secondary evidence is kept, because discarding it would throw away the best
pointers into the primary record. It is simply counted separately.

**Trade-off.** The verified count goes to zero and stays low for a long time.
That is uncomfortable to look at and is the correct number. A review that
reports "0 of 14 verified, 5 reported by secondary sources, 9 unresolved" is
publishable and honest; one that reports three verified reasons it cannot
support is neither.

**Consequence for the protocol.** `reason_evidence_tier` with four values, only
`primary_documented` counting as verified, enforced by the validator — which
rejects the tier unless a primary source has actually been examined. A row
cannot be screened `in` on a lesser tier.

---

## Q5. Should the language-barrier hypothesis be a prespecified secondary question or a separate follow-up study?

**Recommendation: a prespecified secondary question, stated as a hypothesis, with
a prespecified test — not a follow-up study.**

It is the most interesting thing in the project and it needs the same corpus, so
splitting it off means harvesting twice. But it is also the project's biggest
temptation. Half the pilot is Russian, Japanese or French, and the pilot was
chosen *partly because* those cases looked interesting — so its language
distribution is an artefact of selection, not a result.

The test that would actually support it: among compounds with a located
historical reason, is a documented language barrier more common where the primary
literature is non-English? That needs the screened corpus and a count of rows at
`language_barrier_documented = yes`, which is currently **zero**.

**Trade-off.** Prespecifying it invites reporting a null result, which is less
satisfying than the narrative. Keeping it informal invites exactly the inference
the protocol forbids.

**Consequence for the protocol.** Secondary question 3, labelled a hypothesis,
with the `LANG` code requiring a source that states language was a barrier, and
five separate language fields so that "published in Russian" can never
substitute for "language was the obstacle".

---

## Q6. Who is the independent human reviewer, and what is the defensible design if there is no second? **(blocks registration)**

**Recommendation: name a second reader for a 10% sample if you possibly can. If
you cannot, register single-reviewer screening openly, with the fallback below —
and do not imply a dual process that does not exist.**

The form asks for the number of independent human reviewers. The honest answer
today is one. That is not fatal for a scoping review, but it has to be declared
and compensated for, not glossed.

A realistic ask: a fellow student, a librarian, or a supervisor, for a few hours
on a 300-record sample. That is enough for a kappa and a false exclusion rate,
which is most of the methodological benefit.

**Fallback if no second reader exists:**
1. Dual screening of a 10% random sample by a second reader of any background,
   with percent agreement and Cohen's kappa reported.
2. The complete decision log published, so any reader can audit any decision.
3. The stratified false exclusion audit in `docs/screening-validation.md`,
   reported per stratum.
4. A plain statement in the limitations that screening was single-reviewer.

**Trade-off.** Single-reviewer screening will be raised by any reviewer of the
final paper. A published, reproducible decision log and a measured false
exclusion rate is a real answer; "a second reviewer was unavailable" on its own
is not.

**Consequence for the protocol.** The reviewer-roles table currently reads "not
yet identified" in three rows. It must carry real names, or the fallback, before
submission.

---

## Q7. What work has actually been performed so far?

**This one is yours to confirm, not mine to answer.** Here is what the repository
evidences, as of 2026-12-22. Correct anything that is wrong, and add anything
done outside the repo — that matters for the registration's status section.

| Work | Evidence | Status |
| --- | --- | --- |
| PubMed counts for the corpus | 187,815 / 13,118 Russian / 4,448 Japanese, queried 2026-12-21 | Done |
| Pilot selection of 18 compounds | `data/candidates.csv` | Done, purposive, not from a systematic search |
| AI-assisted extraction of those rows | 4 quotations, 11 identifiers | Done, none human-verified against a primary source |
| Citation audit | `docs/citation-audit.md`, 2026-12-22 | Done; all identifiers resolve, zero reasons verified |
| Screening rules piloted | Real Soviet albomycin records | Done |
| Prior-review search | `docs/prior-review-search.md`, 376 records | Run, **not screened** |
| Corpus harvest | — | **Not started** |
| Pass 1 on the corpus | — | **Not started** |
| Validation set | — | **Not assembled** |
| OSF registration | — | **Not submitted, no DOI** |

The thing to be most careful about: **no human has read a primary source and
confirmed a shelving reason.** If that is wrong — if you have read any of these
papers yourself — say so, because it changes the verified count.

---

## Q8. How much human verification and subject-matter expertise before conclusions about present-day relevance?

**Recommendation: no present-day relevance claim about any specific compound
without a named subject-matter adviser signing off on it. Publish the historical
map without waiting for one.**

Gate 1 asks whether a historical blocker still applies. Answering that for a
nephrotoxic compound means knowing current renal dosing practice, what lipid and
inhaled formulations can now do, how the comparator landscape has moved, and what
a regulator would require. Getting it wrong in the optimistic direction is the
most damaging error this project can make: it would send someone into a lab after
a compound that was correctly abandoned.

The asymmetry is worth stating plainly. A missed opportunity costs nothing
visible. A false positive costs someone months of work, and costs the project its
credibility for the next finding.

**Minimum before any specific claim:** a clinician or antimicrobial chemist reads
the row, the primary source and the harm data, and signs off in writing.
Recorded per row.

**What needs no adviser:** the historical map, the counts, the evidence states,
the language description, and the observation that a compound has had no activity
since a given date. That is a publishable contribution on its own.

**Consequence for the protocol.** Gate 1 is marked human-only and outside the
project's current competence; `blocker_still_holds` stays `unknown` rather than
being filled in by inference.

---

## Q9. Are the funding, competing interests, authorship and institutional affiliation statements accurate? **(blocks registration)**

**This cannot be answered for you, and the previous draft should not have tried.**

It asserted "No funding. No conflicts of interest to declare." as settled fact.
That may well be right, but it is a personal legal declaration and nobody else
can make it. Confirm in your own words:

- **Funding** — including any studentship, bursary, departmental support or
  institutional subscription used for this work. Software and database access
  provided by an institution is worth mentioning even if it is not a grant.
- **Competing interests** — financial and non-financial, including anything that
  would benefit from a particular compound being promising.
- **Authorship** — who qualifies, in what order, and whether AI assistance is
  disclosed as a method (it must be, and the registration now does).
- **Institutional affiliation** — and whether this needs ethics review or
  supervisory sign-off. A literature review usually does not, but an
  undergraduate project registering publicly under an institution's name often
  needs someone to know about it.

**Consequence for the protocol.** Those fields stay marked "to be confirmed"
until you write them. Do not submit with them as drafted.

---

## Q10. Would it be stronger to publish the historical evidence map independently of any later assessment of present-day relevance?

**Recommendation: yes. Publish the map first. This is my strongest
recommendation in this memo.**

The reasons line up almost completely:

1. **It is the part you can actually finish.** The map needs literature work and
   care. The relevance assessment needs expertise you do not yet have.
2. **It is the part nobody else has done.** A complete, citable index of the
   pre-1980 antibacterial literature with coded reasons is a contribution even
   if no compound is ever re-tested. `docs/scope.md` already recognises this:
   stage 1 is worth doing even if stages 2 and 3 never happen.
3. **It is the part that survives being wrong.** If a gate-1 judgment is
   mistaken, a published map is still correct. If they ship together, one bad
   relevance call discredits the whole dataset.
4. **It removes the strongest incentive to overclaim.** A paper that must end
   with promising candidates will find some. A paper that ends with an evidence
   map does not need any.
5. **It makes the negative findings publishable**, which the project is
   committed to and which is hard to do inside a paper whose frame is discovery.

**Trade-off.** Two papers rather than one, and the first is less exciting —
mapping is less compelling than "here are three antibiotics we should look at
again". It also risks someone else doing the interesting half using your map.
That is a normal scientific risk and a sign the map was worth publishing.

**Consequence for the protocol.** Register the map as the primary objective with
the relevance assessment as a secondary, explicitly staged, objective. Deposit
the index with its own DOI as soon as it exists, as `docs/scope.md` plans.

---

## Summary

| # | Question | Recommendation | Blocks registration |
| --- | --- | --- | --- |
| 1 | One objective or two | Two, separate evidence standards | No |
| 2 | Global or regional | Both; region a field; global primary | **Yes** |
| 3 | Revived compounds | Separate group, used as validation | No |
| 4 | Primary evidence required | Yes — already implemented | No |
| 5 | Language hypothesis | Prespecified secondary question | No |
| 6 | Independent reviewer | Name one, or register the fallback openly | **Yes** |
| 7 | Work performed to date | Confirm the table above | No |
| 8 | Expertise before relevance claims | Named adviser per compound; map needs none | No |
| 9 | Funding, interests, authorship | Yours to confirm | **Yes** |
| 10 | Publish the map separately | Yes — strongest recommendation here | No |
