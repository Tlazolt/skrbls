# Seed checks, batch 21 · 2026-12-28

Engineering part of the Seeds items in issue #6: S006, S003 and the NASA pilot's "Rediscovered" rows. One reader (`agent:batch-21`). Nothing here has had a second reading.

## Results

| Item | Result |
|---|---|
| S006, superfluid helium resupply coupling | Promoted to lead 101. Submitted as Screened in `submissions/round-02/batch-21.json`. |
| S003, eddy-current gauging thesis | Original opened. Regraded C to B. The function it waited for is now published work, so the advice is to enter it as Rediscovered without a shallow pass, once a second reader has opened the anchor. Not promoted. |
| Ten "Rediscovered" rows in the NASA pilot | Six have an opened source for the main claim, three are supported only in part, one is unchecked. |

### S006

- The recorded cause was wrong. The seed and the pilot table said "F stated" (funding). The contractor report gives no reason for the cancellation. The only cause found is economic and comes from a 2016 chapter by a member of the SHOOT flight team, about helium resupply in general. It is `secondary_reported`.
- The seed left out an unfavourable result. The cold seals leaked far more than allowed: one face-seal data point at superfluid helium conditions suggested more than 7000 times the limit, and the valve seal leaked 20 or more times the limit at liquid helium temperature and below.
- Gates: G1, G2, G3, G5, G6 and G7 pass. G4 passes narrowly: present coupler work was found for liquid oxygen and hydrogen, none for superfluid helium. The grade stays B, because the cause of the cancellation is not documented and the continuity check had one reader.

### S003

