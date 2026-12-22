## What changed

<!-- One or two lines. Reviewers can read the diff. -->

## Review ask

Reviewers: answer the six questions in `docs/review-contract.md` in order,
marking each pass / fail / can't tell. Lead with anything in sections 1–3 —
fabrication, inference dressed as evidence, and rule changes that lose data.

## Evidence checklist

- [ ] Every new `source` identifier resolves to a real record
- [ ] Every PMID/DOI pair that carries both names the same publication
- [ ] Every `evidence_quote` appears verbatim in its cited source
- [ ] Every `evidence_quote` has a `quote_supports` saying what it does and does not establish
- [ ] No reason is at `primary_documented` without a primary source someone has read
- [ ] Any new compound has a `compound_identity` entry in `data/screen_rules.json`
- [ ] `scripts/check_protection.py` passes, so the new compound survives the real screen
- [ ] No search that found nothing is recorded as evidence that nothing happened
- [ ] Any number stated in the docs has actually been measured, or is labelled an estimate
- [ ] Counts state which denominator they are over
- [ ] Protocol and registration still describe what the code does
- [ ] Any change to the protocol is dated in `docs/amendments.md`
