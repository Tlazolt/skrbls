# NASA NTRS terminated-programme pilot 1 · 2026-12-24

First test of channel B in [inclusion.md](../methodology/inclusion.md): find research that stopped early by searching the NASA Technical Reports Server (NTRS) for terminated, cancelled and discontinued programmes.

## Result

Channel B gave better-documented stops than channel A in this pilot, though the two were not run on a like-for-like sample. Across 21 termination and funding-cut queries, NTRS returned 337 unique records (242 with downloadable plain-text full text). Every match for every query was fetched, and no API key was needed. Triaging all 337 abstracts and reading the full text of 18 specific terminated-research reports surfaced **11 substantive non-famous research stops** plus **1 historical peer-review stoppage control** (Arrhenius 1983 on O-16 chemical isotope fractionation). After continuity checks, 8 of the 11 proved active or overtaken, and **3 passed to the seed list at grade B** (`S004`, `S005`, `S006`).

## What was run

- **Where:** local PowerShell script [scripts/mine-ntrs.ps1](../scripts/mine-ntrs.ps1) querying the public NTRS citations API (`https://ntrs.nasa.gov/api/citations/search`). No API key was required (the `NASA_GOV_API` secret is for `api.nasa.gov` and is not needed by NTRS).
- **Scope:** all years, centers and document types in NTRS. NTRS `q=` searches metadata and abstracts (not full text), which keeps hit counts small enough to fetch completely.
- **Queries:** 21 exact phrases in [mining/ntrs-queries.txt](../mining/ntrs-queries.txt).
- **Stopping rule:** fetch up to 120 results per query (100% of all matches for every query, since the largest count was 109).
- **Output:** 337 unique records (242 with `.txt` full text) saved in [mining/runs/2026-12-24-ntrs](../mining/runs/2026-12-24-ntrs).
- **Reading:** all 337 abstracts triaged; 18 full-text `.txt` reports downloaded and searched for termination passages and key figures.

## Query counts

| Query | Total |
|---|---:|
| `"was terminated"` | 109 |
| `"was cancelled"` | 60 |
| `"was discontinued"` | 35 |
| `"were terminated"` | 25 |
| `"was canceled"` | 22 |
| `"budget cuts"` | 18 |
| `"was abandoned"` | 15 |
| `"not pursued"` | 10 |
| `"were cancelled"` | 9 |
| `"terminated early"` | 9 |
| `"lack of funding"` | 8 |
| `"lack of funds"` | 7 |
| `"terminated before"` | 6 |
| `"were discontinued"` | 4 |
| `"termination report"` | 4 |
| `"program termination"` | 4 |
| `"prematurely terminated"` | 3 |
| `"terminated prior to"` | 3 |
| `"funding cuts"` | 3 |
| `"budget reduction"` | 3 |
| `"program cancellation"` | 2 |

By document type, the 337 unique records are mainly conference papers (108), contractor/grantee reports (74), other/reprints/abstracts (91), technical memoranda/publications (26) and presentations (19). By decade: 1940s–1960s (11), 1970s (36), 1980s (37), 1990s (97), 2000s (59), 2010s (69), 2020s (28).

## What the 337 abstracts contained

Most of the 337 hits fall into four predictable noise buckets that can be filtered quickly at triage:

1. **Test, flight, or biological-assay endpoints** (largest bucket): e.g. LBNP tolerance tests terminated at pre-syncope, launch pad aborts, endurance tests ended voluntarily after 1,000+ hours, or chemical reactions terminated with fixative.
2. **Major flagship vehicle/mission cancellations already well-documented or succeeded**: Space Shuttle, Constellation, Ares I, Altair, X-38, Shuttle Centaur, TransHab, ASRG, NERVA, Asteroid Redirect Mission, Triana/DSCOVR (later flown), THOR (hardware reused on LOFTID).
3. **End-of-life spacecraft decommissions**: ALSEP (1977), Pioneer 10/11, Deep Space 1, Compton/BATSE, CALIPSO, SCATHA.
4. **Non-programme phrasing**: wind-tunnel inlets "terminated with a choked orifice", diamond surfaces "terminated with hydrogen", "program termination" in formal verification.

Filtering those out left 18 specific, non-famous technical reports with full text, which were downloaded and read.

## The 18 full-text reports read

