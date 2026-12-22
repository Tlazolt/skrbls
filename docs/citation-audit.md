# Citation audit

Every populated reference in `data/candidates.csv`, audited row by row.

**Audit date:** 2026-12-22
**Audited against:** PubMed / NCBI E-utilities and PMC, via the PubMed MCP connector
**Table state audited:** `data/candidates.csv` as of this commit
**Method:** each PMID was resolved to its record and its metadata read; each DOI
was resolved independently and checked against the PMID it is paired with; each
`evidence_quote` was compared character by character against the abstract or
full text of the source it names; the article type was taken from PubMed's own
`PublicationType` list rather than from our reading.

**Reproduce it:** resolve each identifier below at
`https://pubmed.ncbi.nlm.nih.gov/<PMID>/` and `https://doi.org/<DOI>`, and
search the source text for the quoted string. Nothing in this table was taken
on trust from a previous session.

## What the columns mean

| Column | Question it answers |
| --- | --- |
| Resolves | Does the identifier retrieve a real record? |
| Pair agrees | Where both a PMID and a DOI are given, do they name the same publication? |
| Quote verbatim | Does the quoted string appear exactly in the named source? |
| Supports claim | Does the quoted passage support the specific coded reason beside it? |
| Source type | PubMed's own publication type |
| Primary or secondary | **For the specific claim in that row** — not in general |
| Full text examined | Has a human or this audit read the full text, not just the abstract? |
| Decision documented | Is the historical decision stated, or is it inferred? |

## Audit

| # | Compound | Identifier | Resolves | Pair agrees | Quote verbatim | Supports claim | Source type | Primary/secondary for this claim | Full text examined | Decision documented |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Colistin | PMID 33627412 / 10.1124/pharmrev.120.000020 | yes | yes (PMC7911091) | yes, 14 words, in the abstract | **partly** — supports abandonment for toxicity, but the same sentence also names the availability of safer antibiotics, so TOX alone understates it | Review (Pharmacol Rev) | **secondary** | abstract only | stated, but about polymyxins as a class |
| 2 | Nitroxoline | PMID 35907036 / 10.1007/s00203-022-03122-2 | yes | yes (PMC9362210) | yes, 13 words, in the abstract | **partly** — supports that a 2022 review characterises the historical view as "taken as ineffective"; does not establish who judged it, when, or on what data | Scoping Review (Arch Microbiol) | **secondary** | abstract only | reported, not located |
| 3 | Clioquinol | PMID 35907036 / 10.1007/s00203-022-03122-2 | yes | yes (PMC9362210) | yes, 8 words, in the abstract | **partly** — the quote says "dangerous due to contraindications" and does not itself name SMON, which `harm_type` asserts | Scoping Review (Arch Microbiol) | **secondary** | abstract only | reported, not located |
| 4 | Albomycin | PMID 35453190 / 10.3390/antibiotics11040438 | yes | yes (PMC9032320) | no quote populated | n/a | Review (Antibiotics) | **secondary** | abstract only | **not stated** |
| 4 | Albomycin | PMID 17459767 / 10.1016/j.ijmm.2007.03.002 | yes | yes (no PMCID; DOI resolves to the same article) | no quote populated | n/a | Journal Article | **primary for activity, silent on cessation** | abstract only | **not stated** |
| 5 | Streptothricin | PMID 39843956 / 10.1038/s44259-023-00020-5 | yes | yes (PMC11702664) | no quote populated | n/a — reason paraphrased, see below | Review (NPJ Antimicrob Resist) | **secondary** | **yes, full text read in this audit** | **stated** |
| 6 | Heliomycin | PMID 42302660 / 10.1016/j.ejmech.2026.119060 | yes | yes (no PMCID; DOI resolves to the same article) | no quote populated | n/a | Review (Eur J Med Chem) | **secondary** | abstract only | **not stated — inferred only** |
| 7 | Eremomycin | PMID 2742419 | yes | no DOI given (none assigned) | no quote populated | n/a | Journal Article (Russian, English abstract) | primary for isolation | English abstract only | **not stated** |
| 8 | Gramicidin S | PMID 20991452 | yes | no DOI given (none assigned) | no quote populated | n/a | Journal Article (Lancet 1946) | **secondary for the Russian primary record** | abstract not available | **not stated** |
| 9 | Negamycin | PMID 41452048 / 10.1021/acsinfecdis.5c00843 | yes | yes (PMC12797225) | yes, 7 words, in the abstract | **no** — establishes only that limitations exist and are surveyed; names none, so no code can be assigned from it | Review (ACS Infect Dis) | **secondary** | abstract only | reported to exist, not identified |
| 10 | Siomycin A | PMID 7287582 | yes | **DOI 10.7164/antibiotics.34.800 exists in PubMed and is not recorded in the table** | no quote populated | n/a | Journal Article (J Antibiot 1981) | primary for the 1981 derivatives, **not for the historical decision** | abstract only | **not stated — inferred only** |
| 11 | gamma-Actinorhodin | PMID 29234001 / 10.1038/s41598-017-17232-1 | yes | yes (PMC5727142) | no quote populated | n/a | Journal Article (Sci Rep 2017) | **primary for its own activity data, secondary for the historical non-exploitation** | abstract only | characterised, not located |

