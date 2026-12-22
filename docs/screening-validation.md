# Screening validation and rule changes

Specified **before** formal screening begins, because the previous protocol said
only that if too many records survive pass 1 the rules will be tightened and the
process rerun. That is a researcher degree of freedom pointed straight at the
outcome: it lets the method be chosen to produce a workload, and the workload
then looks like a finding.

## What is measured

| Measure | How | Reported as |
| --- | --- | --- |
| Pass-1 kept fraction | Count | Both the number and the percentage, per rules version |
| False exclusion rate | Hand-audit of a random sample of excluded records | Point estimate with a 95% interval, per stratum |
| Recall on known positives | The tracked compounds, via `check_protection.py` | Pass/fail, not a percentage — see the warning below |
| Recall on unseen positives | The held-out validation set below | Point estimate with interval |
| Agreement | Two independent screeners on the same sample | Percent agreement and Cohen's kappa |
| Stratum coverage | Kept fraction by decade and by language | Table, with any stratum under 50% of its corpus share flagged |

## How excluded records are audited

A **random sample of 300 excluded records**, drawn with a recorded seed from the
full exclusion log, screened by hand against the inclusion criteria by someone
who did not write the rules. Any record that should have been kept is a false
exclusion.

Stratified so the oldest and the non-English material is actually examined:
60 records from each of pre-1940, 1940–1955, 1956–1965, 1966–1980, and 60 drawn
from the non-English strata regardless of decade. Without stratification a
simple random sample is dominated by post-1966 English records, which are the
easiest cases and the least likely to be wrong.

The false exclusion rate is reported per stratum, because a rate that is
acceptable overall can hide a stratum where the rules fail badly — and the
strata where they are most likely to fail are exactly the ones this review is
about.

**Threshold:** if the false exclusion rate exceeds 5% in any stratum, pass 1 is
not fit for purpose in that stratum and the rules are revised. That is a
pre-specified trigger, not a judgment made after seeing the number.

## The held-out validation set

**Do not evaluate screening performance only on the compounds already known.**
The eighteen tracked compounds are protected by name in `screen_rules.json`, so
pass-1 recall on them is 100% by construction. `check_protection.py` verifies
that the protection works; it measures nothing about the screen's ability to
find anything new, and must never be reported as a recall figure.

So, before screening:

1. Assemble **30 compounds not in the extraction table** that meet the inclusion
   criteria, from Berdy's compendia and from reference lists of reviews written
   inside the non-English literatures.
2. Record them in `data/validation_set.csv` with the PMID of a record that
   should be kept, **and do not add them to `compound_identity`.** They must be
   invisible to the protection rule.
3. Run pass 1. Recall on this set is the honest recall estimate.
4. Report it with its interval, alongside the kept fraction.

Pilot compounds and validation compounds are kept in separate files and never
mixed in a reported figure.

## What permits a rule revision

A rule may be changed only on one of these, and the trigger is recorded in the
run manifest:

1. A false exclusion rate above 5% in any stratum.
2. A recall below 80% on the held-out validation set.
3. A demonstrated defect — a rule firing on something it was not meant to match,
   shown with the records it misfired on.
4. A tracked or validation compound excluded, which is a correctness bug.

**Workload is not on this list.** "Too many records survived" is not evidence
that the rules are wrong. If the kept set is larger than can be read, the
response is to report the number and stage the reading, not to tighten the rules
until the number is comfortable. A kept fraction far above the estimate is a
finding about the corpus and is reported as one.

## How a rule change is reported

Every revision reports **both** sets of counts, before and after, over the same
input, with both rules versions named. The run manifest links the new run to the
one it supersedes via `follows_run`, and neither run's decision log is
overwritten — which is why each run writes its own directory.

The paper reports: the number of rule versions, what changed in each and why,
the kept fraction under each, and the effect on the final candidate set. A
review that reports only its final rules has hidden its degrees of freedom.

## Adjudication

Where two screeners disagree, a third reading decides, and the disagreement is
logged with the reason. Disagreement rates are reported by stratum.

If only one human reviewer is available, the design must change rather than the
standard: see decision memo Q6. The fallback is full dual screening of a 10%
sample by a second reader with kappa reported, plus publishing the complete
decision log so that any reader can audit any decision. A single screener with a
published, reproducible decision log and a measured false exclusion rate is a
defensible design for a scoping review; a single screener with none of those is
not.

## Where AI assistance may and may not be used

| Task | Permitted | Condition |
| --- | --- | --- |
| Pass 1 structural screening | No model is used at all | Deterministic rules file only |
| Pass 2 triage | Yes, as a first pass | Every *exclusion* is human-checked in the audit sample; a model may not exclude unilaterally |
| Pass 3 coding a reason | Yes, as a draft | A human verifies the quotation against the source and the code against the quotation before the tier can reach `primary_documented` |
| Assigning `primary_documented` | **No** | Human-only. This is the project's load-bearing judgment |
| Gate 1 present-day judgment | **No** | Requires subject-matter expertise; see Q8 |
| Translation | Yes | Verified by a second route before supporting a coded reason |

The model and version used, and the date, are recorded for any AI-assisted step,
in the run manifest or in the row's `notes`.
