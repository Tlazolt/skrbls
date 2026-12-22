# Screening protocol

Written before extraction starts, so the rules are not shaped by what we find.

## Question

For antibacterial compounds reported between 1909 and 1980 and not developed
into sustained clinical use: what reason is recorded for stopping, and does that
reason still hold under present-day conditions?

The window opens at 1909, with Ehrlich's salvarsan — the first deliberately
screened antimicrobial, and the start of the practice this review is searching
through. It takes in the 1920s and 1930s, which matter because that is where
phage therapy and the early antibacterial dyes were abandoned, and because
pyocyanase work goes back to 1899. It closes at 1980, after the large natural
product screening programmes wound down.

Volume is the only reason to have a window at all. The yield is expected to be
thin at both ends — before penicillin there is little to find, and after the
1960s little was being shelved — so findings are reported by decade, and the
thin decades are themselves a result worth stating.

## Sources

- PubMed / MEDLINE, including pre-1966 OLDMEDLINE records
- *The Journal of Antibiotics* archive (and its predecessor, Japanese-language)
- Soviet-era journals: *Antibiotiki*, *Antibiotiki i Khimioterapiya*
- Berdy's antibiotic compendia, as an index into the primary literature
- Patent records, for compounds that were claimed and never filed on again

Non-English sources are a deliberate target, not an afterthought. A compound
described only in Russian or Japanese in 1962 has had sixty years of the field
not reading it, and that is itself one of the blockers this review tests.

## What counts as shelved

A compound is shelved if it was published with evidence of antibacterial
activity and development then stopped before sustained clinical use. That takes
in three distinct cases, which are coded differently:

- **Stopped for a stated reason** — a decision is on record. Code it.
- **Never exploited** (`NEVER`) — no decision is recorded; the work was
  published, showed activity, and nobody took it up. Gamma-actinorhodin is this
  case, and it is probably the largest one.
- **Withdrawn after use** — reached the clinic and was pulled. In scope, but
  flagged, because the evidence base is different.

A compound shelved and later revived stays in the dataset and fails gate 2.
Those rows are the proof cases, not the candidates.

## Inclusion

- A natural-product, semi-synthetic, or wholly synthetic antibacterial compound
- With at least one report of antibacterial activity
- That did not reach clinical use, or reached it and was withdrawn for a reason
  other than lack of efficacy

## Exclusion

- Compounds in sustained current clinical use (a compound shelved and later
  revived stays in, recorded as failing gate 2 — those are the proof cases)
- Antifungals, antivirals, antiparasitics
- Compounds whose only report is a structure with no activity data
- Review mentions with no traceable primary source

## Extraction

One row per compound in `data/candidates.csv`. The `why_shelved` field takes a
code from `data/reason_codes.csv` and nothing else. `evidence_quote` holds a
short verbatim line from the source supporting that code; if no such line
exists, the code is `NONE`.

Where sources disagree about why a compound was dropped, record the earliest
primary source's reason and note the disagreement.

## The three gates

| Gate | Test | Fails if |
| --- | --- | --- |
| 1. Blocker gone | Does the stated reason still apply in 2026? | Toxicity confirmed in modern terms; cost still prohibitive |
| 2. Nobody on it | Citations since 2015, trial registries, patent filings | An active program exists |
| 3. Evidence holds | Was the original work controlled, replicated, or single-shot? | Single small uncontrolled report only |

Gate 3 is the one most likely to be skipped, and the one that most protects the
review from enthusiasm. A compound did not necessarily lose the race fairly;
it may also never have been as good as it looked.

## Limits to state in the paper

- Publication bias runs the wrong way: compounds dropped quietly leave no record
  at all, so the dataset undercounts the shelf.
- "Reason not stated" will likely be the largest category, and that is a
  finding, not a gap.
- No activity is re-tested here. Everything downstream of the screen needs a lab.

## On toxicity

"Too toxic" is a comparison, not a property of a molecule. It means too toxic
beside whatever else was on the shelf at the time, and the shelf has changed.
Colistin was dropped for nephrotoxicity and is now given deliberately because
the alternative became worse; the toxicity never improved, the comparator did.
Toxicity is also often routed around rather than removed — amphotericin B is
the same molecule, far better tolerated once it was delivered in a lipid.

So safety-shelved compounds are in scope on the same footing as the rest, and
carry two extra fields:

- `harm_type` — what the harm was, and to which organ system
- `route_around` — whether dose, delivery, or chemistry offers a way past it

A row coded `TOX` with no `harm_type` is incomplete, and the validator says so.
Gate 1 for a safety row is stricter than elsewhere: the question is not whether
the harm was real, but whether it is still disqualifying given the alternatives
and the delivery options available now.

## The language wall

Roughly half the first eighteen candidates have their primary literature in
Russian, Japanese, or French, and this turns out to be the sharpest finding of
the first pass: for several compounds the English-language record states that
the work stopped and does not state why.

Albomycin is the clearest instance. Discovered by Gause's group in Moscow in
1947, used clinically in the USSR, then dropped — and a 2007 mouse study found
a single 1 mg/kg dose cleared *Streptococcus pneumoniae*. The reason it stopped
is not in any English source found so far. It is in the Russian literature or it
is nowhere.

This changes where the effort goes. Reviews written from inside those
literatures are the way in: the heliomycin review comes from the Gause Institute
itself, so its reference list is a reading list for the Russian-language record.

Two practical rules follow:

1. Record `language` for every row, as the primary source's language, not the
   review's. Counting that column is a result in itself.
2. Where only a review states the reason, mark the row `needs full text` rather
   than coding from the review. A review's account of why something was dropped
   is secondary evidence, and several of these reviews imply a reason — through
   what their derivative programmes are trying to fix — without ever stating one.
   Inferring from that is how a scoping review turns into a story.

## Screening

Three passes, each narrower, each recording what it cut.

**Pass 1 — structural.** A rules file applied mechanically: no model, no
reading, no judgment. Window, discovery signals, and exclusions for
clinical-only papers, pure methodology, and compounds still in everyday use.
Deterministic, so anyone rerunning it with the same rules version lands on the
same set. Recall-first: a record is excluded only on an explicit signal, and a
record matching nothing is kept. Two ordering rules matter and are tested:

- A compound already in the extraction table is never excluded, whatever else
  the record says. This is what stops a later rules edit from quietly dropping a
  candidate. The 1958 Soviet paper *Clinical study of albomycin, colimycin and
  terramycin* reads as a clinical report and would otherwise be cut.
- A discovery signal outranks the in-use-compound exclusion, so a paper on
  isolating a new compound survives even when it names streptomycin as a
  comparator.

**Pass 2 — reading.** Does the record name a specific compound, and is there any
sign of development stopping or never starting. From 1966 there is an abstract
to judge. Before 1966 there is a title and the MeSH terms, so the only possible
output is *plausible* or *not*, flagged for a person — never a coded reason.

**Pass 3 — full text.** A few hundred papers, read properly, coded against the
vocabulary.

Every pass writes its decisions to the repository as it goes: `pmid`, decision,
reason, and the rules version. That record is the paper's flow diagram, and it
is what makes the method rerunnable rather than a set of conclusions to take on
trust.

### What is not yet known

The claim that pass 1 cuts 187,815 to roughly 20,000–40,000 is an estimate and
has not been run. Because the rules are deliberately loose, the kept fraction
may be far higher. If it is, the response is to tighten the rules and rerun —
not to start reading — and to report both numbers.
