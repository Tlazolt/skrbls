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
- Does every `evidence_quote` appear verbatim in the source it is attributed to?
- Is any quote longer than 15 words? (`scripts/validate.py` catches the length;
  only a reader catches whether it is real.)

## 2. Inference dressed as evidence

- Is any `why_shelved` code supported only by a secondary source, or by what a
  modern derivative programme appears to be fixing, rather than by a primary
  statement? The protocol forbids coding from those. Rows in that position must
  be `needs full text` with the reasoning in `notes`.
- Does any note state as fact something the cited source only implies?

## 3. Rule changes that lose data

- Does a change to `data/screen_rules.json` drop a compound already in the
  extraction table? `never_exclude_compounds` exists to prevent exactly this,
  and a new compound added to `candidates.csv` should normally be added there
  too.
- Does a change tighten pass 1 without the summary counts being reported both
  before and after? The protocol requires both numbers.

## 4. Protocol drift

- Does the change contradict `docs/protocol.md` or `docs/registration.md`?
  Either the change is wrong, or the protocol needs an amendment with a dated
  justification. Silent divergence is the thing to catch.
- Have the inclusion criteria, the window, or the vocabulary moved without the
  deviations section recording it?

## 5. Correctness

- Do `scripts/validate.py`, `tests/test_parse.py` and `tests/test_screen1.py`
  pass? CI runs these, so a reviewer only needs to look if CI is red.
- Does any new code path handle the pre-1966 case, where a record has a title
  and MeSH terms and nothing else?

## 6. Overclaiming

- Does any document state a number that has not actually been measured? The
  pass-1 reduction estimate is the standing example: it is an estimate, is
  labelled as one, and must stay labelled until the screen has been run.

## How to answer

Post one comment per review covering all six, with the file and line for each
finding. Do not open with a summary of what the change does — the author knows.
Lead with anything in sections 1 to 3, since those corrupt the dataset rather
than merely annoying a reader. If everything passes, say so in one line and
stop; a review that invents work to justify itself is worse than silence.

Disagreeing with another reviewer in the thread is useful. Say which specific
claim you think is wrong and why, rather than restating your own view.