| NTRS ID | Year | Topic | Stop & cause (from full text) | Continuity check / disposition |
|---|---:|---|---|---|
| 19980017083 | 1998 | *In vitro* cherry tomatoes from cold-stored excised flower buds (Galston, Yale) | Funding for flight/continuation denied; project terminated (S1/S2, F stated) | **Seed S004 (Grade B).** OpenAlex 2005+ (0 hits) and two web searches found no follow-up on cold-stored excised flower buds for zero-vegetative-biomass fruiting. |
| 19940012610 | 1993 | MRIS 4-frequency microwave reflectometer behind TPS tiles for reentry plasma | Contract terminated after EDM testing due to AFE cancellation (S2, F stated) | **Seed S005 (Grade B).** Modern work (2010–2026) is mostly ground plasma tunnels and inversion algorithms; no open-literature flight test of an MRIS-class behind-TPS reflectometer found. |
| 19930002462 | 1991 | Helium II (superfluid) orbital resupply coupling (Ball Aerospace / Moog) | Cancelled May 1991 just as first coupling set entered thermal-mismatch testing (S2; cause not stated in the report, corrected 2026-12-28) | **Seed S006 (Grade B).** SHOOT flew in 1993; no later He II resupply coupling programme found. Possible cause C overlap (closed-cycle cryocoolers). [Batch 21](seed-checks-batch-21.md): continuity redone, promoted to lead 101. |
| 19830010505 | 1983 | O-16 chemical isotope fractionation in C-O under space conditions (Arrhenius) | Discontinued after peer review judged "such effects could not possibly exist" (S1, N/I stated) | **Revived control.** Mass-independent oxygen isotope fractionation (MIF) was demonstrated by Thiemens & Heidenreich (1983) and is now a major cosmochemistry field. |
| 19850007685 | 1984 | 4.88 m f/1.0 electrostatic membrane reflector antenna | Only 3 measurement sets taken due to lack of funds; electrode seam contamination (S2, F/T stated) | **Rediscovered.** Active 2015–2026 (MIT 2024 X-band electrostatically actuated mesh reflector, Gu et al. 2025–2026, MMA Design LAMBDA). [Batch 21](seed-checks-batch-21.md): supported by an MIT source; the other two names unchecked. |
| 19980004628 | 1997 | Microalloying monocrystalline NiAl via sputtering for ductility (Ardell) | Terminated before doping stage was reached (S2, U stated) | **Rediscovered.** Active DFT and experimental single-crystal NiAl microalloying research 2010–2026. [Batch 21](seed-checks-batch-21.md): **unchecked**; only a 2013 calculation was opened and no recent experiment was found. |
| 19850005977 | 1984 | DOE salt-gradient solar ponds programme summary | DOE solar pond programme discontinued after 1983 (S1/S2, F stated) | **Rediscovered.** Strong resurgence of reviews and pilot work 2018–2026 (desalination brine, PCMs, polygeneration). [Batch 21](seed-checks-batch-21.md): supported by a 2023 study; "strong resurgence" unchecked. |
| 20140004802 | 2014 | Travelling Wave Direct Energy Conversion (TWDEC) breadboard at JSC | FY13 sequestration cut testing after breadboard assembly (S2, F stated) | **Rediscovered.** Active experimental simulator work 2015–2026 (constant deceleration scheme, GAMMA 10 bias-type TWDEC, SWDEC models). [Batch 21](seed-checks-batch-21.md): supported by a 2023 simulator experiment; SWDEC unchecked. |
| 19840025953 | 1984 | Non-mass-analyzed ion implantation + pulsed electron beam annealing for Si solar cells | Programme terminated before NMA implanter fabrication and integration (S2, F stated) | **Mostly Rediscovered/Overtaken.** NMA ion implantation revisited commercially for TOPCon/n-type PV (e.g. Intevac); RTP/laser annealing displaced PEBA in mainstream Si PV. [Batch 21](seed-checks-batch-21.md): supported by a 2024 plasma immersion study; Intevac and the PEBA claim unchecked. |
| 20040171628 | 2004 | High-temperature (1,000 F) conical magnetic bearing test facility (GRC) | Facility build-up and touchdown testing stopped due to budget cuts (S2, F stated) | **Rediscovered.** NASA GRC continued high-temp and conical magnetic bearing work under SEC/TBCC oil-free turbomachinery programmes. [Batch 21](seed-checks-batch-21.md): partly supported; high-temperature work to 2008 was not conical. |
| 19830022643 | 1982 | Wound-field axial-flux Gramme-ring DC motor for EVs (Westinghouse) | Discontinued after poor commutation on 4-pole model and comparison with rival EV motors (S1, C stated) | **Overtaken.** Modern axial-flux EV motors are permanent-magnet brushless (e.g. YASA). |
| 19930021850 | 1992 | Hot-oxygen-driven LOX rocket turbopump (400 F O2 drive) | Funding cuts prohibited hot-oxygen test after GN2 tests (S2, F stated) | **Rediscovered.** Oxygen-rich staged combustion hot-O2 turbopumps are now operational. [Batch 21](seed-checks-batch-21.md): supported by NASA hot-fire tests completed in 2003; present operation unchecked. |
| 20080008860 | 2007 | NASA/AFRL PERS solid polymer electrolyte lithium battery programme | Concluded in 2005 due to funding cuts and shifting priorities (S2, F stated) | **Rediscovered.** Solid polymer / solid-state lithium batteries are an enormous active field. [Batch 21](seed-checks-batch-21.md): supported by a 2023 review. |
| 20190027405 | 2019 | M-SHELLS load-bearing structural battery panels for electric aircraft | Flight test cancelled for programmatic/time constraints (S2, F stated) | **Active/Too recent.** Structural batteries for electric aviation remain actively researched. |
| 19730019929 | 1973 | 5-kWe ZrH/NaK reactor thermoelectric space power system | Design effort terminated Jan 1973 (S2, F stated) | **Rediscovered.** Space fission power actively revived (Kilopower / FSP). [Batch 21](seed-checks-batch-21.md): partly supported; the reactor test found used Stirling converters, not thermoelectrics. |
| 19740004415 | 1973 | Dual-screenliner passive cryogenic propellant flight test article | Secondary-payload hardware build terminated Jan 1973 for lack of flight sponsor (S2, F stated) | **Rediscovered.** Screen-channel liquid acquisition devices are actively developed under NASA CFM. [Batch 21](seed-checks-batch-21.md): partly supported; screen channels, not a full tank liner. |
| 20050241785 | 2005 | Autobalancing & FDIR for ISS centrifuge prototype | Hardware work terminated 1996 for lack of funding; FDIR added 2001–2002 (S2, F stated) | **Closed (programme-specific).** Tied to the cancelled ISS Centrifuge Accommodation Module. |
| 19910009899 | 1991 | Stretched copolymer pyroelectric films (1,300x lifetime) | Endurance test ended voluntarily after 67M cycles with no degradation | **Fails G3.** Single test ended cleanly, not a programme stop. |

