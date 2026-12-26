# Roadmap

Written 2026-12-26. Current numbers are in [DASHBOARD.md](DASHBOARD.md); the work itself is tracked in the [issues](https://github.com/Tlazolt/skrbls/issues). This page says what matters most and why, so a new session does not have to rebuild that judgment.

## Where the project stands

Round 1 is closed: 100 leads, none Promising, 92 of them disqualified by how they were selected — recognizable "lost technologies" attract other researchers. Round 1 now serves as calibration, not as a source of candidates. Round 2 starts from records of stopping instead, and two pilots (phrase mining, NASA NTRS terminated programmes) have put six seeds at the inclusion gate.

The open question the project has not yet answered about itself: **can the discovery mechanism reliably find a worthwhile candidate at all?** Until that is shown, candidate volume is not the bottleneck.

Since 2026-12-26 the catalog also measures how strong the evidence under each stop cause is ([evidence-tiers.md](methodology/evidence-tiers.md)). The first reading: 58 leads rest on later accounts, and **no cause is verified**. Eight leads have a cause documented in a source from the time and need only a second reader to open one source each — the cheapest unclaimed work in the repository. Rank it where the owner thinks it belongs.

## Priorities, highest first

1. **Develop the two eligible grade B seeds** (S004, S006). They are the only candidates that came from records of stopping and passed second-reader checks. Take them through the inclusion gates and, if they pass, a shallow pass. S005 stays on HOLD until [#3](https://github.com/Tlazolt/skrbls/issues/3) is decided by the owner.
2. **Build the recovery benchmark.** Pick 10-20 technologies that were genuinely abandoned and later revived, restrict the discovery mechanism to material published before each revival, and measure whether it finds them. This is the only way to tell a weak mechanism from weak candidates. No issue yet; open one before starting.
3. **Expand discovery from records of stopping** ([#6](https://github.com/Tlazolt/skrbls/issues/6)): more NTRS queries, more terminated-project archives, revised phrase lists. The NTRS pilot had the better yield per unit read.
4. **Round 1 follow-ups** ([#4](https://github.com/Tlazolt/skrbls/issues/4), [#5](https://github.com/Tlazolt/skrbls/issues/5)): desk studies on the open questions and the named loose ends. Worth doing, but after the above — round 1's selection bias caps what these can return.
5. **Literature mapping decisions** ([#7](https://github.com/Tlazolt/skrbls/issues/7)) wait on the benchmark: no point scaling a mechanism that has not been validated.

## Housekeeping

Issues [#9](https://github.com/Tlazolt/skrbls/issues/9)-[#19](https://github.com/Tlazolt/skrbls/issues/19) cover repository copies, backups, branch layout and ownership. The ones labelled `ready-for-agent` can be picked up any time; the `ready-for-human` ones are owner decisions and block nothing above.

The antibiotics screen stays on its own branch (`screen-scaffold`) with its own docs, by design. Agent work there is historical literature review only: bibliography, provenance, chronology, documented decisions.

## Working rules for agent jobs

- One job, one narrow question, 1-3 candidates, an explicit search budget, structured output through the importer.
- Research jobs do not change scripts or methodology; infrastructure changes are their own jobs.
- Record the exact model identifier in the reviewer field (for example `claude-opus-5-5:batch-15`), not just "claude".