## Findings

**No fabricated identifiers.** All eleven PMIDs resolve to real records. Every
PMID/DOI pair that carries both names the same publication. Nothing in the table
is invented.

**All four quotations are verbatim** and all are inside the 15-word limit
(14, 13, 8 and 7 words).

**But a genuine citation is not a verified claim, and not one reason in this
table is verified.** Every row whose reason is coded rests on a review or
scoping review:

- Colistin — Pharmacological Reviews, typed `Review` by PubMed
- Nitroxoline and clioquinol — both from the same Archives of Microbiology
  scoping review, typed `Scoping Review`
- Streptothricin — an NPJ Antimicrobials and Resistance review
- gamma-Actinorhodin — primary for its own 2017 activity data, secondary for
  the historical claim that the compound was never exploited

The protocol forbids coding a reason from secondary literature alone. Applying
the project's own standard, the count of verified shelving reasons is **zero**,
not three. All five coded rows are now recorded at tier `secondary_reported`,
which the validator keeps out of the verified count.

**Three quotations do not fully support the claim beside them.** The colistin
sentence names a second contributing factor; the negamycin quote names no
limitation at all; the clioquinol `harm_type` asserts SMON, which the quoted
sentence does not mention. All three are now recorded in `quote_supports`,
which states for each quote what it does and does not establish.

**One unrecorded identifier.** PMID 7287582 has DOI `10.7164/antibiotics.34.800`
in PubMed. The table gave no DOI for it. Noted rather than silently added, so
that the next extraction pass records it from the source.

**One factual error corrected.** The note on streptothricin said the 2024 review
does not state the commonly reported historical reason. It does. The full text
of Franck and Crofts (PMC11702664) describes streptothricin-induced
nephrotoxicity in the renal cortex developing around 48 hours after
administration, and a Merck human trial in which all four volunteers lost the
ability to urinate. The review attributes the toxicity work to Inamori et al.,
which is the route to primary evidence. The note has been corrected and the row
coded `TOX` at `secondary_reported` — not verified, because the primary sources
have not been read.

The relevant passage runs well past 15 words, so no quotation is recorded for
that row; the finding is paraphrased in `notes` instead, and the full text is
openly available at PMC11702664 for anyone checking.

**One date corrected.** Eremomycin carried `first_reported` 1987 with no source.
The record actually cited, PMID 2742419, is from 1989. A 1987 discovery date is
commonly given but was not traced to any source, so the field now records 1989 —
the year of the record in hand — and `first_reported_source` states the
discrepancy. The row is out of window on either date and is now classed
`out_of_window_control`.

**Dates are weakly sourced throughout.** Nine rows carry a `first_reported` year
that has not been traced to a primary report; several are taken from a modern
review's account of the discovery. `first_reported_source` now records this for
every row, so no date is presented as better sourced than it is.

## Standing rules this audit establishes

1. An identifier that resolves is necessary, never sufficient. A row is
   verified only when a primary source has been read in full.
2. Record what a quotation supports, not only that it is genuine. A verbatim
   quotation attached to a claim it does not establish is the more dangerous
   failure, because it survives a fabrication check.
3. Where both a PMID and a DOI exist, record both and check they agree.
4. Where a passage exceeds the quotation limit, paraphrase in `notes` and cite
   the location. Never trim a quotation to fit if trimming changes its meaning.
5. Never populate a verification result that has not been performed. An empty
   field is correct; a guessed one is not recoverable.