## Seeds added to `mining/seeds.csv`

Three grade B candidates were appended to [mining/seeds.csv](../mining/seeds.csv):

- **S004** (`19980017083`, Galston 1998): *in vitro* cultivation of ripe cherry tomatoes from excised immature flower buds cold-stored at 5 C for 6+ weeks, bypassing whole-plant growth.
- **S005** (`19940012610`, Seals et al. 1993): MRIS four-frequency (20–140 GHz) stepped FM-CW microwave reflectometer radiating through ceramic TPS tiles to map reentry plasma electron density standoff distance.
- **S006** (`19930002462`, Hyatt 1991): superfluid helium (He II) orbital resupply coupling cancelled as the first flight-representative coupling entered thermal-mismatch testing.

## Limits

- NTRS `q=` searches metadata and abstracts, not full text. Terminated contractor reports whose abstracts do not mention termination were missed.
- Continuity checks relied on web search (plus one OpenAlex query) because OpenAlex anonymous search was temporarily rate-limited. Citation counts (`cited_by`) for the three seeds should be verified with the OpenAlex key before promoting any of them to `data/leads.csv`.
- One reader graded the 337 abstracts and 18 full texts. On 2026-12-24 a second reader opened the three seed reports and found the result and the stop as stated for each (details in the `note` column of `mining/seeds.csv`). The other 15 rows and all continuity checks have had one reader.
- The continuity searches were not logged in `data/searches.csv`, and the modern work named in the table (for example the 2024 and 2025 reflector papers) carries no citation. Treat each "Rediscovered" disposition as the reader's judgement until the search and a source are recorded. On 2026-12-28 the ten rows marked "Rediscovered" or "Mostly Rediscovered" were checked in [seed-checks-batch-21.md](seed-checks-batch-21.md): six supported, three partly, one unchecked. That report also explains why the summary's count of eight differs from the table.
- `S005` is on hold for a scope decision: its nearest present-day use is sensing on hypersonic vehicles, which borders the weapons exclusion in [AGENTS.md](../AGENTS.md).
- For `S005` (MRIS), classified hypersonic flight tests would not appear in open literature.
