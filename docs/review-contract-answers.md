> Historical self-assessment at 1063647. Superseded by [independent findings](independent-review.md), including the PubMed cap, evidence totals and test failures.

# Review-contract answers

A fresh pass through `docs/review-contract.md` against this revision, answered in
order, each marked **pass**, **fail**, or **can't tell**. Answered on the state
of the branch after the five revision commits, not on the reviewed commit.

Self-assessment by the author of the changes, which is worth discounting
accordingly. Where an answer rests on something only an independent reader can
check, it says **can't tell** rather than guessing.

---

## 1. Fabrication — **pass**, with one **can't tell**

- **Does every `source` identifier resolve to a real record?** **Pass.** All
  eleven PMIDs were resolved independently against PubMed on 2026-12-22. Every
  PMID/DOI pair that carries both names the same publication. No fabricated
  identifiers. Recorded row by row in `docs/citation-audit.md`.
- **Does every `evidence_quote` appear verbatim in the source it is attributed
  to?** **Pass.** All four were compared character by character against the
  abstract or full text of the source named in `quote_source`.
- **Is any quote longer than 15 words?** **Pass.** 14, 13, 8 and 7 words. The
  limit is unchanged and the validator still enforces it.
- **Can't tell:** whether a reader checking independently would agree with every
  `quote_supports` judgment. We found three of four quotations supported their
  claims only partly, and recorded what each does and does not establish — but
  those are our judgments about our own rows, and an independent reader may draw
  the lines differently. This is the question most worth a second opinion.

Worth stating plainly: this section passing is **not** reassurance about the
dataset. Everything in it passed on the reviewed commit too, while no reason was
verified and one note asserted the opposite of its source.

---

## 2. Inference dressed as evidence — **pass**

- **Is any `why_shelved` code supported only by a secondary source, or by what a
  modern derivative programme appears to be fixing?** **Pass**, in the sense that
  no such code is now presented as verified. Five rows carry reasons from
  secondary sources, all recorded at `reason_evidence_tier = secondary_reported`
  and excluded from the verified count by the validator. The verified count is
  **zero**. Two rows where a later programme implies a blocker — heliomycin
  (solubility and stability) and siomycin A (solubility) — carry **no code at
  all**, with the inference recorded in `notes` and named as an inference.
- **Rows in that position must be `needs full text` with the reasoning in
  `notes`.** **Pass.** All five are `awaiting_full_text` with the reasoning
  recorded, and the reasoning now says which source states what.
- **Does any note state as fact something the cited source only implies?**
  **Pass now; failed before.** The streptothricin note asserted that the 2024
  review does not state the historical reason; its full text does. Corrected and
  dated. The three rows the review flagged — albomycin, gamma-actinorhodin,
  fusidic acid — have had their unsupported certainty removed.

---

## 3. Rule changes that lose data — **pass**

- **Does a change to `data/screen_rules.json` drop a compound already in the
  extraction table?** **Pass**, and this is now checked properly.
  `never_exclude_compounds` is replaced by `compound_identity`, an explicit
  name-to-terms map validated against the extraction table in both directions,
  and `scripts/check_protection.py` runs the real screen over 252 probe records
  to prove each compound survives.

  The previous answer to this question was wrong. The old check reported a green
  build while the screen was excluding two of the table's own records —
  eremomycin (PMID 2742419) and the 1981 siomycin-A paper (PMID 7287582) — because
  the window was applied before protection and the check never ran the screen.
  Both are now regression cases.
- **A new compound added to `candidates.csv` should normally be added there
  too.** **Pass**, and it is no longer "normally": CI fails if a table row has no
  identity entry, or an identity entry has no row.
- **Does a change tighten pass 1 without the summary counts being reported both
  before and after?** **Pass.** `docs/screening-validation.md` requires both sets
  of counts over the same input with both rules versions named, and each run
  writes its own directory with a `follows_run` link, so neither run's decision
  log can be overwritten. Workload is explicitly not a permitted trigger for a
  rule change.

---

## 4. Protocol drift — **pass**

- **Does the change contradict `docs/protocol.md` or `docs/registration.md`?**
  **Pass.** The direction of travel was the reverse: the code contradicted the
  protocol, and the code was changed to match the promise that a tracked
  compound is never excluded.
- **Have the inclusion criteria, the window, or the vocabulary moved without the
  deviations section recording it?** **Pass.** `docs/amendments.md` is new and
  records all fifteen amendments in this revision with dates, reasons and kinds,
  separating pre-registration revisions from post-registration deviations — of
  which there are none, because nothing is registered.
- The protocol's claim that it was written before extraction started is removed,
  and the chronology now says which decisions the pilot shaped.

---

## 5. Correctness — **pass**

- **Do the checks pass?** **Pass**, all of them, with results in
  `docs/review-response.md`:

  ```
  scripts/validate.py              18 rows, 12 codes, clean; verified reasons: 0
  scripts/check_protection.py      18 compounds, 42 terms, 252 probes
  tests/test_parse.py              2 records, pre-1966 case and error paths
  tests/test_harvest_integrity.py  14 scenarios
  tests/test_harvest_legacy_repro.py  original failure reproduced and refused
  tests/test_screen1.py            14 cases, including 2 regressions
  ```

  Two test files and one check script are new. CI runs all of them.
- **Does any new code path handle the pre-1966 case, where a record has a title
  and MeSH terms and nothing else?** **Pass.** `haystack()` is unchanged and
  still reads title, abstract, journal and MeSH. The change is that the pass-2
  mode is now chosen by the record's own `has_abstract` metadata rather than its
  year, so a pre-1966 record carrying an abstract and a later one carrying none
  are both handled correctly. `test_parse.py` still covers the title-only case
  and now also covers records with no usable PMID, empty result sets, and NCBI
  errors inside valid XML.

---

## 6. Overclaiming — **pass**, with one **can't tell**

- **Does any document state a number that has not actually been measured?**
  **Pass now; failed before, in four places.** "Three verified shelving reasons"
  was zero. "Ten seeded compounds" was eighteen. "Fifteen rows marked needs full
  text" was eleven. "Ten reason codes" was eleven, now twelve. All corrected from
  the data, with `data/reason_codes.csv` named as the authority.
- **The pass-1 reduction estimate must stay labelled.** **Pass.** It is labelled
  an unvalidated estimate everywhere it appears, including a blockquote in
  `docs/scope.md` saying the screen has never been run, and expected workload is
  distinguished from measured results.
- Two further withdrawals: the novelty claim, now qualified pending a screened
  prior-review search, and the claim that the index has been deposited with a
  DOI — it has not been harvested.
- **Can't tell:** whether this revision has introduced overclaiming of its own.
  Specifically, `scripts/check_protection.py` reports "252 probes, all
  protected", which is a real measurement of protection and says nothing about
  the screen's ability to find anything new. We have labelled it that way in
  three places, but the temptation to quote it as a recall figure is exactly the
  kind of thing an author cannot reliably audit in their own work.

---

## Summary

| § | Question | Verdict |
| --- | --- | --- |
| 1 | Fabrication | pass, one can't tell |
| 2 | Inference dressed as evidence | pass |
| 3 | Rule changes that lose data | pass |
| 4 | Protocol drift | pass |
| 5 | Correctness | pass |
| 6 | Overclaiming | pass, one can't tell |

The most useful thing a second reviewer could do is section 1's `quote_supports`
judgments and section 6's can't-tell, because both are places where the author
of the change is the worst available judge.
