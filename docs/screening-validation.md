# Pass 1 validation

## What the checks establish

Protection probes test routing for listed spellings. They cannot estimate recall.
Report the kept fraction by version, decade, language and abstract availability.
A low kept fraction warrants inspection. It does not establish bias by itself.

## Audit of excluded records

Measure the proportion of exclusions that should have been retained. Its
denominator is excluded records, not all eligible records. A small proportion
can still conceal many missed positives in a rare-outcome review.

Before examining results freeze the run ID and sort exclusions by PMID.
Use a recorded random seed and sample without replacement. First allocate
any record with a non-English language to a single group. Partition the
remaining known-English records by year (before 1940, 1940–55, 1956–65,
1966–80). Separately enumerate missing language, unknown dates and dates
outside the window. Audit exceptions separately and exclude no group silently.
Use up to 60 per main group, census smaller groups, and report actual sizes.
Do not pool unweighted. For an overall estimate use each group's exclusion
count as its weight and include exception groups or limit the estimand.

The 300 main records are a workload convention. If the true error proportion
is 5%, 60 independent draws give about a 95.4% chance of detecting at least
one error (1 − 0.95^60). With zero observed, the exact one-sided 95% upper
limit is 4.87% for one group. With 3/60 the two-sided Wilson interval is
1.7–13.7%. No simultaneous guarantee follows. Report counts and 95% Wilson
intervals, and report census results directly. The earlier 5% cutoff had no
empirical justification. Feasibility remains unknown.

## Independent challenge set

Before applying the frozen rules, a separate reader samples up to 30 eligible
compound–record pairs from a recorded frame, one prespecified PMID each.
Mix independent archive or catalogue sources with the compendia and review
lists, log duplicates, selection seed, era, language and unavailable PMIDs.
Separate failures of retrieval from exclusions by the screen. Check for
pilot names, synonyms, watchlist and incidental protected matches. Report
contamination separately. Never insert these examples into the protection list.

Thirty is a feasibility convention. Even 24/30 retained gives a 95% Wilson
interval of 62.7–90.5%. Report descriptive retention on this set, without
an 80% pass mark or inference to the corpus. The interval illustrates sampling
uncertainty only. Shared source lists can bias coverage even with random draws.

## Decisions and people

Any confirmed miss triggers review of the affected group before relying on
its counts. Record the discrepancy, decision and justification. Repair a
demonstrated rule defect or route the group to human review. If neither is
possible, label the group unresolved and report coverage limits. Workload
alone never justifies tightening. Keep both runs, link them with --follows,
and publish counts, rule differences and the change in eligible records.
Use fresh examples after tuning. Never describe reused examples as held out.

JBI calls for independent dual selection at both stages. Reconcile by discussion
and refer unresolved differences to an agreed adjudicator. Report agreement
and kappa only on genuinely paired ratings. A second person reviewing 10%
is a limited audit. With one person, delayed blinded repeat screening estimates
within-reader consistency only. Declare any departure and do not claim independent
validation. Confirm staffing before registration. AI may organize records and
flag discrepancies. Humans own eligibility, quotations and reason assignments.

[Calculator definitions and formulas](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)
