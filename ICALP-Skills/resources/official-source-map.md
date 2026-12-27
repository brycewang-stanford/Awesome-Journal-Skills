# Official Source Map - ICALP (EATCS)

Access date: 2026-12-27 (sources that keep an older date in the tables were not re-read). ICALP 2027
home, Track A call, Track B round-2 and round-1 calls, accepted papers, workshops, committees and
HotCRP sites, and the ICALP 2026 proceedings preface, were read on 2026-12-27 by direct fetch
(HTTP 200).

**Edition status, checked 2026-12-27.** The live edition is **ICALP 2027**, the 54th EATCS
International Colloquium on Automata, Languages, and Programming, **Kraków, Poland, July 5-9,
2027**, hosted by Jagiellonian University and the Polish Mathematical Society (PTM), planned as an
in-person event. The site moved to `2027.icalp.org`; the `icalp.uj.edu.pl` addresses redirect there.
**Both February calls are published**: Track A (its only round) and Track B round 2 close on
**February 10, 2027 (AoE)** and notify on **April 20, 2027**; Track B has a rebuttal on **April 1-5,
2027**. Track B round 1 (submissions September 15, 2026; notification December 8, 2026) is closed. A
paper may go to one Track B round only, and a round-1 rejection cannot be resubmitted to round 2.
ICALP 2026 (53rd, Royal Holloway, July 7-10, 2026) has met; its rows are kept as labelled history.

**What changed since the 2026-11-24 check.** The Track A call and the February dates are posted; every
paper needs an **AI methodology section**; authors must permit **AI-assisted reviewing** (round 1
barred reviewers from external AI tools, and its page is now marked obsolete); a **fractional
submission cap** of 2.5 per author and track and an author **reviewing duty** are new; and the PC
chairs now see author names.

**Correction made on 2026-11-24.** Earlier versions of this pack stated a "15-page extended
abstract" limit for ICALP 2026. That was the **ICALP 2025** rule. The ICALP 2026 call (TYPES-announce
posting, now read directly) and both ICALP 2027 calls say **"There is no page limit"**:
authors are encouraged to submit the full version, the first **ten** pages after the title page must
present the merits, main contributions and key technical ideas, and anything beyond the abstract,
references and those ten pages is read at the committee's discretion. The pack has been corrected
throughout.

This map records the official and cross-check sources used for ICALP-specific facts in this
pack. ICALP is the main annual conference of the **European Association for Theoretical Computer
Science (EATCS)**; its proceedings appear open-access in **LIPIcs** (Leibniz International
Proceedings in Informatics, Schloss Dagstuhl). ICALP has a **two-track** structure — Track A
(Algorithms, Complexity and Games) and Track B (Automata, Logic, Semantics and Theory of
Programming). Reopen the current-cycle call, the dates on the edition site, and the LIPIcs author
instructions before giving submission-ready advice.

## Access method note

On **2026-12-27** the ICALP 2027 site (now `2027.icalp.org`), both ICALP 2027 HotCRP sites (now
`icalp27-a` and `icalp27-b.hotcrp.com`) and the LIPIcs Volume 374 front matter (PDF) loaded by direct
fetch. The LIPIcs author instructions (`submission.dagstuhl.de`) did not answer (connection failure),
so nothing here rests on them. On **2026-11-24** the same ICALP 2027 pages, the
ICALP 2026 site (`icalppodcspaa2026.cs.rhul.ac.uk`), the TYPES-announce archive, the DMANET blog,
the ICALP 2025 submission guidelines and eatcs.org all loaded by direct fetch (curl, HTTP 200). On
2026-07-09 (the original pass) several of these hosts returned **HTTP 403** to the verification
gateway and were read through search-engine renderings, cross-checked against **dblp** and the
**LIPIcs/DROPS** volume (`LIPIcs.ICALP.2026`). No fact in this map is unconfirmed as of 2026-12-27;
items the official pages do not state are listed below as such.

Naming note: ICALP is *not* a US theory venue. It is EATCS's European flagship; do not conflate its
calendar, format, or review model with STOC, FOCS, or SODA (ACM/SIAM venues with their own rules).

