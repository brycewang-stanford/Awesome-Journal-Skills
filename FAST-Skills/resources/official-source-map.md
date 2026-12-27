# Official Source Map - USENIX FAST

Access date: 2026-07-09; USENIX pages **re-verified 2026-12-27** by direct fetch.

**Edition status, checked 2026-12-27.** FAST '27 (25th, Renton, WA, February 23-25, 2027) has
decided both rounds; its Fall final papers are due January 26, 2027. The next open target is
**FAST '28** (26th, Grand Hyatt Seattle, Seattle, WA, February 28 - March 1, 2028). Its call,
titled "**Preliminary** Call for Papers", is published, and the machine-readable block at the end
compiles **FAST '28** rules. Reopen that page before submitting: a preliminary call can change.

This map records the official and cross-check sources used for FAST-specific facts in this pack.
FAST is the **USENIX Conference on File and Storage Technologies**, the USENIX-run flagship for
file-system, SSD/NVM, key-value-store, and storage-reliability research. Its proceedings are
published open access by USENIX (not ACM or IEEE), review is USENIX **double-blind**, and the
calendar runs **two submission deadlines a year** (a Spring and a Fall deadline). Reopen the
current-cycle Call for Papers, the Important Dates block, the Call for Artifacts, and the USENIX
templates page before giving submission-ready advice.

## Access method note

**Updated 2026-12-27:** all `usenix.org` pages in the table marked "re-read 2026-12-27" were fetched
directly (HTTP 200) and read in full. https://www.usenix.org/conference/fast27/double-blind-guidance
returns 404, so the FAST '26 guidance is still the newest one. The paragraph below records the
original 2026-07-09 method.

