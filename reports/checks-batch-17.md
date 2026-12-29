# Source checks for issue #5 · batch 17 · 2026-12-28

Two checks on existing evidence. They change no data file. One reader, this session.

## 001: the percentages in evidence row E0816

**Result: confirmed.** The 33% and 11% that were read from damaged OCR are what the page prints.

Source: Miller et al. 1969, J. Range Manage. 22(4), [repository copy](https://repository.arizona.edu/server/api/core/bitstreams/83f7f291-fc16-457b-ad45-cfab86ae8e6e/content). PDF page 11 (journal p.255) was rendered to an image and read.

The last paragraph of the right column reads: "Inadequate flooding occurred on 33% of the 51 sites having coarse soils, and on 11% of the 31 sites having medium-textured soils, but it was not evident on any of the 22 sites classed as having fine-tex-". The sentence continues on p.256, which was not rendered. The same page gives "43% of the B2 horizons classified as having fine texture were saline", also as in the row.

Suggested follow-up for the coordinator: E0816's locator no longer needs the OCR caveat, and its `check` field can record a second reading of the p.255 figures.

## 007: the daylight-autonomy figure in the 2024 duct paper

**Result: the discrepancy is real.** It is in the published PDF.

Source: Hauer et al. 2024, IOP Conf. Ser.: Earth Environ. Sci. 1320 012019, [PDF](https://iopscience.iop.org/article/10.1088/1755-1315/1320/1/012019/pdf), text extracted and read at sections 4.1 and 5 to 7.

- Section 4.1: "For the 2019 measurement period, average continuous daylight autonomy (cDA) at the standing desk was 58.5% based on 300 lx and 46.8% based on 500 lx."
- Section 7: "The monitoring results prove that with the use of highly reflective materials with a reflectance > 98.5 % in the light duct, a continuous daylight autonomy of more than 50 % related to 500 lx is possible even in windowless rooms."

The measured annual average at 500 lx in section 4.1 is below 50%. The conclusion attributes its figure to the monitoring. The section 5 performance matrix uses a 50% target from a simulation-based tool, which may be where the figure came from; that is a guess. Monthly values in Figure 5 were not read from the chart, so a shorter period above 50% is not ruled out. The conclusion also says ">98.5 %" where the section 2 text extracted says ">98%".

Evidence row E0721 quotes the measured figure and should stay as it is. This is a lead for a person to verify with the authors, not a finding of error.