J. D. Heys, "Electromagnetic fields in relation to eddy current gauging", PhD thesis, University of Salford, May 1984. [Repository record](https://knowledge.lancashire.ac.uk/id/eprint/11222/), open access, licensed Creative Commons Attribution Non-commercial Share Alike 3.0. No embargo is shown. Short quotations only are used here.

- **The passage** (thesis p.109, PDF p.120): "The implementation of a complete eddy current gauge of the type described gere, must await the development of much faster processors, of the type which are not currently available." ("gere" is in the text layer.)
- **The result** (p.136, PDF p.147): the microprocessor-aided system, built on an Intel 8085 and working at 10 kHz, "produced adequate results, whilst allowing some scope for further development".
- **The stated next step** (p.137, PDF p.148): doing all measurements and calculations automatically "would require a faster processor than the one currently available. However faster processors may become available in the near future."
- **The limit is primary_documented**, subject to a second reader. It is the author's own statement of what remained to be done, at the end of a completed thesis.
- **Stop signal**: S5, bibliometric only. OpenAlex lists 8 works under the author's record, and the thesis is the only one on eddy currents. One web search for a related paper found none. Other indexes were not searched.
- **Continuity**: active. A 1992 conference paper describes rapid inversion of multi-frequency eddy-current data and gauges the diameter of 1-inch brass bar with a typical error of .0005 inch ([Wallace, Iheagwara and Seigfreid](https://home.adelphi.edu/%7Esiegfried/RealTimeEddy.pdf), section on diameter gauging, read). Papers from 2024 ([doi 10.1109/jsen.2024.3409023](https://doi.org/10.1109/jsen.2024.3409023)) and 2025 ([doi 10.1109/tmech.2025.3625761](https://doi.org/10.1109/tmech.2025.3625761)) measure the conductivity and diameter of metal rods together, with average errors below 1.7% and of 1.5% (abstracts only, read through OpenAlex).
- **Not settled**: the thesis dealt with ferrous bars by magnetic saturation. The modern abstracts read do not say that ferrous bars were covered.

### NASA pilot rows: ten, not eight

Issue #6 says eight. The table marks nine rows "Rediscovered" and one "Mostly Rediscovered/Overtaken", which makes ten. The eight comes from the pilot's opening summary ("8 of the 11 proved active or overtaken"), which is 11 stops less 3 seeds. That count does not match the table, which has 13 other project rows apart from the seeds, the revived control and the row that fails G3: the ten here, plus "Overtaken" (axial-flux motor), "Active/Too recent" (M-SHELLS) and "Closed" (ISS centrifuge). All ten were checked. The other three were not.

"Supported" means a source was opened showing recent or later work on the same question. It does not confirm every name the pilot listed.

| NTRS ID | Topic | Verdict | Source opened | What it does not cover |
|---|---|---|---|---|
| 19850007685 | Electrostatic membrane reflector | Supported | [MIT AeroAstro page](https://aeroastro.mit.edu/news-impact/electrostatically-actuated-x-band-mesh-reflector-with-bend-formed-support-structure) (paper abstract): 1-m-diameter electrostatically actuated X-band mesh reflector, with beam steering over 4.2° | It is a mesh, not a film membrane. Gu et al. and MMA Design LAMBDA were not found or opened. |
| 19980004628 | NiAl microalloying for ductility | **Unchecked** | [He et al. 2013](https://cpb.iphy.ac.cn/en/article/doi/10.1088/1674-1056/22/2/027102) (abstract): density functional study of rare-earth additions to NiAl | Calculation only. Two searches found no single-crystal experiment after the 1990s, so "active experimental research 2010-2026" has no source. |
| 19850005977 | Salt-gradient solar ponds | Supported | [Shahid et al. 2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9910723/) (introduction and abstract): a model study that reviews recent work | It says most published studies use theoretical models. "Strong resurgence" and pilot plants are not shown. |
| 20140004802 | Travelling wave direct energy conversion | Supported | [Plasma and Fusion Research 18, 2405053 (2023)](https://www.jspf.or.jp/PFR/PFR_articles/pfr2023/pfr2023_18-2405053.html) (abstract): simulator experiment on the constant deceleration scheme | Efficiency fell above a certain deceleration voltage, against the theory. The standing-wave (SWDEC) models were not checked. |
| 19840025953 | Non-mass-analyzed implantation for silicon cells | Supported | [Yamaguchi et al. 2024](https://doi.org/10.1016/j.solmat.2024.112730) (abstract, through OpenAlex): cell efficiencies of 20.5% with beam-line and 20.1% with plasma immersion implantation | That plasma immersion omits mass separation comes from a search snippet only. The Intevac claim and the displacement of pulsed electron beam annealing are unchecked. |
| 20040171628 | High-temperature conical magnetic bearing | Partly | NASA Glenn records (abstracts): [conical rig run to 10,000 rpm](https://ntrs.nasa.gov/citations/20050215277) (2004); [1,000 F homopolar bearing](https://ntrs.nasa.gov/citations/20080047418) (2008) | High-temperature work went on, but not with a conical bearing. No conical bearing test at 1,000 F was found, so that combination may still be open. |
| 19930021850 | Hot-oxygen-driven turbopump | Supported | [Sass, Raines and Ryan, NASA Stennis](https://ntrs.nasa.gov/citations/20040084662) (abstract and introduction): 12 hot-fire tests of an oxidizer turbopump driven by oxygen-rich gas, completed June 2003 | "Now operational" was not checked. |
| 20080008860 | Solid polymer lithium battery | Supported | [2023 review, Ionic Conduction in Polymer-Based Solid Electrolytes](https://doi.org/10.1002/advs.202201718) (abstract, through Europe PMC) | Shows an active field, not a successor to the NASA/AFRL programme. |
| 19730019929 | ZrH/NaK reactor with thermoelectrics | Partly | [KRUSTY test results, 2020](https://ntrs.nasa.gov/citations/20205009351) (abstract): 28-hour test of a 5-kW(thermal) space reactor | KRUSTY used Stirling converters. It shows that space fission power was revived, not this thermoelectric design. |
| 19740004415 | Dual-screen-liner cryogenic propellant tank | Partly | [Creare and NASA Glenn, 2023](https://ntrs.nasa.gov/citations/20230010036) (slides, part read): liquid nitrogen screen-channel device tested on parabolic flights | The slides say "Currently no flight cryogenic screen channel devices". No work on a full tank liner was found. |

## Search log

These are not in `data/searches.csv`, because this batch was asked not to edit it. The seven web searches for S006 are in the batch file and will be logged on import. All searches were run on 2026-12-28 by `agent:batch-21`. Web searches returned 9 or 10 links each. The stopping rule was the first page.

### Web searches (index: WebSearch)

| For | Query | Coverage | Limitations |
|---|---|---|---|
| S003 | 1984 thesis eddy current gauging microprocessor thickness conductivity gauge "must await" faster processors | Found the thesis at two repositories; opened in full text at one | The tool did not show the passage; it was found in the PDF |
| S003 | eddy current measurement cylindrical metal bar diameter conductivity permeability simultaneous real-time DSP FPGA instrument analytical model solenoid | A 2023 rod paper, a 1992 paper on rapid inversion, patents | No instrument combining every property surfaced |
| S003 | Heys Sutcliffe eddy current gauging solenoid cylindrical bar paper 1983..1988 University of Salford surface impedance ferrous bars | Only the thesis records | No derived paper found; one search |
| 19850007685 | electrostatically actuated membrane mesh reflector antenna deployable 2024 2025 MIT X-band demonstration surface accuracy | MIT 2024 paper page, MIT theses, NASA reports from the 1980s | Nothing on Gu et al. or LAMBDA |
| 19980004628 | NiAl single crystal microalloying Fe Ga Mo room temperature tensile ductility recent study 2015..2025 first-principles dopant | 1990s papers and patents | Nothing recent |
| 19980004628 | "NiAl" alloying elements first-principles ductility brittle dislocation 2019 OR 2021 OR 2023 OR 2024 single crystal B2 microalloying (extended) | Calculations from about 2006 to 2014, one 2025 paper on steel interfaces | No recent single-crystal experiment |
| 19850005977 | salinity gradient solar pond experimental review 2022 2023 2024 open access performance desalination | Reviews and studies from 2021 to 2025 | One paper opened |
| 20140004802 | travelling wave direct energy converter TWDEC experiment GAMMA 10 simulator 2016..2025 energy recovery fusion protons | GAMMA 10 reports from about 2008 to 2013 | Nothing after 2013 |
| 20140004802 | Takeno traveling wave direct energy converter constant deceleration scheme simulator experiment 2017 2018 2019 2020 Plasma and Fusion Research | Papers from 2015 and 2023 | Abstract of the 2023 paper read |
| 19840025953 | non-mass-analyzed ion implantation silicon solar cells plasma immersion TOPCon passivating contacts phosphorus boron efficiency | 2024 paper, trade article, patents | The trade article could not be read |
| 20040171628 | NASA Glenn conical magnetic bearing high temperature 1000 F test facility rotor 2005..2012 results | Radial and thrust bearings, 2002 to 2008 | Nothing conical |
| 20040171628 | "conical magnetic bearing" NASA Glenn high temperature rotor test OR design after 2004 conical active magnetic bearings turbomachinery | Same records | Nothing conical |
| 20040171628 | Heteropolar OR homopolar conical active magnetic bearing rotor experiment 2018..2025 five degrees of freedom conical AMB high-speed | Combination bearings, 2021 and 2025 | No high-temperature conical test |
| 19930021850 | oxygen-rich turbopump hot oxygen turbine drive test AFRL NASA integrated powerhead demonstrator full-flow staged combustion hot oxygen turbine | NASA and Air Force demonstrator papers, 2002 to 2006 | Present engines not searched |
| 20080008860 | solid polymer electrolyte lithium battery NASA PERS follow-on aerospace solid-state battery SABERS review polymer electrolyte 2020..2025 | Reviews from 2024 to 2026 | Publisher pages could not be read; nothing on the NASA programme |
| 19730019929 | space fission reactor thermoelectric power conversion NaK UZrH recent design KRUSTY Kilopower test results Fission Surface Power thermoelectric | KRUSTY and Kilopower reports | Nothing on thermoelectric conversion |
| 19730019929 | space nuclear reactor thermoelectric conversion system design 2020..2025 heat pipe reactor thermoelectric generator experiment kilowatt | One 2023 thermoelectric prototype abstract opened | Not used: its stated purpose is a weapons power supply, which is out of scope |
| 19740004415 | screen channel liquid acquisition device cryogenic propellant screen liner passive capillary low gravity flight experiment recent NASA Hartwig | NASA and Creare papers, 2014 to 2026 | Channel devices only |

### Index look-ups

| Index | For | Look-up | Result | Limitations |
|---|---|---|---|---|
| OpenAlex | S006 | Works citing the Hyatt report (W1613702169) | 0 | No key; coverage of NASA reports is uneven |
| OpenAlex | S006 | Works citing the Moog paper (W587756912) | 0 | Same |
| OpenAlex | S006 | Works citing two SHOOT papers (W1980411582, W244602186) | 6 and 28; all titles read. Two are from after 1998: a 2007 cooler history and a 2021 paper on Mars exploration | Neither is about a helium coupling, by title |
| OpenAlex | S006 | superfluid helium resupply coupling | 33 results, titles of about the first 23 read; nothing modern on the coupling | Titles only |
| NTRS | S006 | "helium" "coupling" resupply | 4 results, 1986 to 1991 | Searches metadata, not full text |
| NTRS | S006 | "superfluid helium" coupler; cryocoupler; cryogenic coupler propellant transfer | 1 result (1989), 1 result (2025), none | Same |
| OpenAlex | S003 | Works by the author's record (A5046158241) | 8; one on eddy currents, the thesis | The record may mix or miss authors |
| OpenAlex | S003 | conductivity and diameter of metallic rods eddy | 3,717 results; first 5 requested, first 3 read | Not a survey |
| NTRS | 20040171628 | "conical magnetic bearing" | 3 results, all 2004. The looser search also gave a 2008 conical motor/generator invention | Same |
| Crossref | 19980004628, 20040171628, 19840025953 | One title query each, 2015 or 2020 onward | First 8 read for each. Only the implantation query gave a relevant paper | Title matching is loose |
| OpenAlex | 19980004628, 20040171628 | One query each | No result returned, probably rate limiting | Counts as not searched |
| Europe PMC | 20080008860 | "solid polymer electrolyte" lithium battery review, open access | First 3 read; one relevant | Not a survey |

## For the coordinator

- Import `submissions/round-02/batch-21.json`, then add the rows above to `data/searches.csv` if they should live there. Rows without a lead need a decision first: `scripts/check.ps1` rejects any search whose lead is not in the catalog.
- `scripts/tier-causes.ps1` should derive `secondary_reported` for lead 101.
- A second reader is needed for the S003 anchor (thesis pp.109 and 136-137) and for the lead 101 leak figures, which were read from a damaged text layer and not from page images.
