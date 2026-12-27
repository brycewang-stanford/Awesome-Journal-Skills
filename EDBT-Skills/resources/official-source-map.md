# Official Source Map - EDBT

Access date: 2026-12-27 (**re-verified 2026-12-27** against the EDBT 2027 host site, the EDBT
Association site and OpenProceedings; the open items were
**re-verified 2026-12-28**; rows with
an older date were not re-read)

This map records the official and cross-check sources used for EDBT-specific facts in this pack.
EDBT is the **International Conference on Extending Database Technology** — the European database-
systems flagship, held jointly with **ICDT** (its database-theory sibling) and published
**open-access on OpenProceedings.org** rather than in the ACM Digital Library or IEEE Xplore.
Its defining mechanic is a **multiple-cycle submission model** (three cycles per year since 2022),
each carrying an in-cycle **revise-and-resubmit** round. Reopen the current EDBT/ICDT host site's
research call, the Important Dates page, the OpenProceedings volume page, and the EDBT Association
pages before giving submission-ready advice.

**State of play on 2026-12-28:** all three EDBT 2027 submission deadlines have passed; cycle 3 is
in its revision phase (revised papers due 4 January 2027). No EDBT 2028 site or call was found
(`edbticdt2028.github.io` returned 404), so there is no live EDBT submission deadline to quote.
Do not project the 2027 dates forward.

## Access method note

On 2026-12-27 `edbticdt2027.github.io`, `edbticdt2026.github.io`, `edbt.org` and the
`openproceedings.org` volume page all answered **direct fetches with HTTP 200** (the 403 recorded on
2026-07-09 no longer applies). The 2027 host site is a shell that loads fragments: the address
`?contents=EDBT_CFP.html` displays `contents/EDBT_CFP.html`, and it was the fragment that was read.
The submission template was read from the ZIP linked in the 2027 call. The bare
`openproceedings.org` home page returned only a "Preview" stub; the platform page behind it
(source 15) was read directly on 2026-12-28. Do not confuse EDBT (databases) with unrelated acronyms such as EDTM (IEEE Electron
Devices Technology and Manufacturing); no fact here derives from any non-database venue.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://edbticdt2027.github.io/ | EDBT/ICDT 2027: 30th EDBT, Lille, France, 6-9 April 2027; news items | 2026-12-27 (direct) |
| 2 | https://edbticdt2027.github.io/?contents=EDBT_CFP.html | EDBT 2027 research call: paper types, page limits, template, non-anonymous submission, artifacts, COI, submission cap, resubmission rule, all three cycles | 2026-12-27 (direct) |
| 3 | https://edbticdt2027.github.io/?contents=important_dates.html | Every EDBT 2027 and ICDT 2027 date used here | 2026-12-27 (direct) |
| 4 | https://edbticdt2027.github.io/?contents=EDBT_Reviewer_Guidelines.html | Purpose of author feedback, one-month revision, acceptance rule after revision, shepherding, reviewer AI rule | 2026-12-27 (direct) |
| 5 | https://edbticdt2027.github.io/?contents=guidelines-for-scientific-misconduct.html | Generative-AI authorship and disclosure rule; misconduct penalties | 2026-12-27 (direct) |
| 6 | https://edbticdt2027.github.io/?contents=conference_officers.html | EDBT/ICDT 2027 chairs | 2026-12-27 (direct) |
| 7 | https://edbticdt2027.github.io/?contents=call_for_IAP.html , https://edbticdt2027.github.io/?contents=call_for_demos.html , https://edbticdt2027.github.io/?contents=call_for_tutorials.html | Industrial & Application, Demo and Tutorial tracks 2027 | 2026-12-27 (direct) |
| 8 | https://drive.google.com/file/d/1dtNEVPLPNTlKm1_agOxlHWuQK-Szd8Lo/view | The EDBT 2027 LaTeX template ZIP linked from source 2: modified ACM `sigconf`, A4, ACM-Reference-Format, CC BY-NC-ND footer | 2026-12-27 (direct download) |
| 9 | https://edbt.org/ | EDBT Association: three cycles since 2022; 12-month resubmission ban; past editions, chairs, Test-of-Time Award | 2026-12-27 (direct) |
| 10 | https://openproceedings.org/html/pages/2027_edbt.html | EDBT 2027 proceedings, Volume 30: numbers, dates, ISBNs, licence | 2026-12-27 (direct) |
| 11 | https://edbticdt2026.github.io/?contents=EDBT_CFP.html | EDBT 2026 research call: same page limits, artifact rule, and all three cycles presented at the same edition | 2026-12-27 (direct) |
| 12 | https://conferences.inf.ed.ac.uk/edbticdt2022/contents/EDBT_CFP.html | EDBT 2022 research call (historical) | 2026-07-09 |
| 13 | https://dblp.org/db/conf/edbt/index.html | EDBT proceedings series; exemplar verification | 2026-07-09 |
| 14 | https://databasetheory.org/node/152 + https://easychair.org/cfp/ICDT2026 | ICDT 2026 co-located theory call — the boundary between EDBT (systems/applied) and ICDT (theory) | 2026-07-09 |
| 15 | https://openproceedings.org/html/pages/index.html | OpenProceedings platform: papers free to the public, copyright stays with the authors, licence typically CC BY-NC-ND 4.0; started by ICDT and EDBT; listed in DBLP and Google Scholar, all EDBT proceedings listed in SCOPUS; hosted by the University of Konstanz. States no charge to authors and no absence of one | 2026-12-28 (direct) |
| 16 | https://edbticdt2026.github.io/contents/registration.html | EDBT/ICDT 2026 registration (precedent): regular EUR 580 early / 680 late, student EUR 460 / 560, early rate to 20 February 2026; at least one author per paper registers early and attends; one registration per paper | 2026-12-28 (direct) |