## Primary official sources (ICALP 2027)

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://2027.icalp.org/track-b/ | Track B **round 2** call: submission February 10, 2027 (AoE), rebuttal April 1-5, 2027, author notification April 20, 2027. Anonymous submission; author names visible to the PC chairs, may be supplied during the discussion when required, and shown to the PC after decisions; preprints under the authors' names allowed. Title page with title and abstract; **no page limit**, full version encouraged; merits within the first **ten** pages after the title page; proofs required; the rest read at the committee's discretion; readable fonts (e.g. **11**-point), single column, ample spacing (e.g. 1-inch margins); pdflatex or similar mandatory; **LIPIcs class recommended**. **Cap:** a paper with k authors counts 1/k per author, at most 2.5 per author, per track; round-1 submissions do not count. Rebuttal to initial reviews; optional short online conversation. Authors expected to contribute to reviewing. One round per paper; round-1 rejects not resubmittable. AI tools allowed for authors, PC and reviewers; authors must permit AI-assisted reviewing; **AI methodology section in all papers**. No prior publication, no simultaneous submission. One author registers, talks in person. Student-only papers marked. LIPIcs style for accepted papers. | 2026-12-27 |
| 2 | https://2027.icalp.org/track-a/ | Track A call: submission February 10, 2027 (AoE), author notification April 20, 2027, **no rebuttal listed**; the committee may contact authors to clarify a question or resolve a misunderstanding, and may invite them to an optional short online conversation. Same anonymity, no-page-limit, ten-page, proof, cap (2.5), reviewing-duty, AI and attendance rules as source 1; the LIPIcs class is not mentioned. HotCRP server "will be announced before submissions open". | 2026-12-27 |
| 3 | https://2027.icalp.org/home/ | ICALP 2027 in Kraków, July 5-9, 2027, hosted by Jagiellonian University and PTM; ICALP as EATCS's flagship conference and annual meeting; two main tracks; recent editions London 2026, Aarhus 2025, Tallinn 2024. | 2026-12-27 |
| 4 | https://2027.icalp.org/committees/ | Track A co-chairs Saket Saurabh (IMSc Chennai) and Jukka Suomela (Aalto University), "Other members TBA"; Track B co-chairs Manuel Bodirsky (TU Dresden) and Ichiro Hasuo (NII) with a full PC list (also "Other members TBA"); Workshops Piotr Micek and Bartosz Walczak; Proceedings Chair Gabriele Puppis (Udine); organizers Jakub Kozik, Marcin Kozik (Jagiellonian), Armen Edigarian (PTM). | 2026-12-27 |
| 5 | https://icalp27-a.hotcrp.com/ | ICALP 2027 Track A HotCRP; submissions closed (not yet open); its public PC page lists only the two co-chairs. | 2026-12-27 |
| 6 | https://icalp27-b.hotcrp.com/ | HotCRP of Track B round 1 ("Selection Closed"): **29 of 110 submissions accepted**. | 2026-12-27 |
| 7 | https://2027.icalp.org/track-b/round-1/ | Closed round-1 call, marked obsolete: submissions September 15, 2026, rebuttal November 5-9, 2026, notification December 8, 2026; camera-ready and early registration "TBA"; its older AI rules (disclose AI use; no external AI tools for reviewers) do not apply to round 2. | 2026-12-27 |
| 8 | https://2027.icalp.org/accepted-papers/ | Accepted papers of Track B round 1. | 2026-12-27 |
| 9 | https://2027.icalp.org/workshops/ | Workshop day July 4, 2027; proposals due February 22, 2027 (AoE), notification March 1, 2027. | 2026-12-27 |
| 10 | http://dmatheorynet.blogspot.com/2026/05/dmanet-icalp-2027-track-b-two-round.html | DMANET announcement (May 4, 2026) of the Track B two-round process. | 2026-11-24 |