Direct fetches of `usenix.org` and `dl.acm.org` returned **HTTP 403 / blocked CONNECT** from the
verification gateway on 2026-07-09 (the standard egress block in this build sandbox). Official
pages were therefore read through **WebSearch renderings of the exact USENIX URLs** and
cross-checked against **dblp** (the `conf/fast` stream and per-year proceedings pages), the **ACM
Digital Library** mirror of the USENIX FAST proceedings, and the USENIX HotCRP submission sites.
Facts that could not be pinned to at least two independent surfaces were labeled as open. Note a
name collision to avoid: "FAST" is also an IEEE/other-community acronym in several fields; every
fact here derives specifically from the **USENIX** File and Storage Technologies conference
(`usenix.org/conference/fastNN`, dblp `conf/fast`).

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://www.usenix.org/conference/fast26/call-for-papers | FAST '26 (24th) identity, two deadlines, double-blind review, one-shot revision, shepherding, page limits, USENIX template | 2026-07-09; re-read 2026-12-27 |
| 2 | https://www.usenix.org/conference/fast26 | FAST '26 home: Feb 24-26, 2026, Hyatt Regency Santa Clara, Santa Clara, CA | 2026-07-09; re-read 2026-12-27 |
| 3 | https://www.usenix.org/conference/fast27/call-for-papers | FAST '27 (25th) research call: two deadlines (Spring 17 Mar 2026, Fall 15 Sep 2026 AoE), author-response windows, notification and final-file dates, 12-page long / 6-page short limits excluding references; also, on re-reading: 1000-word response cap, no separate abstract deadline, early rejection, resubmission rules, Program Co-Chairs George Amvrosiadis and Peter Macko, AEC Co-Chairs Bingzhe Li and Erci Xu | 2026-07-09; re-read 2026-12-27 |
| 3a | https://www.usenix.org/conference/fast28/call-for-papers | FAST '28 (26th) **preliminary** call: Spring 16 Mar 2027 and Fall 7 Sep 2027 (23:59 AoE), response, notification and final-file dates, 12/6-page limits, author cap of 4, generative-AI rule, one-shot revision for the Spring cycle, in-person presentation, Program Co-Chairs Ali R. Butt and Danny Harnik | 2026-12-27 |
| 3b | https://www.usenix.org/conference/fast27/instructions-presenters | FAST '27 final-paper instructions: at most 12 pages (long) or 6 pages (short) excluding references, page numbers suppressed, US letter, fonts embedded, consent-to-publish form | 2026-12-27 |
| 3c | https://www.usenix.org/conference/fast26/instructions-presenters | FAST '26 final-paper instructions: 13 pages (long) or 7 pages (short) excluding references | 2026-12-27 |
| 3d | https://www.usenix.org/conferences/author-resources/paper-templates | USENIX LaTeX and Word templates; the linked style file sets the 0.33-inch column gap | 2026-12-27 |
| 3e | https://www.usenix.org/conferences/authorship-policy | USENIX Authorship Policy (June 29, 2026): authorship criteria, pseudonymous authorship, AI may not be an author, and no USENIX-wide rule on AI use beyond each call | 2026-12-27 |
| 3f | https://www.usenix.org/supporter-program | USENIX does not charge authors fees to publish | 2026-12-27 |
| 4 | https://www.usenix.org/conference/fast27 | FAST '27 home: Feb 23-25, 2027, Hyatt Regency Lake Washington, **Renton, WA** (this map wrongly said Santa Clara until 2026-12-27) | 2026-07-09; re-read 2026-12-27 |
| 5 | https://www.usenix.org/conference/fast26/double-blind-guidance | FAST double-blind submission and reviewing guidance (anonymize PDF and references; refer to own prior work in the third person); posting on arXiv is acceptable, pushing the work to PC members is not | 2026-07-09; re-read 2026-12-27 |
| 6 | https://www.usenix.org/conference/fast27/call-for-artifacts | FAST '27 Call for Artifacts: AEC process, USENIX badges, artifact appendix (up to two pages), post-acceptance timing, single-blind evaluation; Fall artifacts due 17 Dec 2026, decisions 21 Jan 2027 | 2026-07-09; re-read 2026-12-27 |
| 7 | https://fast27spring.usenix.hotcrp.com/ and https://fast27fall.usenix.hotcrp.com/ | FAST '27 HotCRP sites; their front pages state 17 of 92 Spring and 40 of 260 Fall submissions accepted | 2026-07-09; re-read 2026-12-27 |
| 8 | https://www.usenix.org/conferences/test-of-time-awards | USENIX Test of Time Awards: FAST honors a paper published 10+ years earlier (e.g. F2FS and SHARDS, both FAST '15) | 2026-07-09; re-read 2026-12-27 |
| 9 | https://www.usenix.org/conferences/best-papers | USENIX Best Paper Awards, including FAST (e.g. Skylight, FAST '15). The FAST '16 awards went to "Optimizing Every Operation in a Write-optimized File System" and "Environmental Conditions and Disk Reliability in Free-cooled Datacenters", not to WiscKey as this map said until 2026-12-28 | 2026-07-09; re-read 2026-12-28 |
| 10 | https://dblp.org/db/conf/fast/index.html | dblp FAST proceedings stream, used for exemplar verification and to cross-check the per-year table of contents | 2026-07-09 |

## Verified facts used in skills (FAST '26, '27 and '28)

- **FAST '26 is the 24th USENIX Conference on File and Storage Technologies**, held at the Hyatt
  Regency Santa Clara, Santa Clara, CA, **February 24-26, 2026**. It ran **two submission
  deadlines** (a Spring deadline, 18 March 2025, and a Fall deadline, 16 September 2025, both
  23:59 AoE) and introduced **one-shot revisions** into the FAST decision set (sources 1-2). This
  edition has concluded.
- **FAST '27 is the 25th edition**, **February 23-25, 2027**, Hyatt Regency Lake
  Washington, Renton, WA. It also runs **two deadlines** (source 3):
  - **Spring:** submissions 17 March 2026; author-response 18-20 May 2026; notification 4 June
    2026; final files 28 July 2026 — all 23:59 AoE where a time applies.
  - **Fall:** submissions 15 September 2026; author-response 17-19 November 2026; notification 8
    December 2026; final files 26 January 2027.
  Both rounds are decided as of 2026-12-27.
