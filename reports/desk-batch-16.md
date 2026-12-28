# Desk studies for leads 001, 036 and 071 (batch 16)

Part of issue #4. One reviewer; every new row is unchecked. The batch is in `submissions/round-01/batch-16.json` and had not been imported when this was written. 12 web searches of an allowance of about 40 (Firecrawl, not WebSearch), plus direct queries to public data services and repositories.

## 001 Floodwater spreading, Carter County

**Done:** a first look, not the inventory the issue asks for.

- USGS 3DEP 1 m elevation (lidar flown May to July 2018) and NAIP imagery (June 2021) are public and need no key.
- Sample area: longitude -104.56 to -104.46, latitude 44.99 to 45.05, west of Alzada.
- System A, centred near -104.514, 45.009: six curved dikes and four straight ones, still standing, with at least a dozen short gaps (counted by eye).
- System B, near -104.51, 45.037: a second set of wavy dikes, seen at overview scale only.
- System A may be Branson's 1956 study spreader, but its extent looks less than half of the 275 acres Branson gives.
- **Not done:** county-wide mapping, breach measurement, vegetation comparison. Nearly every long dike in system A has a gap, so that system offers no clean intact-against-breached contrast.

To reproduce, call `https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage` with a `bbox`, `bboxSR=4326`, `imageSR=26913`, `format=png`, `f=image` and a hillshade `renderingRule`. The evidence rows carry the exact URLs.

**Next step:** trace dikes over the whole county from the 1 m DEM, using the 1960 survey maps if their scans show spreader locations; then NDVI by cell over several NAIP years.

## 036 Las Salinas

The closing window in the literature (1902 to 1914) has less under it than the earlier rows suggested.

| Date | Record | Read through |
|---|---|---|
| 31 January 1880 | Bertrand visits the working stills | Arellano thesis |
| December 1883 | Wilson's letter: still in good working order | E0770 |
| 28 January 1884 | Bertrand sees the windmills from the train | Arellano thesis |
| 1886-87 | Railway owns the "Establecimiento de Salinas" | Espejo 2021 |
| June 1887 | Supplying only locomotives and some stations | Espejo 2021, citing El Industrial |
| 1892 | Pipeline enters service | Espejo 2021 |

The two later accounts disagree. Espejo Leupin (2021) says the pipeline made upkeep pointless. Arellano's thesis (2015) says the pipeline is not the cause, but argued from operation documented to 1883. Neither cites a record of closure. The cause tier script will call this `secondary_reported / secondary_only`; a reader could reasonably override it to `conflicting`.

Inference, not entered as evidence: the dates around 1907-1908 may partly come from confusion with the Domeyko still, which was photographed then. Nothing read shows this.

**Next step:** the Antofagasta railway company's reports and the newspapers from 1888 on, in Chile.

## 071 Salter's duck

The 1983 report and HL Paper 88 were **not found**. A different and earlier document was: Rendel Palmer & Tritton's *Consultants' 1981 Assessment: Preliminary Information*, dated March 1982, in the Edinburgh Research Archive ([handle 1842/37349](https://era.ed.ac.uk/handle/1842/37349)). Earlier passes did not have it. It is marked "Commercial in confidence" and is openly served by the archive; only short quotations and figures are used here.

| Duck, 2 GW scheme | March 1982 preliminary | 1992 review of the 1983 design (E0837) |
|---|---|---|
| Availability | 80% (a target) | 16.2% |
| Capital cost | £3.07 B | £6.3 B |
| Maintenance | £1,521.5 M in total, undiscounted | £197 M a year |
| Energy cost | 5.6 p/kWh | 57 p/kWh at 8% |

The designs, price years and discounting differ and have not been reconciled.

- **Availability:** the consultants did not use their contractor's failure rates for the Duck, because those made it inoperable. They assumed 80% and worked back to rates 1/50 as high.
- **Cables:** their January 1981 working paper put transmission losses at 7% of output. No cable failure rate was read; the working paper it cites for this (Working Paper 22) was not in the archive list seen.
- **Team's side:** the Edinburgh team's own availability figure was not found, so the comparison the issue asks for is one-sided.
- Whether the advisory council saw this document at its 19 March 1982 meeting is not known.

**Next steps:** read the rest of the March 1982 assessment with a second reader; search the archive for the team's 1981-82 submissions; ask the National Archives for ET 4/1/046. This document also covers the other devices, so it is relevant to lead 072, which another agent has.