## ICALP 2026 and earlier sources (history and cross-checks)

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 11 | https://icalppodcspaa2026.cs.rhul.ac.uk/icalp/ | ICALP 2026 identity: 53rd EATCS ICALP, July 7-10, 2026 (workshops July 6); abstract registration February 3, 2026, submission February 6, 2026, Track B rebuttal March 21-24, 2026 (Track A contacted only on correctness issues), notification April 20, 2026, camera-ready May 11, 2026; LIPIcs. | 2026-07-09; re-read 2026-11-24 |
| 12 | https://lists.seas.upenn.edu/pipermail/types-announce/2025/012199.html | ICALP 2026 Call for Papers (TYPES-announce, Michael Benedikt, Nov 21, 2025): Royal Holloway, co-located with PODC and SPAA; dates; HotCRP servers `icalp26-a.hotcrp.com` / `icalp26-b.hotcrp.com`; **no page limit**, full version encouraged, first ten pages after the title page carry the merits; 11-point single-column format; lightweight double-blind; no simultaneous submission; awards (EATCS, Presburger, Distinguished Dissertation, best and best student papers per track); PC chairs Track A Sayan Bhattacharya and Danupon Nanongkai, Track B Michael Benedikt. | 2026-07-09; re-read directly 2026-11-24 |
| 13 | https://dmatheorynet.blogspot.com/2025/12/dmanet-icalp-2026-call-for-papers.html (DMANET ICALP 2026 CFP posting; the previously cited `dmanet-icalp-2025-12-icalp-2026-call.html` slug returns 404, re-read 2026-11-23) | Cross-rendering of the ICALP 2026 CFP: Track A/B scope, Track B rebuttal 21-24 Mar 2026, dates, PC chairs. | 2026-07-09; re-read 2026-11-23 |
| 14 | https://conferences.au.dk/icalp2025/submission-guidelines | ICALP 2025 guidelines: extended abstract of no more than **15** pages excluding references and a clearly labelled appendix, LIPIcs class optional, strict page limit — the rule ICALP dropped from 2026 on. | 2026-07-09; re-read 2026-11-24 |
| 15 | https://drops.dagstuhl.de/entities/series/LIPICs | LIPIcs series home: open-access Dagstuhl proceedings; the `lipics-v2021` document class. | 2026-07-09 |
| 16 | https://dblp.org/db/conf/icalp/icalp2026.html | dblp ICALP 2026 record; LIPIcs ICALP 2026 volume, proceedings editors. | 2026-07-09 |
| 17 | https://www.eatcs.org/index.php/international-colloquium | EATCS ICALP series page: ICALP as EATCS's flagship conference and annual meeting, Track A/B split, EATCS Award / best paper / best student paper / Presburger / Distinguished Dissertation awards at ICALP, Gödel Prize ceremony alternating between ICALP and STOC, LIPIcs since 2015. | 2026-07-09; re-read 2026-11-24 |
| 18 | https://www.sigact.org/prizes/g%C3%B6del.html + https://eatcs.org/index.php/goedel-prize | Gödel Prize (jointly EATCS/ACM SIGACT), presented alternately at ICALP and STOC. | 2026-07-09 |
| 19 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.0/LIPIcs.ICALP.2026.0.pdf | LIPIcs Volume 374 front matter, preface: ICALP 2026 received **628** eligible submissions (Track A 523, Track B 105) and accepted **190** (Track A 155, Track B 35). | 2026-12-27 |

## Verified ICALP 2027 facts used in skills

- **ICALP 2027 is the 54th EATCS ICALP**, **Kraków, Poland, July 5-9, 2027**, hosted by
  Jagiellonian University and PTM, in person (sources 1-4).
- **Two tracks:** Track A — Algorithms, Complexity and Games; Track B — Automata, Logic, Semantics
  and Theory of Programming (sources 1, 2, 17).
- **Calendar:** Track A and Track B round 2 — submission **10 February 2027** (AoE), notification
  **20 April 2027**; Track B round-2 rebuttal **1-5 April 2027** (sources 1, 2). Track B round 1 —
  submissions 15 September 2026, rebuttal 5-9 November 2026, notification 8 December 2026, closed
  (source 7). Workshop day July 4; conference July 5-9, 2027.
- **Submission format (both calls):** title page (title and abstract, no author names); **no page
  limit**; full version encouraged; first **ten** pages after the title page must present merits,
  contributions and key ideas; the rest read at the committee's discretion; readable fonts (e.g.
  11-point), single column, ample spacing; pdflatex or similar mandatory. The LIPIcs class is
  **recommended for Track B**; the Track A call does not mention it (sources 1, 2).
- **Submission cap:** a paper with k authors counts 1/k toward each author; the total per author is at
  most **2.5**, separately for each track, PC members included (sources 1, 2).
- **Reviewing duty:** authors are expected to contribute to reviewing in proportion to their
  submissions; an unjustified failure or very low-quality reviews risk rejection (sources 1, 2).
- **Review:** anonymous submission, names visible to the PC chairs. **Track B has a rebuttal** in each
  round. **Track A has none**: the committee may contact authors for clarification. Both tracks may use
  an optional short online conversation (sources 1, 2).
- **No prior publication and no simultaneous submission** to a conference or a journal; preprints do
  not count and are encouraged (sources 1, 2).
- **AI:** every paper must include an **AI methodology section**, stating how AI tools were used or that
  none were. Authors must permit AI-assisted reviewing, third-party services included. Authors stay
  fully responsible for the content (sources 1, 2).
- **Publication:** LIPIcs, open access; accepted papers must follow the LIPIcs style (sources 1, 15).
- **Chairs:** Track A Saket Saurabh and Jukka Suomela; Track B Manuel Bodirsky and Ichiro Hasuo;
  Proceedings Chair Gabriele Puppis (source 4).
- **Awards:** best paper and best student paper per track (student-only papers marked at
  submission); EATCS Award, Presburger Award, EATCS Distinguished Dissertation Award at ICALP;
  Gödel Prize alternates between ICALP and STOC (sources 1, 2, 17, 18).
- **Selectivity:** Track B round 1 accepted **29 of 110** (source 6).

## ICALP 2026 facts (history)