- **FAST '28 is the 26th edition**, **February 28 - March 1, 2028**, Grand Hyatt Seattle, Seattle, WA
  (source 3a, preliminary call):
  - **Spring:** submissions 16 March 2027; author response 17-19 May 2027; notification 3 June 2027;
    final files 27 July 2027.
  - **Fall:** submissions 7 September 2027; author response 15-17 November 2027; notification 7
    December 2027; final files 25 January 2028.
  The submission form was not yet open on 2026-12-27. There is **no separate abstract deadline**.
- **New in the FAST '28 call:** an individual may be an author on at most 4 submissions; the author
  list cannot change after submission; papers produced entirely or substantively by generative AI are
  not allowed and AI-writing an entire section is a violation, while AI help with grammar and clarity
  is encouraged; accepted papers must be presented in person (source 3a).
- **Page limits (verify per cycle):** a complete submission is **at most 12 pages for a long paper
  and 6 pages for a short paper, excluding references** (references do not count and are not
  capped). The limit covers the complete submission, so an in-paper appendix counts. FAST '27 **final
  papers have the same 12 / 6 limit** (source 3b); the 13 / 7 allowance this map used to report was
  FAST '26 only (source 3c). FAST '28 has not published a final-paper limit. Supplemental material is
  one optional, separate, anonymized PDF without a page limit that reviewers need not read. Format is the **USENIX two-column template**, 10-point on 12-point leading, 7" x 9"
  text block, 0.33" inter-column gap, US-letter (sources 1, 3, 3a, 3d). Short and deployed-systems
  papers carry the title prefixes "Short Paper: " and "Deployed System: ".
- **Review is USENIX double-blind:** authors anonymize the PDF and references and refer to their
  own prior work in the third person; the program committee reviews (assisted by outside referees),
  and there is an optional **author-response (rebuttal) period** before notification with a **hard
  limit of 1000 words**; new experiments and data are allowed only in response to a reviewer's request
  (sources 3, 3a, 5). Deployed-systems papers may name the product or company, not the authors.
  arXiv, technical reports and talks are permitted but must be disclosed to the chairs in the form.
- **Decision categories include one-shot revision.** Every accepted paper is **shepherded** by a PC member
  (light, bounded fixes). Between accept and reject sits the **one-shot revision** (a heavier
  revise-and-resubmit whose instructions may require running specific additional experiments). A
  one-shot revision is resubmitted at the *subsequent* deadline and can then only be accepted or
  rejected — not revised again, which is what makes it "one-shot." During revision the paper is
  still under review at FAST and may not be submitted elsewhere (sources 1, 3, 3a). The FAST '28 call
  offers the revise decision to Spring papers, resubmitted in the Fall. A Spring **reject** may not be
  resubmitted to the same edition's Fall deadline.
- **Publication is open access by USENIX:** the full proceedings and presentation slides are free
  and public; there is **no APC** and no paywall (source 3f). Each accepted paper needs one
  author registration at the full, non-student price (sources 3, 3a).
- **Artifact evaluation is separate and post-acceptance.** An Artifact Evaluation Committee (AEC)
  awards up to three USENIX badges — **Artifacts Available**, **Artifacts Functional**, and
  **Results Reproduced** — shown on the paper's first page and the USENIX site, with an artifact
  appendix (source 6).
- **Awards:** FAST gives **Best Paper** award(s) each year and a **Test of Time Award** honoring a
  FAST paper published at least ten years earlier (sources 8-9).

## The two-deadline USENIX model (honest reading of the cycle question)

FAST's identity as a USENIX systems conference means the reviewing machinery differs sharply from
an ACM/IEEE flagship: open-access USENIX proceedings, USENIX double-blind norms, a rebuttal, PC
shepherding, and — distinctively — a **one-shot revision** track that spans the two deadlines
within a review year. A paper that misses the Spring deadline, or receives a one-shot revision there,
has a *second* on-ramp at the Fall deadline of the same conference (a Spring reject does not), which changes calendar strategy relative to a
single-annual-deadline venue. Whether a given edition posts one deadline or two, and the exact
author-response and revision mechanics, are decided per cycle — **verify the current Important
Dates block and CFP before advising**, and never carry a previous year's cadence forward.

