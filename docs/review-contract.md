# Review contract

What any reviewer — human or model — is asked to check on this repository, and
in what order. Without a contract, every reviewer returns generic code-review
noise about type hints. This project's failures are specific, and they are
failures of evidence handling, not of style.

Reviewers answer these in order and say **pass**, **fail**, or **can't tell**
for each. "Can't tell" is a real answer and is more useful than a guess.

## 1. Fabrication

The one that matters most. For every row added or changed in
`data/candidates.csv`:

- Does every `source` identifier resolve to a real record? A plausible-looking
  PMID or DOI that does not exist is the worst possible failure here.
- Where both a PMID and a DOI are given, do they name the same publication?
- Does every `evidence_quote` appear verbatim in the source it is attributed to?
- Is any quote longer than 15 words? (`scripts/validate.py` catches the length;
  only a reader catches whether it is real.)
- **Does the quotation actually support the claim beside it?** This is the one
  that matters most and the one a fabrication check cannot see. In the pilot
  every identifier resolved and every quotation was verbatim, and three of four
  still did not fully support their claims: one named a second contributing
  factor the code omitted, one named no limitation at all, and one had a
  `harm_type` the quoted sentence never mentions. `quote_supports` must say what
  each quotation does and does not establish — check that field, not just the
  quote.

## 2. Inference dressed as evidence

- Is any reason at `reason_evidence_tier = primary_documented` without a primary
  source that someone has actually read? Only that tier counts as verified, and
  the validator enforces the supporting evidence; only a reader can confirm the
  source was really read.
- Is any reason supported only by a secondary source, or by what a modern
  derivative programme appears to be fixing, recorded as anything other than
  `secondary_reported` or an uncoded inference in `notes`?
- Does any note state as fact something the cited source only implies?
- **Has a search that found nothing been recorded as evidence that nothing
  happened?** `evidence_availability = not_located` is a fact about our search.
  It must never appear as `development_status = never_exploited`, which asserts
  that no programme existed.

## 3. Rule changes that lose data

- Does a change to `data/screen_rules.json` drop a compound already in the
  extraction table? `compound_identity` exists to prevent exactly this, and a new
  compound in `candidates.csv` must have an entry there — CI fails otherwise, in
  both directions.
- Does `scripts/check_protection.py` still pass? It runs the real screen over
  probe records built to be excluded on every other ground. Do not substitute a
  check that merely compares names against a list: the previous one did that,
  never ran the screen, and reported a green build while the screen was
  excluding two of the table's own records.
- Would the change reorder the pass-1 rules so that anything is evaluated before
  protection? Protection runs first, deliberately, including ahead of the
  publication window.
- Does a change tighten pass 1 without the summary counts being reported both
  before and after? The protocol requires both numbers.

## 4. Protocol drift

- Does the change contradict `docs/protocol.md` or `docs/registration.md`?
  Either the change is wrong, or the protocol needs an amendment with a dated
  justification. Silent divergence is the thing to catch.
- Have the inclusion criteria, the window, or the vocabulary moved without the
  deviations section recording it?

## 5. Correctness

- Do `scripts/validate.py`, `scripts/check_protection.py`, `tests/test_parse.py`,
  `tests/test_harvest_integrity.py`, `tests/test_harvest_legacy_repro.py` and
  `tests/test_screen1.py` pass? CI runs these, so a reviewer only needs to look
  if CI is red.
- Does any change to the harvester let a response that is valid but incomplete
  count as progress? Progress is measured by records written, never by the size
  of the batch requested.
- Does any new code path handle the pre-1966 case, where a record has a title
  and MeSH terms and nothing else?

## 6. Overclaiming

- Does any document state a number that has not actually been measured? The
  pass-1 reduction estimate is the standing example: it is an estimate, is
  labelled as one, and must stay labelled until the screen has been run.
- Does any count fail to say which denominator it is over? Review population,
  verified reasons, secondary-reported reasons, revived comparators,
  out-of-window controls and rows pending an eligibility decision are six
  different denominators and are never added together.
- Is `check_protection.py`'s probe count quoted as a recall figure anywhere? It
  measures that protection works. The tracked compounds are protected by name,
  so recall on them is 100% by construction and means nothing about finding
  anything new.

## How to answer

Post one comment per review covering all six, with the file and line for each
finding. Do not open with a summary of what the change does — the author knows.
Lead with anything in sections 1 to 3, since those corrupt the dataset rather
than merely annoying a reader. If everything passes, say so in one line and
stop; a review that invents work to justify itself is worse than silence.

Disagreeing with another reviewer in the thread is useful. Say which specific
claim you think is wrong and why, rather than restating your own view.
