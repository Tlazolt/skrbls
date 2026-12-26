# skrbls

What made a promising idea fall out of use, and does that reason still hold?

This project traces interrupted lines of research across disciplines. A useful outcome can be a documented explanation of why an idea disappeared, evidence that it survived under another name, or a specific question worth testing again.

## Review protocol

1. **Define the unit.** Record the design, use case, historical period, geography and contemporary alternative. Before screening, save the sources to search, exact queries, dates, eligibility rules and stopping rule.
2. **Reconstruct the decision.** Keep separate records for the original result, evidence that work slowed or stopped, and each proposed explanation. Label each claim as contemporary documentation, later account, inference or unknown. A publication gap alone establishes none of these.
3. **Test what changed.** For each obstacle, identify a measurable change and evidence that would contradict it. Compare against today's alternative, which may also have improved.
4. **Look for continuity.** Search later terminology, citations, patents and products. Distinguish the same application from related work. Report the limits of a search with no matches.
5. **Audit the original evidence.** Check the comparator, measurements, conditions, independent confirmation and omitted costs. Keep promotional claims separate from measured results.

Keep every screened record, including exclusions, with a source locator, decision, reason and reviewer. Log changes to the rules with dates and reasons. Have a second reviewer check any proposed reassessment against the sources and record disagreements.

Recommend a new test only when evidence supports a changed obstacle, the search finds no equivalent answer, and the original result is credible. Otherwise report the unresolved question, existing work or persistent barrier. Keep the historical record even when all candidates fail.


## Discovery round 1

Start with [AGENTS.md](AGENTS.md). For current numbers see [DASHBOARD.md](DASHBOARD.md), and for priorities [ROADMAP.md](ROADMAP.md). Round 1 put 100 leads through a shallow pass and none came out Promising: see the [round report](reports/round-01.md), which also ranks the open questions it left, and the [audit](reports/round-01-audit.md). Open work is tracked in the [issues](https://github.com/Tlazolt/skrbls/issues). New leads follow the [inclusion rubric](methodology/inclusion.md), investigations follow the [shallow-pass rubric](methodology/shallow-pass.md), and the [literature-mapping design](methodology/literature-mapping.md) covers searching the whole published record.

Round 2 is being built from records of work stopping. Two pilots have run, on [abandonment wording in full text](reports/phrase-mining-pilot-01.md) and on [terminated NASA programmes](reports/ntrs-terminated-pilot-01.md). Candidates wait in [mining/seeds.csv](mining/seeds.csv) until they pass the inclusion gates.

Browse the [catalog](data/leads.csv) and the earlier [screening rules](methodology/screening.md). The [daylighting proposal](docs/daylighting.md) is background for 002. Apply the same criteria to every lead.

Keep IDs as text. Batch results reach [searches](data/searches.csv), [evidence](data/evidence.csv) and [decisions](data/decisions.csv) through `scripts/import-batch.ps1`. A reviewer who disagrees appends a decision row. Use pipe-separated evidence IDs. Keep one current row per assessed lead in [scores](data/scores.csv).

Run `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/check.ps1` from the repository root to check catalog structure and lead references and print complete scores in descending order. This does not check live URLs or verify claims.
