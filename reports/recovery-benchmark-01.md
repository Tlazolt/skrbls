# Recovery benchmark 1: channel B on NASA programmes · 2026-12-28

First answer to the question in [ROADMAP.md](../ROADMAP.md): can the discovery mechanism find work that was dropped and later revived? Tracked in [#26](https://github.com/Tlazolt/skrbls/issues/26).

## Result

**Searching abstracts for words about stopping finds few of the known cases.** Restricted to records from before each revival, the channel's 21 phrases surfaced the stop of 2 out of 15 revived NASA programmes. Two more returned a record about a related effort that ended. The other 11 returned nothing useful.

**Better wording would not fix it.** A much wider stop vocabulary raised the count from 2 to 3. Searching full text with the same phrases added two passing mentions and no clear case.

**A fall in publications works better on this set.** It flagged 9 of the 15 revived topics and 1 of 15 topics that never stopped. The two programmes the phrases found are not among those 9, so the two signals together reach 11 of 15.

This is a small test on one archive, with topics picked from memory. It supports trying the publication signal next. It does not show that the signal can find an unknown case, because here the topics were already named.

## Method

- **Controls:** 15 NASA topics that stopped and came back, and 15 that never stopped ([controls.csv](../mining/benchmark/controls.csv)). Each has a freeze year, and only records dated before it count.
- **Phrase test:** pilot 1 kept every match for every query, so filtering its 337 records by year replays the channel ([replay-ntrs.ps1](../mining/benchmark/replay-ntrs.ps1)). A topic match was read and graded by hand.
- **Wider wording:** the same script fetches the records on each topic and looks for any wording of a stop in the abstracts.
- **Full text:** up to 15 texts per revived topic, from one year before the stop to eight years after, searched for the 21 phrases ([fulltext-ntrs.ps1](../mining/benchmark/fulltext-ntrs.ps1)). 183 texts were read by script and every passage by the reader.
- **Publication fall:** a topic is flagged when its share of NTRS records in the last five years before the freeze is under a quarter of its highest earlier five-year share, and that peak has at least 10 records ([collapse-ntrs.ps1](../mining/benchmark/collapse-ntrs.ps1)).

## Results by topic

| | Topic | Freeze | Phrases in abstracts | Fall in output | Last share / peak share |
|---|---|---:|---|---|---:|
| R01 | Nuclear thermal rockets | 1989 | no (a 1950s side study) | **yes** | 0.01 |
| R02 | Propfan / open rotor | 2008 | no | **yes** | 0.02 |
| R03 | Solar sail | 1998 | no | **yes** | 0.09 |
| R04 | Inflatable crew habitat | 2010 | **yes** | no | 1.19 |
| R05 | HL-20 crew vehicle | 2005 | no | **yes** | 0.06 |
| R06 | Aerospike engine | 1995 | related effort | no (peak too small) | 0.23 |
| R07 | Small space fission power | 2011 | no (a different mission) | **yes** | 0.07 |
| R08 | Supersonic civil transport | 2006 | no | **yes** | 0.23 |
| R09 | Laminar flow control | 1976 | no | no (peak too small) | n/a |
| R10 | Inflatable entry decelerator | 2000 | no | no | 0.33 |
| R11 | Tilt-wing V/STOL | 2010 | no | **yes** | 0.02 |
| R12 | Mars propellant from local resources | 2012 | no | **yes** | 0.08 |
| R13 | Lifting body entry vehicles | 1990 | no | no | 0.30 |
| R14 | Dynamic radioisotope power | 2016 | **yes** | no | 1.02 |
| R15 | Hydrogen-fuelled aircraft | 2000 | related effort | **yes** | 0.00 |

Among the 15 continuous topics, only solar cells was flagged (0.19). The phrases returned 10 records on them. One describes a real programme end, a solar-cell processing machine not built "because of program termination". The rest are ended tests, flights and experiments, or a single missing measurement.

## Why the phrases miss

Reports are written while the work is funded, so they seldom say it will end. When a stop is stated, it is usually in a later paper by people who went back to the subject. The clearest statements for propfans, Mars propellant and laminar flow control, found while sourcing the dates, all come from accounts written after the revival. A search frozen before the revival cannot see them.

This also explains the two hits. Both programmes were cancelled in or after 2000, and the same team was still publishing a few years later.

## What to do with it

1. Keep the phrase channels as a source of single well-documented stops. Do not expect coverage, and do not read a miss as evidence that nothing stopped.
2. Do not spend more effort on the wording of the NTRS queries.
3. Test the publication signal without naming topics first: take NTRS subject terms, rank them by their fall in output, and count how many of the 15 topics appear near the top. That is the test that matters, because it includes all the ordinary reasons a topic fades.
4. Until that passes, hold the large literature-mapping build ([#7](https://github.com/Tlazolt/skrbls/issues/7)).

## Limits

- **Dates are only partly sourced.** [control-dates.csv](../mining/benchmark/control-dates.csv) gives the passage opened for each stop and revival, or says none was. Five topics have neither. Freeze years come from memory unless listed there, and moving one changes that topic's result.
- **Topics were chosen by one reader** who had seen pilot 1's report, which names NERVA, TransHab and ASRG. That can only flatter the phrase result.
- **The publication rule was fixed before its first run.** After that run, ten continuous topics were added, chosen before their counts were seen, and a script error was corrected that had left R15 unflagged although it met the rule. The patterns for two continuous topics were also corrected; this affects only the phrase test.
- **The threshold matters.** At 0.35 instead of 0.25 the signal flags 11 of 15 revived topics and 5 of 15 continuous ones.
- **NTRS coverage changes over time.** Shares correct for its overall size, not for which centres or document types were added when.
- **No controls were rightly abandoned ideas.** The benchmark cannot say whether either signal tells those from premature stops.
- **Channel A was not tested.** It needs the OpenAlex key and its daily allowance.
- One reader, no second check.