- 53rd ICALP, Royal Holloway, University of London (Egham, UK), July 7-10, 2026 (workshops July 6),
  co-located with PODC and SPAA. Abstract registration 3 February 2026, submission 6 February 2026,
  Track B rebuttal 21-24 March 2026, notification 20 April 2026, camera-ready 11 May 2026.
  PC chairs Track A Sayan Bhattacharya and Danupon Nanongkai, Track B Michael Benedikt (sources 11, 12).
- **190 of 628** submissions accepted: Track A 155 of 523, Track B 35 of 105 (source 19).

## The pure-theory model (why there is no artifact evaluation)

ICALP is a **pure theoretical-computer-science venue**. There is **no artifact-evaluation track and
no ACM/IEEE-style badge scheme** — the paper *is* its proofs. The analogue of an artifact here is the
**full version**: complete, checkable proofs in the submission itself (there is no page limit) and/or
an arXiv/ECCC/HAL posting. This pack therefore adapts the usual "artifact" and "reproducibility"
skills to **proof rigor and full-version norms** rather than runnable code. A paper whose central
contribution *is* an implementation or an experiment is usually mis-routed and belongs at an
experimental-algorithms or systems venue (see `icalp-topic-selection`).

## No editor-in-chief; the LIPIcs open-access model

Like every conference in this collection, ICALP has **no standing editor-in-chief**; the rotating
analogue is the per-edition track chairs and the local Organizing Committee, under the **EATCS** and
the ICALP steering committee. LIPIcs is **open access** with no reader paywall; the cost model is
conference registration plus Dagstuhl's publication charge, and at least one author presents each
accepted paper in person.

## Not stated on the official pages (read 2026-12-27; recheck each cycle)

- **ICALP 2027 camera-ready and early-registration dates**: neither February call gives them; the closed
  round-1 page says "TBA".
- **Abstract registration**: neither February call lists a separate deadline (ICALP 2026 had one).
- **Round-2 submission servers**: "will be announced before submissions open" (both calls).
- **Full ICALP 2027 Track A PC**: the committees page lists the co-chairs and "Other members TBA".
- **LIPIcs camera-ready page allowance**: the calls state no limit for accepted papers, only that they
  must comply with the LIPIcs style.
- **Abstract length limit**: none stated.

Resolved on 2026-12-27 (removed from this list): the Track A call, the round-2 dates, Track A's author
contact model (clarification only, no rebuttal), Track A's format and AI rules (same as Track B), and the
ICALP 2026 acceptance numbers.

Resolved on 2026-11-24 (removed from this list): ICALP 2027 host and location (Kraków, July 5-9,
2027); the generative-AI disclosure policy (then the Track B round-1 call; replaced by the February calls' rules above); the ICALP
2026 camera-ready deadline (May 11, 2026); Gabriele Puppis's role (ICALP 2027 Proceedings Chair; a
proceedings editor in 2026, not a Track B chair); and the page limit (none since ICALP 2026).

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "ICALP 2027",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": null, "note": "ICALP 2027 Track A and Track B round-2 calls (and ICALP 2026): no page limit; the first ten pages after the title page must present the merits and key ideas, the rest is read at the committee's discretion."},
    "review_mode": {"value": "double-blind", "source": "https://2027.icalp.org/track-b/", "note": "both tracks: anonymous submission; author names entered in the system, visible to the PC chairs and supplied in discussion when required; preprints under the authors' names allowed"},
    "template": {"value": "title page (title, abstract, no authors); readable fonts (e.g. 11-point), single column, ample spacing (e.g. 1-inch margins); LIPIcs document class recommended (Track B call only); pdflatex or similar mandatory", "source": "https://2027.icalp.org/track-b/"},
    "portal": {"value": "HotCRP, one server per track; the February servers are announced on the calls before submissions open", "source": "https://2027.icalp.org/track-b/"},
    "supplement_policy": {"value": "no separate supplement: submit the full version (no page limit); material beyond the abstract, references and first ten pages is read at the committee's discretion", "source": "https://2027.icalp.org/track-b/"},
    "preprint_policy": {"value": "preprints encouraged on arXiv/HAL/ECCC, under the authors' names; no prior publication or simultaneous submission", "source": "https://2027.icalp.org/track-b/"},
    "llm_policy": {"value": "AI tools allowed for authors, PC members and reviewers; every paper includes an AI methodology section saying how AI was used or that none was; authors must permit AI-assisted reviewing; authors stay fully responsible", "source": "https://2027.icalp.org/track-a/", "note": "same text in the Track B round-2 call"},
    "required_statements": {"value": ["ai_use_disclosure"], "source": "https://2027.icalp.org/track-a/", "note": "AI methodology section in all papers of both tracks, even if no AI tools were used"},
    "abstract_words_max": {"value": null, "note": "not stated on the official pages as of 2026-12-27"}
  }
}
```
