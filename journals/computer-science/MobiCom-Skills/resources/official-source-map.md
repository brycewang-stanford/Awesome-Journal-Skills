# Official Source Map - MobiCom

Access date: 2026-07-09 (MobiCom 2026 snapshot). MobiCom 2027 home page, Call for Papers, Call
for Artifacts and Organizing Committee, the `mobicom27.hotcrp.com` deadline clock, the MobiCom
2026 home page and CFP, the SIGMOBILE MobiCom landing page and the SIGMOBILE Test-of-Time page
**re-verified 2026-11-24** against the live pages (direct fetch with `curl`; the 403 block
recorded in July no longer applies to `sigmobile.org` or `hotcrp.com`). The MobiCom 2027 home page and
CFP, the HotCRP deadline page, and the MobiCom 2026 camera-ready and registration pages were read
**2026-12-28** (direct fetch).

**Edition status, checked 2026-12-28.** The live edition is **MobiCom 2027**, the **33rd**
Annual International Conference on Mobile Computing and Networking, **October 18-22, 2027,
Athens, Greece**. Its Call for Papers is published, so this pack now describes MobiCom 2027.
MobiCom 2026 (32nd, Austin, Texas, October 26-30, 2026) has met; its facts below are kept as
labelled history. MobiCom 2027 has **two submission rounds**: the **summer round** (abstracts
August 26, 2026, papers September 2, 2026, both 23:59 AoE; early-reject notification October
23, 2026; rebuttal period November 3-6, 2026; acceptance notification November 19, 2026) has
already decided, and the **winter round** dates are listed as **"TBD"** on both the home page
and the CFP on 2026-12-28 — so the next open gate has no published date yet and none is stated
in this pack.

This map records the official sources behind every MobiCom-specific fact in this pack.
MobiCom reissues its Call for Papers, deadline pair, review timeline, and artifact rules
for every edition, and the same edition runs **two submission rounds**, so a fact that was
true for one round can be stale by the next. Reopen the current `sigmobile.org/mobicom/<year>`
pages and the `mobicom<yy>.hotcrp.com/deadlines` page before giving submission-ready advice.

## Access-method note