## Verified EDBT 2027 research-track facts

- **Edition:** 30th EDBT, joint EDBT/ICDT 2027, **Lille, France, 6-9 April 2027** (source 1).
  EDBT 2026 was the 29th: Tampere, Finland, 24-27 March 2026 (source 9).
- **Paper types and limits (source 2):** regular Research papers and Experiments & Analysis papers
  at most **12 pages**; short Research papers and Vision papers at most **6 pages**. Extra pages
  are unlimited **for references only**: all other content, appendices included, must fit the
  limit. Titles start with "[Short Paper]", "[EA&B]" or "[Vision Paper]" for those types. The call
  names the study type "Experiments, Analysis & Benchmarks"; the news page announced it for the
  second and third deadlines.
- **Template (sources 2, 8):** a new **A4-based** LaTeX template, no change to fonts, margins,
  spacing or footers. It is a modified ACM `sigconf` file (`\documentclass[sigconf,review]{acmart}`
  plus `edbt-macros.tex`) with the ACM-Reference-Format bibliography style. A stock `acmart` file
  is therefore not it: that one is US-letter and carries ACM rights text.
- **Submission (source 2):** one PDF through **Microsoft CMT**
  (`https://cmt3.research.microsoft.com/EDBT2027`). Every author registers in CMT with an ORCID;
  the CMT author list must be identical to the PDF. Violating length, file type or formatting means
  desk rejection. Wrong or incomplete authorship or conflict information risks immediate rejection.
- **Review mode (source 2):** non-anonymous submissions, anonymous reviewers, i.e. **single-blind**.
  Authors must list names and affiliations.
- **Artifacts (source 2):** authors must submit supplemental material (one ZIP, or a link on a page
  without access monitoring); if they cannot, they document why during submission. The paper must
  have a section named **Artifacts** right before the references explaining access and use, or why
  there are none. That section does not count toward the limit. Experiments & Analysis papers are
  required to provide artifacts. No separate artifact-evaluation badge is described on the pages
  read.
- **Submission cap (source 2):** at most three submissions per author per cycle.
- **Three cycles, one conference (source 2):** papers accepted in **all three** rounds are presented
  at EDBT 2027. The 2026 call said the same for EDBT 2026 (source 11). This pack previously said
  the last cycle rolls to the next edition; that is wrong.
- **Resubmission:** the 2027 call says a paper rejected in any round cannot be resubmitted to the
  two subsequent rounds, so a round 2 rejection can return only in round 2 of the next year
  (source 2). The Association words it as a **12-month resubmission ban** on rejected and withdrawn
  papers in the same paper format (source 9). The 2027 round rule states no same-format exception.
- **Decisions (sources 2, 4):** submit, author feedback, accept / revise / reject, revised paper,
  accept / reject. Feedback is only for clarifying misunderstandings. Revisions get about one month,
  and a revised paper may be rejected only if a requested item was not satisfactorily done. Some
  accepted papers are shepherded.
- **After submission (source 2):** no title or authorship changes, except rare revision cases
  approved by the PC chairs.
- **Generative AI (source 5):** AI tools may not be authors; using them to create content is
  permitted but must be fully disclosed in the paper, for example in the acknowledgements. Basic
  spelling, grammar, word-processing and translation tools are exempt. Reviewers may not upload
  submissions to generative-AI tools (source 4).
- **Publication (sources 8, 10):** OpenProceedings.org, Volume 30: Number 1 on 25 July 2026 (ISBN
  978-3-89318-106-3) and Number 2 on 30 November 2026 (ISBN 978-3-89318-107-0), series ISSN
  2367-2005, **CC BY-NC-ND 4.0**; the template footer reads "Copyright held by the
  owner/author(s)".

