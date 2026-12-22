# Prior-review search • 2026-12-22

Does a review systematically map shelved or abandoned antibacterial compounds
**and** the reasons development stopped? A patient stopping treatment, a trial
stopping recruitment and a review itself being discontinued are different events.

| Source and query | Returned | Screened | Clear matches | Unclear |
| --- | ---: | ---: | ---: | ---: |
| PubMed ESearch then EFetch, `(scoping review OR systematic review) AND (abandoned OR discontinued OR shelved OR unexploited) AND antibiotics` | 376 | 376 | 0 | 0 |
| [OSF public registrations](https://api.osf.io/v2/registrations/?filter%5Btitle%5D=antibiotic), `filter[title]=antibiotic`, pages 1–4 at 100/page | 304 | 304 | 0 | 2 |
| [PROSPERO](https://www.crd.york.ac.uk/PROSPERO/search), all fields, `(antibiotic* OR antibacterial*) AND (abandoned OR shelved OR unexploited OR discontinued) AND (rediscovery OR "drug development" OR "antibiotic development")` | 1 | 1 | 0 | 0 |

The original second PubMed query, `revisiting unexploited antibiotics historical reasons development discontinued review`, returned zero in the initial log. It was not used as confirmation.

This was an AI-assisted, automated metadata screen with focused follow-up.
It was not independent human screening or full-text review. The original log
saved no ID list. The rerun reproduced its count, which cannot prove identical membership.
All 376 IDs reconciled, including book records 42475455 and 33085409.
For the former we used BookTitle. The only missing abstract was a correction (42601786).

We searched titles and available abstracts or OSF descriptions for historical
or development signals. We retained missing-text records for title inspection.
We inspected flagged titles and followed up plausible cases against the scope
rule above. The low-sensitivity first step may miss synonyms. The search cannot
establish priority. To repeat the triage, apply this case-insensitive regular
expression or retain when abstract/description is missing (44 PubMed, 27 OSF).

```
abandon|shelv|unexploit|rediscover|pipeline|repurpos|discover|development of (?:new )?(?:drug|antibiotic|antimicrobial)|(?:drug|antibiotic|pharmaceutical|clinical) development|forgotten|revisit|withdrawn drugs|discontinued (?:agents|drug|compound|antibiotic)|histor(?:y|ical)|neglected|obsolete|reviv|reintroduc|market withdrawal|old antibiotics|disused
```

- PMID 16507149 synthesizes polymyxin toxicity. PMID 27956267 covers clinical use of one agent. Neither maps historical reasons across shelved programmes. PMID 38949476 concerns treatment discontinuation.
- OSF zj2v4 maps testing context. [vdc8n](https://osf.io/vdc8n/) and [5hc2y](https://osf.io/5hc2y/) share an ambiguous title and have no description. Their registration summaries describe releases. Keep them unresolved pending document inspection. Seven OSF descriptions were missing in all.
- PROSPERO CRD42025649410 concerns AI tools for antimicrobial resistance. Its discontinued status concerns the review itself.

Membership checksums (SHA-256 of lexicographically sorted IDs, LF after each):

- PubMed `060e55279ca964d6e6bace086380220e5823cd38e6cfc8727aa54a1bbb2be7f5`
- OSF `ef2e5ae23126f09b506f94037ff1cfa4e305a4bf692746bfc41b7879570af286`

**Defensible statement.** These targeted searches identified no clear equivalent
in accessible metadata. Two records remain unresolved. The query vocabulary,
single OSF title filter, restricted PROSPERO search and automated screening
leave substantial scope for missed work. We make no claim to be first.
