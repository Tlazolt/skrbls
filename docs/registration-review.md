# Registration review: grade, fixes and rules for the next one

Review of the public registration [10.17605/OSF.IO/5A4NM](https://doi.org/10.17605/OSF.IO/5A4NM),
read in full on OSF on 2027-01-02 UTC, and of this branch at `c95e9b3`.
Written by an AI model (Claude) at the author's request. It is advice, not
independent human review. It changes no protocol, rule or code.

## Grade: B

The registration is candid about the pilot, the single reviewer and what it
cannot show. It loses marks because one search arm carries the review, and
because the form disagrees with the files attached to it in places that change
the counts. **Hold the full PubMed harvest until fixes 1 to 3 are settled.**

| Part | Grade | Why, and the passage it rests on |
| --- | --- | --- |
| Question and eligibility | B- | The question is clear and uses Population, Concept, Context. But "sustained clinical use" is defined two ways (fix 2), and "withdrawn for a reason other than lack of efficacy" selects compounds by the reason the review counts. |
| Search and reproducibility | C+ | The query is exact and reproduces: 187,815 records again on 2027-01-02. But it is the only systematic search, and it is thin where the window begins (fix 1). [JBI](https://jbi-global.atlassian.net/wiki/spaces/MANUAL/pages/355862729/10.2.5+Search+Strategy) starts from at least two databases and recommends peer review of the search. |
| Screening and error checks | B- | The single screener is openly declared as an "explicit departure from JBI dual screening". [JBI](https://jbi-global.atlassian.net/wiki/spaces/MANUAL/pages/355862749/10.2.6+Source+of+evidence+selection) asks for two or more independent reviewers. The audit of exclusions is a real strength. The form misdescribes the pass-1 rules (fix 3). |
| Extraction | B | Verbatim quotes, source tiers and the verification cap are strong. The attached validator rejects coding that the form requires (fix 4). |
| AI tools and who checks them | B- | AI use is disclosed, and a human must check every quotation and code. But "may not unilaterally exclude records at Pass 2 without human audit" leaves open whether a person sees every record, in a pass the form calls a human screen. "Opus 5 family" is not an exact version. |
| Prior work already done | A | "Piloting has taken place and is declared openly": 18 compounds, 0 reasons verified in primary sources. No statement that work had not started contradicts it. |
| Limits | A- | States indexing gaps, missing records and no causal claims. It does not say how little the query reaches before 1946. |
| Open data and code | B | Public code, open logs and CC BY 4.0. But the form cites a moving branch with no commit, and `screen1.py`, `harvest.py`, `amendments.md` and `prior-review-search.md` are cited without being attached. |

Measured against [PRISMA-ScR](https://www.acpjournals.org/doi/10.7326/M18-0850),
the JBI guidance linked above, OSF's
[Generalized Systematic Review template](https://doi.org/10.17605/OSF.IO/F8QD5)
and the 2025 [joint position on AI](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594113/)
from Cochrane, Campbell, JBI and CEE. Letters are this reviewer's judgment; none
of those sources issues grades.

**Form against repo.** Read side by side, the form text matches `docs/osf-v6-submission.md` apart
from trivial wording in the start date. The six attachments are listed on OSF,
but their contents did not display, so remarks on them rest on the repo copies.

## Fixes that matter now

OSF takes changes as an update with a required justification, and
[files cannot be added or removed in an update](https://help.osf.io/article/330-welcome-to-registrations).
So each correction has to go in the form's text, saying that it overrides the
attached file. One update covering 1 to 5 is cleaner than several.

1. **Widen or narrow the search. Before the harvest; OSF update.**
   Only 574 of the 187,815 records date from 1909 to 1945, which is 37 of the
   window's 72 years. [OLDMEDLINE covers 1946 to 1965](https://www.nlm.nih.gov/databases/databases_oldmedline.html),
   which probably explains it. The query also misses 70 of 1,132 records with
   "new antibiotic" in the title, and 144 of 791 naming eleven of the pilot
   compounds in the title. Some of those will be irrelevant, so these are
   warnings and not recall figures. Either add a title-word arm and a second
   source, or say that systematic coverage starts in 1946.
2. **Choose one definition of "sustained clinical use". Before any eligibility
   decision; OSF update.** The form excludes compounds in use "across major
   regulated jurisdictions". `docs/protocol.md` says "at least one jurisdiction".
   A drug used in Europe but never approved in the US is eligible under one and
   excluded under the other. Also state whether counts are of compounds or of
   compound–region–indication programmes, since the form uses both.
3. **Describe pass 1 as it runs. Before pass 1; OSF update.** The form says it
   drops "clearly non-antibacterial classes" and "clinical guidelines/reviews".
   No such rules exist. Beyond the date window, it drops records on clinical wording, assay wording or
   the name of a drug in use. Invented titles run through `decide()` confirm
   it: "Comparison of examplomycin with penicillin" and "Nephropathy following
   examplomycin: a case report" are both excluded. Papers like the second may
   hold the reason a drug was dropped.
4. **Make the codes and the validator agree. Before extraction; OSF update.**
   The form counts `NONE` and `NEVER` as reason codes. `protocol.md` calls them
   legacy labels, and `validate.py` rejects both. The validator also rejects a
   second region for one compound, and there is no value for "single-reader
   extracted". The form says commits trigger DOI and PMID resolution checks;
   a made-up PMID passes.
5. **Set the workload rule. Before pass 2; OSF update.** At 30 seconds each, the
   estimated 20,000 to 40,000 records take 167 to 333 hours. The form allows
   "randomly ordered or decade-stratified" batches without choosing one or
   saying what triggers them. The challenge set also needs "a separate reader",
   whom the project does not have.

Leave for the next registration: a second human screener from the start, a
librarian's review of the search, and attaching every file the form cites.

## Rules for the next registration

Each is a yes or no. **Auto** means a script in this repo could check it.

1. Does every key term have one definition, worded the same in every file? **Auto**, for a listed set of terms.
2. Is eligibility decided without using the outcome being counted? Person.
3. Are there at least two systematic sources, each with its full query, date and count? **Auto** for presence.
4. Was the search tested on known items it was not built from, with misses reported by decade? **Auto** once the list exists.
5. Does the form's account of each automated rule match what the code does on example records? **Auto**, as test cases.
6. Does the validator accept a correct example of every code and status the form names, and reject a wrong one? **Auto**.
7. Does each step name who does it and who checks it, with nobody listed who is not available? Person.
8. Does each AI step give the exact model, date, purpose and known limits, and say whether a person sees every record? **Auto** for the fields.
9. Is there a number that triggers each fallback, such as too many records or a failed audit? Person.
10. Is every cited file attached, and the code pinned to a commit? **Auto**.

## Task list for an agent picking this up cold

Work from `screen-scaffold`, not `main`. `AGENTS.md` on `main` tells agents to
stay out of antimicrobials, and issue #17 asks whether this branch stays public,
so ask the author before moving any of this to `main`. Do not run the harvest or
pass 1. Date every protocol change in `docs/amendments.md` under post-registration
deviations. Tasks marked **Author** need a decision or an OSF login: prepare the
text, then stop.

| # | Task | Files | Done when |
| --- | --- | --- | --- |
| 1 | **Author:** choose between a wider search and a 1946 start | `docs/decision-memo.md` | The choice and its date are recorded |
| 2 | Put that choice into the query and sources, and log the counts above as pre-harvest checks | `docs/protocol.md`, `docs/prior-review-search.md`, `scripts/harvest.py` if the query changes | Each source has a query, date and count; harvest tests pass |
| 3 | **Author:** choose the "sustained clinical use" definition, the counting unit, and whether withdrawal for inefficacy stays excluded | `docs/decision-memo.md` | One sentence for each is recorded |
| 4 | Apply task 3 everywhere | `docs/protocol.md`, `docs/registration.md`, `data/evidence_states.csv` | A search for "jurisdiction" finds no conflicting definition |
| 5 | **Author:** keep the pass-1 rules and correct the description, or change the rules | `docs/decision-memo.md` | The choice is recorded |
| 6 | Apply task 5, adding the example titles from fix 3 as tests | `docs/protocol.md`, `tests/test_screen1.py`, and `data/screen_rules.json` with a new version if rules change | Tests state the intended result for each title and pass |
| 7 | Settle `NONE` and `NEVER`, add a single-reader status, and key rows by compound, region and indication | `data/reason_codes.csv`, `data/evidence_states.csv`, `data/candidates.csv`, `scripts/validate.py`, `tests/test_evidence.py` | One valid and one invalid example of each passes or fails as intended |
| 8 | Correct the claim about automatic DOI and PMID checks, or build the check | `docs/protocol.md`, or `scripts/` and `.github/workflows/checks.yml` | The text matches what CI runs |
| 9 | **Author:** set the pass-2 capacity number and batch order, and who assembles the challenge set | `docs/screening-validation.md` | A number, one order and a named role are written down |
| 10 | State that a person decides every pass-2 record, or what share is audited, and start a log of AI use | `docs/protocol.md`, new `docs/ai-use-log.md` | The log has model, version, date, purpose and checker for work so far |
| 11 | Draft one OSF update covering tasks 1 to 10, naming the attached files it overrides and the commit it describes | new `docs/osf-update-1.md` | Each changed form field has new text and a reason |
| 12 | **Author:** submit the update on OSF, then allow the harvest | OSF, then `docs/amendments.md` | The update is public and its date is logged |
| 13 | Turn the **Auto** rules above into a checklist script | new `scripts/check_registration.py` and a test | It fails on a planted mismatch and passes on the corrected files |

## Queries behind fix 1

Run on PubMed on 2027-01-02 UTC. Counts only; no record was screened.
`PA` stands for `"anti-bacterial agents"[Pharmacological Action]`.

| Query | Count |
| --- | ---: |
| `PA AND 1909:1980[dp]` | 187,815 |
| `1909:1945[dp] AND PA` | 574 |
| `"new antibiotic"[Title] AND 1909:1980[dp]` | 1,132 |
| the same, `NOT PA` | 70 |
| title names siomycin, negamycin, actinorhodin, heliomycin or resistomycin, thiostrepton, pleuromutilin, streptothricin, gramicidin S, nitroxoline, clioquinol or viomycin, `AND 1909:1980[dp]` | 791 |
| the same, `NOT PA` | 144 |

Coverage of individual drugs from before 1946 was not measured.