| Cycle (2027; all 5 pm PT) | Paper | Author feedback | Notification 1 | Revised paper | Notification 2 | Camera-ready |
|---|---|---|---|---|---|---|
| 1 | 4 Feb 2026 | 19 Mar 2026 | 4 Apr 2026 | 4 May 2026 | 27 May 2026 | 10 Jun 2026 |
| 2 | 10 Jun 2026 | 23 Jul 2026 | 8 Aug 2026 | 7 Sep 2026 | 30 Sep 2026 | 14 Oct 2026 |
| 3 | 7 Oct 2026 | 19 Nov 2026 | 5 Dec 2026 | 4 Jan 2027 | 27 Jan 2027 | 10 Feb 2027 |

- **Other 2027 tracks (sources 3, 7):** Industrial & Application papers due 27 November 2026 (at
  least one author with a non-academic affiliation), at most 8 pages plus unlimited references,
  notification 29 January 2027; demonstrations
  due 27 November 2026, 4 pages including references plus a video; tutorials due 10 December 2026.
- **Chairs (source 6):** General Chairs Pierre Bourhis and Nofar Carmeli; EDBT PC Chairs Felix
  Naumann and Senjuti Basu Roy; ICDT PC Chair Stijn Vansummeren. EDBT 2026 PC Chairs: Wolfgang
  Lehner and Vanessa Braganholo (source 9). EDBT has no standing editor-in-chief.
- **Test-of-Time Award** has run since 2014 (source 9).

## Reported on 2026-07-09, not re-verified

- EDBT/ICDT 2026 workshop proceedings in CEUR-WS Vol-4192.

## Not stated or not yet published (read 2026-12-28; recheck each cycle)

- EDBT 2028 host, dates and rules: not published. `edbt.org` names EDBT 2027 as the next conference.
- EDBT 2027 registration rules and fees: not published; the registration page returns 404. The 2026
  rates and author rule are in source 16.
- EDBT 2027 camera-ready instructions: the call and the dates page give only the camera-ready dates.
  Check the acceptance letter.
- Article-processing charge: neither the call nor the OpenProceedings page mentions one; no page
  says outright that there is none.
- Settled 2026-12-27: review mode (single-blind); current page budgets; the
  short-paper category (offered, 6 pages); the artifact requirement; the 2027 host city; the chairs;
  the generative-AI rule; per-cycle feedback and revision dates.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "EDBT 2027",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 12, "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html", "note": "regular Research and Experiments & Analysis papers; short Research and Vision papers 6. Appendices count; references and the Artifacts section do not"},
    "page_limit_includes_references": {"value": false, "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html", "note": "unlimited extra pages for references only"},
    "review_mode": {"value": "single-blind", "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html", "note": "authors must list names and affiliations"},
    "template": {"value": "EDBT 2027 A4 LaTeX template (modified acmart sigconf plus edbt-macros.tex), unmodified", "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html"},
    "reference_style": {"value": "ACM-Reference-Format (as set in the EDBT 2027 template)", "source": "https://drive.google.com/file/d/1dtNEVPLPNTlKm1_agOxlHWuQK-Szd8Lo/view"},
    "file_format": {"value": "single PDF", "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html"},
    "portal": {"value": "Microsoft CMT (EDBT2027); every author registered with ORCID", "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html"},
    "data_code_policy": {"value": "a section named Artifacts right before the references is required (access and use, or why none); uncounted; Experiments & Analysis papers must provide artifacts", "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html"},
    "supplement_policy": {"value": "supplemental material (code, data, artifacts) must be submitted as one ZIP or an unmonitored link, or its absence documented at submission", "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html"},
    "anonymized_supplement_required": {"value": false, "source": "https://edbticdt2027.github.io/?contents=EDBT_CFP.html", "note": "submissions are non-anonymous; links must not monitor access, to protect reviewer anonymity"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://edbticdt2027.github.io/?contents=guidelines-for-scientific-misconduct.html", "note": "required when generative AI created content; may go in the acknowledgements"},
    "llm_policy": {"value": "generative AI cannot be an author; content creation permitted if fully disclosed in the paper; basic language and translation tools exempt", "source": "https://edbticdt2027.github.io/?contents=guidelines-for-scientific-misconduct.html"},
    "required_statements": {"value": null, "note": "the one required section is 'Artifacts', which has no matching key in this schema; see data_code_policy and check it by hand"},
    "abstract_words_max": {"value": null, "note": "not stated in the EDBT 2027 research call or template as of 2026-12-27"},
    "keywords_required": {"value": null, "note": "not stated in the call; the template carries a keywords field"},
    "preprint_policy": {"value": null, "note": "the EDBT 2027 research call has no preprint rule as of 2026-12-27"},
    "submission_fee": {"value": null, "note": "no fee is mentioned in the EDBT 2027 research call; the registration page returned 404 on 2026-12-28"},
    "apc": {"value": null, "note": "neither the EDBT 2027 call nor https://openproceedings.org/html/pages/index.html mentions a charge or states its absence (read 2026-12-28)"}
  }
}
```
