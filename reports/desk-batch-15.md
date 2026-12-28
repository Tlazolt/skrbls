# Desk batch 15: leads 072, 007 and 100

2026-12-28. Desk studies from [issue #4](https://github.com/Tlazolt/skrbls/issues/4). One reader, not checked by a second. The batch file is `submissions/round-01/batch-15.json`.

| Lead | Question | Short answer | Status |
|---|---|---|---|
| 072 Cockerell raft | How much of the cost gap is the assumed steel cost per tonne? | Little. Each £100/t moves the energy cost by about 1.2 p/kWh in 8.9. | Rediscovered (unchanged) |
| 007 Anidolic ceiling | Rear daylight factor through a 0.3 m duct lined with 98% film? | Roughly the original figure, about 4%. This is a flux estimate, not a room simulation. | Rediscovered (unchanged) |
| 100 Beach drainage | Does sand gain track grain size, tide, waves or discharge? | It cannot be tested from the published record. | Dormant (unchanged) |

## 072: cost of the steel raft

### Read

- Wavepower Ltd, *Cockerell LP rafts in steel*: consultants' questions of 24 October 1979 and the replies ([ERA 1842/37430](https://era.ed.ac.uk/handle/1842/37430)). Whole text layer.
- Consultants' interim report on the raft, November 1979 ([1842/37352](https://era.ed.ac.uk/handle/1842/37352)). Summary, structure and costing sections.
- Consultants' second report, volume 3, August 1978 ([1842/37364](https://era.ed.ac.uk/handle/1842/37364)). Table 4 for the rafts only.
- P-E Consulting mass-production appraisal, 1980 ([1842/37345](https://era.ed.ac.uk/handle/1842/37345)). Summary, commercial section, appendices 2 and 3.
- Consultants' 1981 assessment, March 1982 ([1842/37349](https://era.ed.ac.uk/handle/1842/37349)). Contents, opening sections and a word search.

The text is OCR with many slips. Figures below were read in context.

### The consultants' own arithmetic

Section 2.9 of the 1979 report, high-pressure system: 930 rafts at £3,749,000 each, 25 years at 7.1% a year plus 3% maintenance, 0.45 GW mean output, giving 8.9 p/kWh. The hull is £1,434,000 of the £3,749,000 (38%), priced at £295 a ton. That implies about 4,860 tons of steel, close to the appraisal's 5,000 tonnes. The twelve items in table 8.0/1 add to £3,749,000, and the formula reproduces 8.9.

### Changing only the steel rate

My calculation. Everything else is held at the 1979 figures.

| Hull rate, £/t | Where the rate comes from | Raft cost, £000 | p/kWh |
|---|---|---|---|
| 0 | bound: free hull | 2,315 | 5.5 |
| 250 | shipbuilder's "national basis" bound | 3,530 | 8.4 |
| 295 | shipbuilder, adopted by consultants | 3,749 | 8.9 |
| 353 to 386 | 1980 appraisal, mass production | 4,031 to 4,191 | 9.6 to 10.0 |
| 600 | 1980 appraisal, "one off" methods ("£600+") | 5,232 | 12.5 |

The 1980 rates use 16% interest and 1980 estimating, so the comparison with 1979 prices is approximate.

The consultants also wrote that, apart from the steel pricing, the team was optimistic and "a figure perhaps 25% higher is more realistic". If that applies to the non-hull items (my reading), the result is 10.3 p/kWh at £295/t and 13.8 p/kWh at £600/t.

### Answer

- The 1979 reports give no second p/kWh total to set against the team's "region of 10 p". The consultants called that figure optimistic without replacing it. The gap the issue asks about is therefore not a single number.
- The independent 1980 appraisal put mass-produced steel rafts 20% to 31% above the £295 rate. That is worth 0.7 to 1.1 p/kWh. The mass-production assumption was broadly supported for the hull.
- Dropping mass production altogether would add about 3.5 p/kWh.
- The larger movement was from 1978 to 1979. The consultants' adjusted 1978 total (£12,834M against £3,486M) works out to about 33 p/kWh by the same formula. They attribute about 10 p to a new hydraulic pump, 5 to 7 p to a new hinge that had "yet to be demonstrated", 4 to 5 p to the steel redesign and 1 p to transmission. The unproven pump and hinge carry most of the fall.
- The March 1982 assessment covers cylinders, bags, water columns, the Duck and the Clam. No raft appears, so it adds nothing on the raft's cost.

Not read: the consultants' main 1979 interim volume ([1842/37378](https://era.ed.ac.uk/handle/1842/37378)), and tank efficiencies from 1978.

## 007: a 0.3 m anidolic duct

### What the sources already give

- The original duct "takes up almost 0.5 m in height" (Courret et al. 1998). Its straight part is 2.91 m long. Surfaces were 0.9 reflectance aluminium.
- Under a CIE overcast sky, the mean daylight factor 3.7 to 6.4 m from the window was calculated at 4.4% and measured at 4.0%. The reference room gave 2.2%.
- Component efficiencies: entry glazing 78%, collector 72%, duct 68%, exit glazing 84%, whole system 32%.
- The same paper says that for overcast skies it is "meaningless to reduce the light-duct thickness" below about one decimetre.
- Linhart's 2010 thesis raised all surfaces to 98% in a ray trace and got 49% efficiency against 32.5%. Coating the duct alone gave +22.2%, the collector +15.4%, the distributor +6.5%. Singapore sky. Duct height was not varied.
- The thesis surface areas (duct top 14.4785 m², duct side 1.39008 m²) fit a 5 m wide, 2.9 m long, 0.48 m high duct. The 0.48 m is my inference.

The 2010 journal article is still unread: the repository record has no file. It may vary duct height.

### Estimate

`reports/desk-batch-15-duct.ps1` is a Monte Carlo of a straight specular duct 2.91 m long and 3.0 m wide, fed by diffuse light. A scaled collector takes in light in proportion to duct height, so delivered flux goes as height × duct transmission.

The input angle from the collector is not known, so four were tried. Flux at 0.30 m and 98%, relative to 0.48 m and 90%:

| Largest vertical angle at duct entry | Duct at 90% | Gain from 98% at 0.48 m | Flux at 0.30 m, 98% |
|---|---|---|---|
| 90° | 60% | 1.47 | 0.87 |
| 60° | 67% | 1.38 | 0.83 |
| 45° | 73% | 1.29 | 0.78 |
| 35° | 77% | 1.23 | 0.75 |

The 35° case reproduces the thesis duct gain of +22%. The model gives 60% to 77% for the straight duct at 90%, around the paper's 68%.

Adding the thesis gains for collector and distributor (× 1.154 × 1.065 = 1.23) gives 0.92 to 1.07 of the original flux. At 35° the full chain at 0.48 m comes to 1.51, matching the thesis +50.8%.

If only the duct's share of the 4.4% scales, and the view window's share is between 0 and 2.2%, the calculated rear daylight factor is about 4.0% to 4.7%. Applied to the measured 4.0%, it is about 3.7% to 4.3%.

### Limits

No collector, distributor, room or sky is traced. The collector is assumed to scale exactly. Reflectance does not vary with angle. Film ageing and dust are ignored. Thesis gains come from a different sky. The result cannot say which side of 4% a real room would fall.

## 100: field trials with a comparison beach

### Table

Only trials where a source read describes a comparison area. "Not given" means not given in anything read.

| Site, years | System | d50, mm | Tidal range, m | Waves | Discharge | Comparison and result | Who says |
|---|---|---|---|---|---|---|---|
| Thorsminde, DK, 1985-91 | pumped | 0.35 | 1.5 | not given | not given | +30 m³/m; neighbours −25 m³/m | 2022 review; monitoring by the developer (2004 thesis) |
| Sailfish Point, US, from 1988 | pumped | "medium" (0.3) | 0.9 | not given | not given | early relative accretion; later "difficult to discern any net positive effect" | 2022 review quoting Dean and Turner |
| Kashiwabaru, JP, from 1994 | draining layer | 0.18 | 1.5 | not given | not given | no definite difference; about 5 m³ per 20 m | 2022 review |
| Skodbjerge, DK, 2005-08 | passive | not given | 0.7-0.8 | not given | about 0.05% of natural drainage | developer and consultant report accumulation; two appointed experts find no clear relation | 2022 review; Fredsøe and Burcharth 2008 |
| Egmond, NL, 2007-11 | passive | about 0.3 | not given | Hrms max over 5 m | not given | draft Deltares: no significant effect; contractor: significant increase | 2011 meeting note; Reedijk et al. 2014 |
| Quend-Plage, FR, 2008-13 | pumped, 900 m | 0.1-0.14 | 5.5 (spring) | mostly ≤0.5 | not given | upper beach gains, lower loses, total slightly negative; 150 m margins unchanged, too narrow to be a control | Bain et al. 2016 |

Sand grain size for Sailfish and Thorsminde comes from a 2004 thesis table whose columns are hard to read in the text layer.

### Result

- One trial (Thorsminde) reports a clear gain against its neighbours. It was monitored by the company that developed the system.
- Two passive trials (Skodbjerge, Egmond) are disputed. In both, the positive reading comes from the developer or contractor side and the null reading from a separate analyst.
- Discharge is not reported in a comparable way for any of the six. Wave climate is missing for most.
- With at most one undisputed positive and six trials of three system types, no association with grain size, tide, waves or discharge can be tested.

The 2022 review presents Skodbjerge as favourable (accumulation over 50% above reference areas) and does not cite the expert statement's conclusion. That statement is a one-page primary record.

The narrower question that could be tested at a desk is Egmond. The Dutch dispute refers to JarKus survey transects. I have not checked whether those data are downloadable. If they are, test and reference sections can be re-analysed independently.

Not read: Turner and Leatherman 1997 in full, Walstra and Brière 2014 (no open file), the Nantucket Corps of Engineers report, the other Danish parliamentary papers, and Fredsøe 2020.
