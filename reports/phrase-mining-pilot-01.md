# Phrase mining pilot 1 · 2026-12-23

First test of channel A in [inclusion.md](../methodology/inclusion.md): find research that stopped by searching full text for the words authors use when work stops.

## Result

The method works as a source of leads but is noisy. Of 60 passages read, 14 describe a substantive line of research stopping. On a first reading most of those 14 have since been taken up by others, and 3 went onto the seed list. None is a lead yet.

## What was run

- **Where:** a GitHub Actions workflow, using the OpenAlex key held in the repository's secrets. Run 51490835611.
- **Scope:** English works with full text, published 1950 to 1999, all fields and types.
- **Phrases:** 38 exact phrases.
- **Sample:** a seeded random sample of up to 20 works per phrase, 715 works in all. Random, so that well-cited work is not favoured.
- **Reading:** the parsed full text of 60 works, taken in turn across phrases, with the 900 characters around the phrase cut out. Four further full texts failed to download.
- **Cost:** up to about 0.72 US dollars of the key's 1 dollar daily allowance (76 search requests and 64 full-text requests at the documented prices).

Raw output is in [mining/runs/2026-12-23](../mining/runs/2026-12-23). The script is [scripts/mine-phrases.ps1](../scripts/mine-phrases.ps1).

## How many works use each phrase

Counts for 1950 to 1999, English, with full text. About 6.15 million works of all languages have full text for that period.

| Phrase | Works |
|---|---:|
| untimely death of | 979 |
| fell into disuse | 943 |
| was not pursued further | 896 |
| program was terminated | 696 |
| for lack of funds | 682 |
| project was abandoned | 493 |
| project was terminated | 468 |
| awaits the development of | 388 |
| no further work was done | 383 |
| must await the development of | 373 |
| due to lack of funding | 366 |
| has been neglected since | 270 |
| work was discontinued | 258 |
| contract was terminated | 255 |
| has not been followed up | 174 |
| project was discontinued | 160 |
| experiments were discontinued | 154 |
| program was cancelled | 140 |
| work was abandoned | 138 |

The other 19 phrases returned fewer than 100 works each. The full list is in `run.json`. The 38 phrases together return about 9,000 works before removing overlaps, which is few enough to read every passage by machine.

## What the 60 passages were

Graded by one reader from the passage alone.

| Kind | Passages | Meaning |
|---|---:|---|
| Research stopped, substantive | 14 | A project, programme or line of inquiry ended, with a reason given |
| Research stopped, minor | 15 | A side experiment or method dropped within a paper, usually for a sound reason |
| Stated limit, no stop | 14 | "Awaits", "beyond present capabilities", "prohibitively expensive". Seven name a limit a later tool might remove |
| Unrelated | 17 | The phrase is about something else: a contract, a town budget, an obituary, a television programme |

**Phrases that earned their place:** "funding was terminated", "project was terminated", "project was discontinued", "work was not continued", "has not been followed up", "never been followed up".

**Phrases that mostly returned noise:** "for lack of funds", "due to lack of funding", "untimely death of", "fell into disuse", "largely been forgotten", "has been neglected since", "programme was cancelled". "Has been neglected since" also matches physics papers saying a term "has been neglected since" it is small.

Social science and humanities works made up 187 of the 715 sampled and most of the unrelated passages.

## The 14 substantive stops

The "since then" column is the reader's recollection and is **not evidence**. It decides only what to check first.

| Work | Year | What stopped and why, from the passage | Since then (unverified) |
|---|---|---|---|
| W1975153998 | 1992 | Genome mapping by hybridisation: "progressing toward solution of these difficulties at the time funding was terminated" | Method overtaken by sequencing |
| W4241371334 | 1997 | NMR imaging of flowing suspensions: some tasks unfinished "before the funding was terminated" | Active. A search found 14 works on suspension MR velocimetry since 2015 |
| W4236666698 | 1993 | Forage trials "terminated at the end of July 1992" after naming Alamo switchgrass most promising | Switchgrass widely studied |
| W1987465266 | 1994 | Genetic control of field crickets "discontinued because of the high cost of developing suitable strains" | Not found in two searches. Seed S001 |
| W4247986881 | 1967 | Fast-neutron cancer therapy "not continued, owing largely to the war" | Revived |
| W2050258583 | 1995 | Pancreatic extract work "interrupted by the war", resumed 1920 | Became insulin |
| W2086955209 | 1950 | Bladder reconstruction from bowel "fell into disuse" after high mortality | Revived by this paper |
| W7137613142 | 1978 | Electron-beam probing of nuclei from the 1950s "has not been followed up" | Later built |
| W66098523 | 1989 | Ejection of quasars from galaxies "has never been followed up" | Generally regarded as refuted |
| W845526357 | 1981 | A British Rail automatic train operation project "abandoned by BR just before pilot trials" | Automatic train operation is in service elsewhere |
| W1484752814 | 1982 | Cloud seeding in Chile "terminated because 1959 produced abundant rainfall" | Cloud seeding continues |
| W1606162058 | 1998 | A protective role for an antibody response to a parasite "has not been followed up since the initial report" | Not checked. Outside the fields this repository works in |
| W3106591659 | 1977 | Attempts to link Aymara and Quechua to languages outside the Andes "never been followed up" | Not checked |
| W1983503445 | 1954 | Hypnosis for pain "fell into disuse" by 1900 after exaggerated claims | Revived |

Five of the 14 are stops that history later reversed (neutron therapy, insulin, bladder reconstruction, electron scattering, hypnosis for pain). That is a useful sign: the wording does pick out the kind of case the project is looking for, and those five can serve as controls.

## Seeds

Three candidates are in [mining/seeds.csv](../mining/seeds.csv) at grade C. Each needs its original source opened and a proper continuity check before it can enter the catalog.

- **S001** Genetic control of field crickets, stopped on the cost of developing strains.
- **S002** A 1963 report of a tenfold rise in radiation yield of hydrazine from ammonia on a molecular sieve. A stated limit only, with no stop signal yet.
- **S003** A 1984 thesis on eddy-current gauging that "must await the development of much faster processors". Likely to have been overtaken.

## Changes made for the next run

- Scope narrowed to life, physical and health sciences, and to articles, reports and dissertations.
- 19 noisy phrases dropped and 18 added that name research directly ("development was discontinued", "was not developed further", "has not been investigated further"). The list is [mining/phrases.txt](../mining/phrases.txt).
- A run now starts only when [mining/run-request.txt](../mining/run-request.txt) changes, so editing phrases does not spend the allowance by accident.

## Limits

- One reader, passages of 900 characters, 60 of about 9,000 candidate works.
- The grading above was not checked by a second reader.
- Continuity was checked for three works only, with one or two narrow searches each. Those searches finding nothing shows little.
- Works from 1950 to 1999 with full text are about a tenth of that period's records, and lean toward government reports and open repositories.
- The free allowance supports one run of this size a day. Reading every passage for all phrases would need about 90 dollars of full-text requests, or the bulk full-text archive.
