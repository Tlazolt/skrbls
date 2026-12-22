# Scope, scale and cost

Real counts, queried rather than estimated. All figures are PubMed records for
`"anti-bacterial agents"[Pharmacological Action]` published up to and including
1980, retrieved 21 December 2026.

| Slice | Records |
| --- | --- |
| All languages, to 1980 | 187,815 |
| Russian | 13,118 |
| Japanese | 4,448 |
| German, French, Chinese | not yet counted — same query, swap the language tag |

So the corpus is not millions. It is **under 200,000 records**, of which roughly
9% are Russian and 2% Japanese. That is a tractable number, and it reframes the
whole project.

## The finding that decides the plan

**Pre-1966 PubMed records have no abstracts.** They come from OLDMEDLINE, which
indexed titles only. Every one of the thirty Russian-language albomycin records
returns "abstract not available".

This matters more than the totals. An abstract-screening pipeline does not work
on the oldest material, which is exactly the material this review is about. So
screening runs in two modes:

- **1966 onward** — title plus abstract. Standard screening.
- **Before 1966** — title only. A title like *"The inactivation of the
  antibiotic albomycin"* is the entire machine-readable record. Decisions are
  coarser and the error rate is higher, so pre-1966 screening sorts into
  *plausible* and *not*, never into a coded reason.

## What each stage actually costs

**Stage 1 — build the index. Hours, not weeks. Effectively free.**

PubMed metadata comes from the NCBI E-utilities API, which is free and needs no
subscription. Fetching 187,815 records in batches of 200 is about 940 requests;
at the permitted rate that is minutes of wall clock, plus a day of care to get
the queries, deduplication and storage right. The output is a few hundred MB of
JSON, or well under 100 MB as compressed CSV.

This is the deliverable worth building first, and the one nobody else has: a
complete, citable, machine-readable index of the pre-1980 antibacterial
literature with a pointer to every record, published openly so anyone with lab
access or a library can pull on any thread in it. It stands on its own even if
the review is never finished.

**Stage 2 — screen it. Weeks of part-time work.**

Narrow by structured query first — compound-name patterns, journal, MeSH terms —
before any model reads anything. That should cut 187,815 to somewhere in the
20,000–40,000 range. Screening that volume of titles and abstracts is the part
that consumes sessions, and it is the real constraint on a subscription being
used for other projects too. Budget it in batches of a few thousand records,
with the decisions written to the repo as they are made so no batch is ever
screened twice.

**Stage 3 — read full text. This is where the money is.**

A few hundred papers at most, chosen deliberately. Open access and PMC are free.
The rest is interlibrary loan — commonly free through a university, otherwise
roughly $5 to $30 per article. Soviet-era journals such as *Antibiotiki*,
*Biokhimiia* and *Izvestiia* are often not digitised at all and may need a
library that holds the physical volumes.

Call it a few hundred dollars if you have no institutional access, and close to
nothing if your university does.

## Honest uncertainties

- PubMed is not the whole literature. Pre-1966 indexing is uneven, and some
  Soviet and Japanese journals were never indexed at all. The index will
  undercount, and by an unknown amount.
- The 187,815 figure depends on one MeSH-based query. A different definition of
  "antibacterial" moves it substantially.
- Screening accuracy on title-only records is unmeasured. It needs a
  hand-checked sample before any count based on it is reported.

## Staging

1. Harvest and publish the index. Small, finishable, useful on its own.
2. Screen, recording decisions in the repo as they are made.
3. Read full text only for rows that clear the gates on screening.

Stage 1 is worth doing even if stages 2 and 3 never happen.