On 2026-07-09 direct fetches of `sigmobile.org`, `mobicom26.hotcrp.com`, and `dblp.org`
returned **HTTP 403** in the verification environment, and the 2026 facts were read through
search-engine renderings of the exact official URLs. On **2026-11-24** `sigmobile.org` and
`hotcrp.com` answered direct `curl -sL` requests (HTTP 200), so every MobiCom 2027 fact below
was read from the live page text. `acm.org` (ACM's own open-access and policy pages) returned a
**Cloudflare block** on 2026-11-24, so ACM-wide pricing is cited only as the MobiCom 2027 CFP
states it. On 2026-12-28 `www.acm.org` still refused (HTTP 403), and ACM's APC waiver policy was read in
a Wayback Machine snapshot of 2026-11-11 (source 10). dblp-based exemplar checks were not repeated.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://www.sigmobile.org/mobicom/2027/ | MobiCom 2027 identity: the 33rd Annual International Conference on Mobile Computing and Networking, Oct 18-22, 2027, Athens, Greece; sponsored by ACM SIGMOBILE; "Upcoming Important Dates" with the summer round dates and the winter round "TBD"; call for artifact-evaluation committee self-nominations. | 2026-11-24 |
| 2 | https://www.sigmobile.org/mobicom/2027/cfp.html | MobiCom 2027 CFP: no separate categories for challenge, experience, or verification papers (all reviewed as regular papers); ACM Policy on Authorship governs AI use; review criteria (originality, technical soundness, significance, rigor of evaluation, impact; artifact release and discussed limitations viewed favorably); a TPC-selected subset of accepted papers gets full presentation slots, the rest lightning talks plus posters; new reciprocal reviewing (one senior "reviewing author" per submission reviews up to three submissions in the same round); summer round dates (abstract August 26, 2026 23:59 AoE; paper September 2, 2026 23:59 AoE; early reject October 23, 2026; rebuttal November 3-6, 2026; acceptance November 19, 2026) and winter round TBD; two review rounds per deadline with early notification after round 1; optional rebuttal of at most 500 words, limited to correcting factual errors or answering reviewer questions, no new experiments, data, or figures; decisions accept (conditional, then anonymous shepherding), reject (no resubmission to MobiCom until 11 months after the last MobiCom deadline it was submitted to), or one-shot revision (at most three major changes, may need more than 4-6 weeks, paper stays under review); voluntary artifact evaluation; double-blind; registration abstract of at least 100 words, "TBD" titles/abstracts desk-rejected, no deadline extensions; author list fixed at submission; at most 12 single-spaced numbered pages including figures and tables, references extra, non-bibliographic content over 12 pages not reviewed; appendices after references not counted, start on a new page with lettered sections, reviewers not required to read them; 10-point minimum font, two columns 3.33 x 9.25 inches with 0.33-inch gap, at most 55 lines per column, US letter; PDF only; no author names and no embedded hyperlinks in the PDF; file under 15 MB; `\documentclass[sigconf,10pt]{acmart}`; ORCID iDs; ACM policy on research involving human participants; workshop/poster/demo extensions with anonymous self-citation; no simultaneous submissions (arXiv not counted); anonymized supplementary links allowed, reviewers not obliged to read; preprints must not be referenced from the submission and social-media advertising is strongly discouraged; COI definitions; previous-submission summaries (required for one-shot revisions and recent MobiCom rejects within 12 months, encouraged for rejects elsewhere); 4-6-week anonymous shepherding that may require new experiments; 90-second teaser video with the camera-ready; at least one author registers and attends to present; all accepted papers considered for Best Paper; ACM open access with subsidized 2027 APCs of $500 for ACM/SIG members and $750 for non-members (authors at institutions outside ACM Open); TPC Co-Chairs Joerg Widmer and Nirupam Roy. | 2026-11-24 |
| 3 | https://mobicom27.hotcrp.com/deadlines | MobiCom 2027 summer-round HotCRP clock: registration deadline Thursday Aug 27, 2026, 7:59:59 AM EDT and submission deadline Thursday Sep 3, 2026, 7:59:59 AM EDT — the same instants as the CFP's August 26 / September 2, 2026 23:59 AoE. | 2026-11-24 |
| 4 | https://www.sigmobile.org/mobicom/ | The MobiCom series landing: the multi-deadline model adopted from the 25th MobiCom conference (2019). | 2026-11-24 |
| 5 | https://www.sigmobile.org/mobicom/2027/artifact_cfp.html | MobiCom 2027 Call for Artifacts: open to accepted and conditionally accepted papers from either round; three independent ACM badges (Artifacts Available, Artifacts Evaluated - Functional, Results Reproduced); summer round artifact submission January 17, 2027 23:59 AoE, notification February 17, 2027; winter round artifact submission July 24, 2027 23:59 AoE, notification August 24, 2027; HotCRP `mobicom27ae.hotcrp.com`; best-effort double-blind artifact review; artifact description of at most three pages; DOI from Zenodo/figshare/Dryad for the Available badge; remote access for hardware artifacts; AE Committee Co-Chairs Jiayi Meng and Shivang Aggarwal. | 2026-11-24 |
| 6 | https://www.sigmobile.org/mobicom/2027/committee.html | MobiCom 2027 General Co-Chairs Dimitrios Koutsonikolas (Northeastern University) and Symeon Papavassiliou (National Technical University of Athens); TPC Co-Chairs Joerg Widmer (IMDEA Networks Institute) and Nirupam Roy (University of Maryland, College Park). | 2026-11-24 |
| 7 | https://www.sigmobile.org/grav/awards/test-of-time-paper | SIGMOBILE Test-of-Time Paper Award: papers with sustained and significant impact on the SIGMOBILE community over at least a decade; 2026 awardees "Impact of Interference on Multi-hop Wireless Network Performance" (MobiCom 2003) and "Precise Power Delay Profiling with Commodity WiFi" (MobiCom 2015); 2025 awardee "Opportunistic Media Access for Multirate Ad Hoc Networks" (MobiCom 2002). | 2026-11-24 |
| 8 | https://dblp.org/db/conf/mobicom/ (read via search renderings) | Exemplar verification: MobiCom edition numbering, proceedings titles, author lists, and page ranges for the papers in `exemplars/library.md`, and the venue of the misattribution-trap papers. | 2026-07-09 |
| 9 | https://dl.acm.org/conference/mobicom (proceedings landings, read via renderings) | ACM Digital Library MobiCom proceedings and DOIs used to confirm exemplar venue and pages (e.g., MobiCom '13 DOI 10.1145/2500423.2500436). | 2026-07-09 |
| 10 | https://www.acm.org/publications/policies/policy-on-discretionary-open-access-apc-waivers (read as http://web.archive.org/web/20261111061204/https://www.acm.org/publications/policies/policy-on-discretionary-open-access-apc-waivers) | ACM APC waiver policy: automatic geographic waivers; financial-hardship waivers requested by the corresponding author in the eRights system after acceptance, decided by the sponsoring SIG or conference leadership; not for papers with a co-author from a for-profit company. | 2026-12-28 (Wayback snapshot of 2026-11-11; the live page returns HTTP 403) |

### MobiCom 2026 sources (history)

| # | Source URL | What it verified for the 2026 edition | Access date |
|---|---|---|---|
| H1 | https://www.sigmobile.org/mobicom/2026/ | 32nd edition, Oct 26-30, 2026, Austin, Texas, USA. | 2026-11-24 |
| H2 | https://www.sigmobile.org/mobicom/2026/cfp.html | 2026 rounds: summer abstracts August 27, 2025 and papers September 3, 2025; winter abstracts March 6, 2026 and papers March 13, 2026 (all 23:59 AoE); rebuttal of at most 500 words. The July 2026 pass read the winter dates off the HotCRP clock as "March 7 / March 14, 2026" (the same instants printed in US Eastern time); the AoE dates are March 6 / March 13. | 2026-11-24 |
| H3 | https://mobicom26.hotcrp.com/deadlines | 2026 winter-round clock printed in US Eastern time. | 2026-07-09 |
| H4 | https://www.sigmobile.org/mobicom/2025/artifact_cfp.html | 2025 artifact call with the same three ACM badges (model used before the 2027 call was published). | 2026-07-09 |
| H5 | https://www.sigmobile.org/mobicom/2026/camready.html | 2026 camera-ready: summer round February 17, 2026, winter round August 31, 2026; at most **13** pages including figures and tables, then unlimited references and appendices; `\documentclass[sigconf, 10pt]{acmart}`; title and author order final about two weeks earlier; ORCID iDs; source and PDF through HotCRP. | 2026-12-28 |
| H6 | https://www.sigmobile.org/mobicom/2026/registration.html | 2026 registration, early / regular: ACM member $1,200 / $1,350, non-member $1,400 / $1,550, student $700 / $900 (member) and $750 / $950; each main-track paper needs one non-student author registration, and one registration covers one main-track paper; author deadline September 14, 2026; only in-person fees are listed. | 2026-12-28 |

## Verified facts used in the skills (MobiCom 2027, re-verified 2026-11-24)

- MobiCom 2027 is the **33rd** ACM International Conference on Mobile Computing and
  Networking: **October 18-22, 2027, Athens, Greece** (source 1).
- MobiCom is the **ACM SIGMOBILE** flagship for mobile computing and wireless networking and
  has run a **multi-deadline model** since its 25th edition (2019) (sources 1, 4).
- MobiCom 2027 **summer round**: abstract registration **August 26, 2026**, paper submission
  **September 2, 2026** (both **23:59 AoE**; HotCRP printed them as 7:59:59 AM EDT the next
  day), early-reject notification **October 23, 2026**, rebuttal period **November 3-6,
  2026**, acceptance notification **November 19, 2026** (sources 1, 2, 3). **Winter round:
  TBD** on 2026-12-28.
- **No paper categories:** MobiCom 2027 has no separate challenge, experience, or verification
  categories; all submissions are regular papers under one set of criteria (originality,
  technical soundness, significance, rigor of evaluation, impact) (source 2).
- **Review:** two rounds per deadline; papers not advancing after round 1 get an **early
  notification with reviews**; round-2 reviews are released for an **optional rebuttal of at
  most 500 words**, entered in the submission form and limited to correcting factual errors or
  answering reviewer questions — **no new experiments, data, or figures**, and no promises of
  future work; more reviews may arrive after the rebuttal (source 2).
- **Decisions:** **accept** (initially conditional, final after anonymous shepherding that can
  last **4-6 weeks** and may require new experiments); **one-shot revision** (at most **three**
  major changes, resubmitted at the next deadline, may take more than 4-6 weeks; the paper stays
  under review at MobiCom meanwhile); **reject** (no resubmission to MobiCom until **11 months**
  after the last MobiCom deadline it was submitted to) (source 2).
- **Reciprocal reviewing (new):** each submission designates one senior **reviewing author**
  who reviews up to **three** submissions in the same round (source 2).
- **Registration abstract:** a meaningful title and an abstract of **at least 100 words**;
  "TBD" placeholders are desk-rejected; no deadline extensions; all authors declared at
  submission (source 2).
- **Format:** at most **12** single-spaced, numbered pages including figures, tables and all
  other non-bibliographic material — content beyond 12 pages is not reviewed; references extra;
  appendices after the references do not count, must start on a new page with lettered section
  numbers, and reviewers are not required to read them; font no smaller than **10** points; two
  columns 3.33 x 9.25 inches, 0.33-inch gap, at most **55** lines per column; US letter; PDF
  only; **under 15 MB**; LaTeX `\documentclass[sigconf,10pt]{acmart}`; no author names and **no
  embedded hyperlinks** in the PDF (source 2).
- **Double-blind:** names, affiliations and funding acknowledgments removed; prior work cited in
  the third person, never "reference deleted"; anonymized links to code allowed but reviewers
  need not follow them; arXiv/technical reports are not prior publication but the submission
  must not refer to them, and advertising the preprint on social media or in the press is
  strongly discouraged (source 2).
- **Previous submissions:** a one-shot revision, or a paper rejected by MobiCom within the last
  12 months, must include an anonymized summary of the prior reviewers' major concerns and how
  they were addressed; for rejects elsewhere it is encouraged (source 2).
- **Policies:** ACM Policy on Authorship (including AI use); ACM policy on research involving
  human participants and subjects; ORCID iDs for all authors; no simultaneous submissions;
  workshop/poster/demo extensions with an anonymous self-citation and a difference statement
  (source 2).
- **Accepted papers:** a **90-second teaser video** with the camera-ready; at least one author
  registers and attends to present; a TPC-chosen subset gets full talks, the rest lightning
  talks plus posters, all deemed equal; all accepted papers are considered for the Best Paper
  Award (source 2).
- **Open access and APC:** ACM publications are 100% open access; authors at institutions not
  in ACM Open pay an APC unless waived, at subsidized **2027** rates of **$500** for ACM/SIG
  members and **$750** for non-members (source 2).
- **Artifact evaluation (2027 call):** open to accepted and conditionally accepted papers;
  three independent ACM badges — Artifacts Available, Artifacts Evaluated - Functional, Results
  Reproduced; summer round artifacts due **January 17, 2027** (notification February 17,
  2027), winter round **July 24, 2027** (notification August 24, 2027); best-effort double-blind;
  artifact description at most three pages (source 5).
- **Chairs:** General Co-Chairs Dimitrios Koutsonikolas and Symeon Papavassiliou; TPC Co-Chairs
  Joerg Widmer and Nirupam Roy (source 6).
- The **SIGMOBILE Test-of-Time Paper Award** recognizes impact over at least a decade (2026
  awardees: the MobiCom 2003 interference paper and the MobiCom 2015 power-delay-profiling paper)
  (source 7).

## MobiCom 2026 (history)

- 32nd edition, Austin, Texas, October 26-30, 2026 (H1).
- Rounds: summer 2025 (abstracts August 27, papers September 3, 2025) and winter 2026
  (abstracts March 6, papers March 13, 2026), all 23:59 AoE (H2).
- Camera-ready pages: 13 including figures and tables, one more than at submission, plus unlimited
  references and appendices (H5).
- Registration: one non-student author registration per main-track paper (H6).

## Reported facts (secondary renderings; labeled as reported wherever used)

- Award selections used in the exemplars library — the MobiCom '13 Best Paper for WiSee — are
  reported by author institutions and ACM DL landings (source 9).

## Recheck this cycle (official pages read 2026-12-28; not yet published)

- MobiCom 2027 **winter round** dates (abstract, paper, early reject, rebuttal, notification) —
  still "TBD" on the home page and the CFP.
- MobiCom 2027 **camera-ready** deadline and page allowance — the page is not posted (404). H5 gives
  the 2026 rule.
- MobiCom 2027 **registration** fees and visa or travel-grant terms for Athens — not posted (404). The
  CFP states that at least one author registers and attends to present; it offers no remote option. H6
  gives the 2026 terms.

## Still cycle-volatile

Deadline dates and the AoE-vs-printed-clock convention, which edition each round feeds, the
two-round timeline and rebuttal rules, the one-shot-revision rules, the resubmission wait,
reciprocal reviewing, the page and column geometry, artifact badges and their deadlines, APC
pricing, award definitions, HotCRP site names, and registration duties. Every skill in this
pack treats the numbers above as a MobiCom 2027 snapshot, not a standing rule.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "ACM MobiCom 2027",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 12, "source": "https://www.sigmobile.org/mobicom/2027/cfp.html", "note": "MobiCom 2027: 12 single-spaced numbered pages including figures, tables and all non-bibliographic material; references and appendices (new page, lettered sections) extra"},
    "page_limit_includes_references": {"value": false, "source": "https://www.sigmobile.org/mobicom/2027/cfp.html"},
    "review_mode": {"value": "double-blind", "source": "https://www.sigmobile.org/mobicom/2027/cfp.html"},
    "template": {"value": "ACM acmart \\documentclass[sigconf,10pt]{acmart}; two columns 3.33 x 9.25 in, 0.33 in gap, at most 55 lines per column, font at least 10 pt, US letter, numbered pages", "source": "https://www.sigmobile.org/mobicom/2027/cfp.html"},
    "file_format": {"value": "PDF only, under 15 MB, no author names and no embedded hyperlinks", "source": "https://www.sigmobile.org/mobicom/2027/cfp.html"},
    "portal": {"value": "HotCRP (mobicom27.hotcrp.com); summer round closed, winter round dates TBD on 2026-12-28", "source": "https://mobicom27.hotcrp.com/deadlines"},
    "supplement_policy": {"value": "appendices after references do not count but reviewers need not read them; anonymized links to code or supplementary material allowed, reviewers not obliged to follow them", "source": "https://www.sigmobile.org/mobicom/2027/cfp.html"},
    "preprint_policy": {"value": "arXiv/technical reports allowed and not prior publication; the submission must not refer to the non-anonymized version; social-media or press advertising strongly discouraged", "source": "https://www.sigmobile.org/mobicom/2027/cfp.html"},
    "llm_policy": {"value": "ACM Policy on Authorship, including its guidance on AI use", "source": "https://www.sigmobile.org/mobicom/2027/cfp.html"},
    "data_code_policy": {"value": "voluntary artifact evaluation for accepted and conditionally accepted papers, three ACM badges; artifact release viewed favorably in review", "source": "https://www.sigmobile.org/mobicom/2027/artifact_cfp.html"},
    "apc": {"value": "ACM open access: no APC for ACM Open institutions; otherwise 2027 subsidized APC of $500 (ACM/SIG members) or $750 (non-members), waivers rare", "source": "https://www.sigmobile.org/mobicom/2027/cfp.html"},
    "conditional_statements": {"value": ["ethics_approval"], "source": "https://www.sigmobile.org/mobicom/2027/cfp.html", "note": "work with human participants falls under ACM's policy on research involving human participants and subjects"},
    "abstract_words_max": {"value": null, "note": "no maximum stated on the official pages as of 2026-11-24; the registration abstract must be at least 100 words"}
  }
}
```