## No editor-in-chief; no APC

FAST has **no standing editor-in-chief**; the rotating leadership is the per-edition Program
Co-Chairs and the program committee appointed by USENIX. USENIX proceedings are **open access with
no article-processing charge**; the cost model is conference registration, and at least one author
presents the accepted paper.

## Still cycle-volatile (verify every year)

- Number of submission deadlines (one vs. two), all dates, and AoE cutoffs.
- Exact page limits and which USENIX template revision is required (12 long / 6 short for
  FAST '27 and '28 submissions; the FAST '28 call states no final-paper limit, read 2026-12-27).
- One-shot-revision and shepherding mechanics, response-letter format, and cross-deadline
  resubmission rules.
- Artifact-evaluation timing and badge set for FAST '28: not published;
  https://www.usenix.org/conference/fast28/call-for-artifacts returns 404 (2026-12-27). Recheck.
- FAST '28 program committee and AEC rosters: not published. The call (source 3a) lists the program
  committee as "TBA" and names no AEC (2026-12-27). Recheck.
- The generative-AI wording, which is new in the preliminary FAST '28 call and states no disclosure
  duty.
- Settled 2026-12-27: FAST '27 AE is single-blind; the FAST '27 chairs are in source 3; the FAST '27
  venue is Renton, WA.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "USENIX FAST '28",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 12, "source": "https://www.usenix.org/conference/fast28/call-for-papers", "note": "FAST '28 preliminary call (Spring deadline 2027-03-16), long papers, references excluded, everything else counts; short papers 6 pages"},
    "page_limit_includes_references": {"value": false, "source": "https://www.usenix.org/conference/fast28/call-for-papers"},
    "review_mode": {"value": "double-blind", "source": "https://www.usenix.org/conference/fast28/call-for-papers", "note": "deployed-systems papers may name the product or company but not the authors"},
    "template": {"value": "USENIX two-column template: US letter, 10-point Times Roman on 12-point leading, 7 x 9 in text block; references not in a smaller font", "source": "https://www.usenix.org/conference/fast28/call-for-papers"},
    "file_format": {"value": "PDF via the submission form", "source": "https://www.usenix.org/conference/fast28/call-for-papers"},
    "portal": {"value": "USENIX HotCRP, one site per deadline; the FAST '28 form was not open on 2026-12-27; no separate abstract deadline; at most 4 submissions per author", "source": "https://www.usenix.org/conference/fast28/call-for-papers"},
    "supplement_policy": {"value": "optional single separate PDF without a page limit; reviewers are not required to read it", "source": "https://www.usenix.org/conference/fast28/call-for-papers"},
    "anonymized_supplement_required": {"value": true, "source": "https://www.usenix.org/conference/fast28/call-for-papers"},
    "preprint_policy": {"value": "arXiv, technical reports and talks permitted but must be disclosed to the chairs in the submission form", "source": "https://www.usenix.org/conference/fast28/call-for-papers"},
    "llm_policy": {"value": "no papers produced entirely or substantively by generative AI; AI-writing an entire section is a violation; AI help with grammar and clarity of human-written text is encouraged", "source": "https://www.usenix.org/conference/fast28/call-for-papers", "note": "the call states no disclosure requirement"},
    "apc": {"value": "none; USENIX charges authors no publication fee and proceedings are open access", "source": "https://www.usenix.org/supporter-program"},
    "data_code_policy": {"value": null, "note": "the FAST '28 call values accompanying artifacts but states no data or code requirement, and no FAST '28 Call for Artifacts is published as of 2026-12-27"},
    "required_statements": {"value": null, "note": "the FAST '28 preliminary call requires no in-manuscript statement as of 2026-12-27"},
    "title_words_max": {"value": null, "note": "no title length stated; short papers must prefix the title with 'Short Paper: ' and deployed-systems papers with 'Deployed System: '"},
    "abstract_words_max": {"value": null, "note": "not stated on the official pages as of 2026-12-27"}
  }
}
```
