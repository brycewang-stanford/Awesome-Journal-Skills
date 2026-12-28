# Official Source Map - The Web Conference (WWW)

Access date: 2026-07-08 (original build). WWW 2027 site and calls, plus the archived WWW 2026
calls, re-read 2026-12-27; the open items were **re-verified 2026-12-28** by direct fetch
(HTTP 200) of the pages listed below.

**Edition status, checked 2026-12-27.** The newest published call is **The ACM Web Conference
2027** (Dublin, Ireland, May 10-14, 2027; Royal Convention Centre; workshops/tutorials/Web4All
May 10-11, main conference May 12-14). Its long-paper, short-paper and resource deadlines have
passed; notification is January 4, 2027. The series site announces WWW 2028 in Edmonton, Canada,
with the date still to be decided and no call. The rules below and in the machine-readable block
are the **WWW 2027** rules; the 2026 facts are kept, labelled, as the prior edition. Do not
project either edition's dates onto 2028.

This map records the official sources behind every Web Conference-specific fact in this
pack. The venue reorganizes its research tracks, deadlines, page arithmetic, submission
platform, and special calls **every edition**, and the 2026 edition even moved its
conference dates mid-cycle, so reopen the current edition's site before giving any
deadline- or policy-sensitive advice.

**Access-method note.** On 2026-07-08 the build environment's gateway refused direct fetches,
so the 2026 facts were first read through search-engine renderings. On 2026-12-27 the
`www2027.thewebconf.org`, `www2026.thewebconf.org`, `thewebconf.org` and `iw3c2.org` pages were
read directly. `acm.org` and `dl.acm.org` returned HTTP 403 (bot check). The ACM authorship policy
(source J) was therefore read on 2026-12-28 in an Internet Archive capture of 2026-11-11; the two
proceedings DOIs were confirmed through Crossref. The
SIGWEB venue announcement (source 10) now returns HTTP 404.

## WWW 2027 sources (current edition)

| # | Source URL | What it verifies | Read |
|---|---|---|---|
| A | https://www2027.thewebconf.org/research-track-papers/ | The WWW 2027 research call, long and short papers: timetable, twelve tracks, OpenReview, page rules, anonymity, caps, rebuttal, ethics, registration, artifact badge, APC, program chairs. | 2026-12-27, direct |
| B | https://www2027.thewebconf.org/important-dates/ | All 2027 dates, including industry (same as research), demo, workshop, tutorial, PhD symposium and resource deadlines. | 2026-12-27, direct |
| C | https://www2027.thewebconf.org/ | Dates and venue; the November 3, 2026 notice on preprints during review; the October 1, 2026 notice that Web4Good is not featured in 2027. | 2026-12-27, direct |
| D | https://www2027.thewebconf.org/reviewer-guidelines/ | 8168 valid submissions across twelve research tracks; at least three reviews per paper; no generative AI in reviewing; one-page rebuttal; wrong-track papers can often be transferred; authors must follow ACM's policy on disclosing AI use. | 2026-12-27, direct |
| E | https://www2027.thewebconf.org/call-for-industry-submissions/ | Industry papers use the same OpenReview long/short forms with "Industry Paper: Yes"; 8 + references + appendix, at most 12 pages; double-blind, but company information needed to evaluate the work may stay; accepted industry papers are part of the main proceedings. | 2026-12-28, direct |
| F | https://www2027.thewebconf.org/resource-submissions/ | Separate Resource Track: at most 4 pages including references, single-blind and not anonymous, deadline December 17, 2026, Companion Proceedings, ethics section required. | 2026-12-27, direct |
| G | https://www2027.thewebconf.org/organising-committee/ and https://www2027.thewebconf.org/scientific-committee/ | General Chairs Cathal Gurrin, Owen Conlan, Klaus Schoeffmann, Min Zhang; Program Committee Chairs Luca Rossetto, Nicola Ferro, Jochen L. Leidner, Helen Huang, Lizi Liao. | 2026-12-27, direct |
| H | https://thewebconf.org/ | Series list: 2027 Dublin; 2028 Edmonton (date to be decided); ACM/SIGWEB event since 2022. | 2026-12-27, direct |
| J | https://web.archive.org/web/20261111060031/https://www.acm.org/publications/policies/new-acm-policy-on-authorship | ACM Policy on Authorship, "Updated on May 14, 2026": when AI use must be described, author accountability, ORCID. | 2026-12-28, Internet Archive capture of 2026-11-11 (acm.org HTTP 403) |

Rows A, B, C, D and E were re-read directly on 2026-12-28.

## Verified 2027-edition facts used in the skills

- **Dates (AoE, strict, no extensions):** long and industry papers — abstract October 18, 2026;
  paper October 25, 2026; reviews released December 15; rebuttal December 15-20, 2026;
  notification January 4, 2027; final version January 31, 2027. Short papers — abstract
  November 9, 2026; paper November 16, 2026; same notification and final-version dates, with no
  rebuttal period listed (sources A, B).
- **Twelve research tracks:** Brave New Ideas for the Future of the Web; Web Economics and
  Digital Society; Graph Algorithms and Modeling for the Web; Responsible Web; Search,
  Recommendation, and Retrieval-Augmented AI; Security and Privacy; Semantics and Knowledge;
  Social Networks and Social Media; Web Infrastructure and Agentic Systems; User Modeling,
  Personalization and Agentic Web Users; Web Mining, Multimedia and Multilingual Content
  Analysis; Evaluation, Human Computation, and Resources (source A).
- **Relevance rule:** the first page must state how the work is relevant to the Web and to the
  track; papers that merely use a Web artifact (a dataset, an API, a social network) are out of
  scope and desk-rejected (source A; the 2026 call had the same rule).
- **Format:** English, ACM double-column, `\documentclass[sigconf, anonymous, review]{acmart}`
  (Word Interim Template allowed), one PDF. Long papers: 8 self-contained main pages, then
  references and an optional appendix, at most 12 pages in total. Short papers: 4 pages
  **including** references and optional appendix (source A).
- **Review:** double-blind for both long and short papers (sources A, C). This changed for short
  papers: the 2026 short-paper call was single-blind and not anonymous (source 4).
- **Preprints:** the call lets authors submit anonymized work already on arXiv or SSRN without
  citing it (source A), and a later notice asks authors to refrain from posting papers under
  review on public preprint servers during the review period (source C).
- **Platform:** OpenReview for research, industry, resource, demo and PhD tracks, with complete
  profiles for all authors (source A).
- **Authors:** list and order final after the abstract deadline; at most 7 submissions per author
  **per submission type** (7 long, 7 short, and so on; industry papers count as long or short);
  papers beyond the first 7 by submission ID are desk-rejected (source A). Authors may be asked to
  review, and ignoring assigned reviews can lead to desk rejection (source A).
- **Rebuttal:** includes an interactive author-reviewer discussion (source A); the reviewer
  guidelines describe a one-page rebuttal (source D). The 2026 call said there would be no
  interactive rebuttal (source 2).
- **LLMs:** cannot be authors; may be used to rephrase text; authors are responsible (source A),
  and must follow ACM's authorship policy on AI use (sources A, D). That policy, updated May 14,
  2026 (source J), asks for a detailed description in the methods section when AI was used to
  conduct the research (design, data, experiments, code, analysis, figures) and no longer requires
  disclosure of AI used only to assist with writing. Reviewers may not use generative AI at all
  (source D).
- **Ethics:** a section on ethical data use and/or informed consent is encouraged where
  appropriate; if an ethics board reviewed the work, say so and give the approval reference
  (source A).
- **Publication:** 12 proceedings pages, 8 of them content, in the ACM Digital Library; ORCID
  needed; every accepted paper needs its own Full or Main Conference registration at the
  standard, non-student, in-person rate, paid by the camera-ready deadline (source A).
- **APC:** no charge when the corresponding author's institution is in ACM Open; otherwise the
  2027 subsidised rate is $500 (ACM/SIG members) or $750 (non-members); the subsidy ends after
  2027 (source A).
- **Artifacts:** sharing code and data after review is strongly encouraged; the "Artifacts
  Available" badge is optional and needs a DOI-bearing archival deposit (source A).
- **Lanes:** no Web4Good track in 2027 (source C); a separate Resource Track goes to the Companion
  Proceedings (source F).

## WWW 2026 and series sources (prior edition)

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://www2026.thewebconf.org/ | WWW 2026 identity: the 35th edition of The Web Conference, Dubai, United Arab Emirates; originally scheduled April 13-17, 2026 and postponed to June 29 - July 3, 2026. | 2026-07-08; re-read 2026-12-27 (direct) |
| 2 | https://www2026.thewebconf.org/calls/research-tracks.html | The ten 2026 research tracks; EasyChair as the research-tracks submission system with complete author profiles (current and past affiliations, conflicts); single-PDF format of 8 main-paper pages plus references plus optional appendix within 12 pages total; first-8-pages self-containment rule; ACM double-column template with `\documentclass[sigconf, anonymous, review]{acmart}`; double-blind rules; author list frozen at the abstract deadline; at most 7 submissions per author across the research tracks; originality/dual-submission rule under which anonymized work already on arXiv/SSRN may be submitted without citing it; no interactive rebuttal; distinct standard-rate registration per accepted paper; 2026 subsidised APC of $250 (ACM/SIG members) or $350 (non-members); LLMs cannot be authors and authors remain solely responsible for LLM-rephrased text; accepted papers uniformly allowed 12 proceedings pages of which 8 are content pages, published by ACM in the Digital Library. | 2026-07-08; re-read 2026-12-27 (direct) |
| 3 | https://www2026.thewebconf.org/important-dates.html | 2026 research/industry timetable: abstract September 30, 2025; full paper October 7, 2025; rebuttal November 24 - December 1, 2025; notification January 13, 2026; camera-ready January 25, 2026; deadlines end-of-day Anywhere on Earth, described as strict with no extensions. | 2026-07-08; re-read 2026-12-27 (direct) |
| 4 | https://www2026.thewebconf.org/calls/short-papers.html | Short-papers call: abstract November 10, 2025; paper November 17, 2025; 4-page limit including references; accepted short papers appear in the main proceedings; single-blind, submissions not anonymous. | 2026-07-08; re-read 2026-12-27 (direct) |
| 5 | https://www2026.thewebconf.org/calls/web4good.html | Web4Good special track: abstract November 23, 2025; paper November 30, 2025; accepted papers published in the main proceedings — a second-chance route after the research-tracks deadline. 2026 only. | 2026-07-08; re-read 2026-12-27 (direct) |
| 6 | https://www2026.thewebconf.org/calls/artifact-badging.html | Artifact badging: "Artifacts Available" ACM DL badge; light verification (existence, downloadability, minimal instructions) by a volunteer committee; artifacts must sit in a publicly accessible archival repository; open to accepted papers from all tracks of the main or companion proceedings except workshop papers; artifacts submitted together with the camera-ready (the page lists February 18, 2026 for the main proceedings and March 11, 2026 for the companion); the artifact DOI and a "Resource Availability" statement must appear in the camera-ready paper. | 2026-07-08; re-read 2026-12-27 (direct) |
| 7 | https://www2026.thewebconf.org/calls/industry.html | Industry track exists with the same abstract/paper/rebuttal/notification timetable as the research tracks; managed on OpenReview (group `ACM.org/TheWebConf/2026/Industry`); in 2026 industry papers were part of the main proceedings. | 2026-07-08; re-read 2026-12-27 (direct) |
| 8 | https://dl.acm.org/doi/proceedings/10.1145/3774904 | "Proceedings of the ACM Web Conference 2026" exists in the ACM Digital Library — ACM is the publisher of record for the series. | 2026-07-08; DOI confirmed via Crossref 2026-12-27 (page HTTP 403) |
| 9 | https://dl.acm.org/doi/proceedings/10.1145/3696410 and https://dblp.org/rec/conf/www/2025.html | WWW 2025 anchor: 34th edition, Sydney, Australia, April 28 - May 2, 2025; main proceedings ISBN 979-8-4007-1274-6; companion proceedings 10.1145/3701716; per-edition proceedings editors confirm rotating leadership. | 2026-07-08 |
| 10 | https://www.sigweb.org/conferences/upcoming/60-announcement-of-venues-webconf-2026-and-2027 | SIGWEB venue announcements: WWW 2026 in Dubai (general co-chairs Hakim Hacid and Yoelle Maarek, both Technology Innovation Institute); WWW 2027 in Dublin, Ireland (general co-chairs then announced as Owen Conlan, Cathal Gurrin, Geert-Jan Houben; superseded by source G). | 2026-07-08; HTTP 404 on 2026-12-27 |
| 11 | https://iw3c2.org/ and https://en.wikipedia.org/wiki/The_Web_Conference | Series history: first conference (WWW1) at CERN in 1994; IW3C2 founded 1994 by Joseph Hardin and Robert Cailliau and ran the series until early 2022; series renamed "The Web Conference" in 2018; ACM/SIGWEB and a new steering committee manage it from the 2022 edition onward; IW3C2 ceased its activities on April 30, 2025; its page records the 2026 edition as held "on line". | 2026-07-08; iw3c2.org re-read 2026-12-27 (direct) |
| 12 | https://x.com/TheWebConf (posts of 2025-09-26, 2025-10-12, and 2026-03-10) | Official deadline reminders (research/industry abstract Sept 30, papers Oct 7; short papers Nov 10/17; Web4Good Nov 23/30) and the postponement announcement: conference moved to June 29 - July 3, 2026, author registration deadline extended to March 30, format update promised by May. | 2026-07-08 |

## Verified 2026-edition facts used in the skills

- WWW 2026 is the **35th edition** of the series, held in **Dubai, UAE**, postponed
  from April 13-17 to **June 29 - July 3, 2026** by an announcement of March 10, 2026
  (sources 1, 12).
- The 2026 **research tracks** were: Economics, online markets and human computation;
  Graph algorithms and modeling for the Web; Responsible Web; Search and
  retrieval-augmented AI; Security and privacy; Semantics and knowledge; Social
  networks and social media; Systems and infrastructure for Web, mobile, and WoT;
  User modeling, personalization and recommendation; Web mining and content analysis
  (source 2).
- 2026 research/industry timetable: **abstract September 30, 2025; full paper
  October 7, 2025; rebuttal November 24 - December 1, 2025; notification January 13,
  2026; camera-ready January 25, 2026**, all end-of-day AoE, deadlines strict
  (sources 3, 7, 12).
- Format: one PDF containing **8 pages of main paper**, then references, then an
  optional appendix (reproducibility details, proofs, pseudo-code), **at most 12
  pages in total**; the first 8 pages must be self-contained because reviewers are
  not required to read past them; ACM double-column template with
  `\documentclass[sigconf, anonymous, review]{acmart}`, Word Interim Template
  permitted (source 2).
- Accepted papers all receive the same proceedings budget — **12 pages, of which 8
  are content pages** — and are published by ACM in the Digital Library (sources 2, 8).
- Review is **double-blind**; submissions omit author names, affiliations,
  acknowledgements, and identifying self-citations; anonymized preprints on arXiv or
  SSRN may exist and need not be cited by the submission (source 2; corrected 2026-12-27 — the call
  says such work may be submitted "without citing it", which is a permission, not a ban).
- The **author list is final at the abstract deadline** — no additions, removals, or
  reordering afterward, only spelling or affiliation corrections (source 2).
- Each author may appear on **at most 7 submissions** cumulatively across the
  research tracks (source 2).
- The 2026 research tracks ran on **EasyChair** with complete, up-to-date profiles
  required for every listed author — a platform change from the OpenReview groups
  used by the 2024 and 2025 editions — while the 2026 Industry track and several
  workshops ran on OpenReview (sources 2, 7, 9).
- **LLMs cannot be listed as authors**; authors may use them to rephrase text but
  remain solely responsible for the content (source 2).
- **Artifact badging**: accepted papers from all main/companion tracks except
  workshops may earn the "Artifacts Available" ACM DL badge via a light availability
  check of an archival-repository deposit, submitted with the camera-ready (source 6).
- Short papers (4 pages including references, deadlines Nov 10/17, 2025) and the
  Web4Good track (deadlines Nov 23/30, 2025) offered later routes into the **main
  proceedings** in the same cycle (sources 4, 5).
- Series governance: IW3C2 ran WWW from 1994 until early 2022; the series was renamed
  The Web Conference in 2018 and has been managed by **ACM/SIGWEB** with a steering
  committee since 2022; there is **no standing editor-in-chief** — general and
  program chairs rotate per edition (sources 10, 11).

## Former open items — state on 2026-12-28

No fact is left without an official reading. Four items wait for WWW 2027 pages that do not exist
yet; recheck them each cycle.

- **ACM authorship / generative-AI policy text**: read (source J); see "LLMs" above.
- **Rebuttal upload format**: the research call and the reviewer guidelines give the window
  (December 15-20), the interactive discussion and a "one-page rebuttal"; they state no character
  limit and do not say whether a revised PDF may be uploaded.
- **WWW 2027 registration fees**: not published; https://www2027.thewebconf.org/attending/ says
  "Coming Soon". Recheck each cycle. For scale, the 2026 early-bird author prices were $1,100 (ACM
  member) or $1,200 (non-member) for the main conference and $1,450 or $1,600 for all five days
  (https://www2026.thewebconf.org/attending/registration.html).
- **WWW 2027 camera-ready/TAPS instructions**: not published; the call gives only the final-version
  date, January 31, 2027. Recheck each cycle.
- **WWW 2027 artifact-badging page** (its own deadline and form): not published; the call says a
  subcommittee checks the artifacts of all accepted papers for availability and relatedness to the
  paper after notification. The 2026 page is the latest instruction. Recheck each cycle.
- **Whether 2027 short papers go to the main proceedings**: the 2026 call said so; the 2027 call
  does not say, only that all accepted papers get the same maximum length in the proceedings.
- **Acceptance rates**: the 2026 and 2027 pages read state none. The official 2026 lists show 676
  accepted research papers (https://www2026.thewebconf.org/accepted/research-tracks.html), 122
  short papers (https://www2026.thewebconf.org/accepted/short-papers.html) and 57 industry papers
  (https://www2026.thewebconf.org/accepted/industry.html), our count by paper ID, with no
  submission total. The 2027 reviewer guidelines report 8168 valid submissions; decisions are due
  January 4, 2027. Never quote a rate without an official source. Recheck each cycle.
- Settled 2026-12-27: 2027 chairs; rebuttal type (non-interactive in 2026, interactive in 2027);
  presentation and registration obligations; APC amounts; ethics-section wording; Resource Track
  existence.

## Still cycle-volatile (recheck every edition)

- Track list and track names (ten in 2026, twelve in 2027), deadlines, page
  arithmetic, submission platform (EasyChair for 2026 research tracks, OpenReview for 2027),
  per-author submission caps, short-paper blinding, preprint and LLM policy
  wording, special tracks (Web4Good was 2026-specific), artifact-badging scope,
  registration rules, APC subsidy, and all chair names.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "The Web Conference 2027",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 8, "source": "https://www2027.thewebconf.org/research-track-papers/", "note": "WWW 2027 long research paper: 8 self-contained main pages, then references and optional appendix, at most 12 pages in total. Short papers: 4 pages including references and appendix"},
    "page_limit_includes_references": {"value": false, "source": "https://www2027.thewebconf.org/research-track-papers/", "note": "references sit outside the 8 main pages but inside the 12-page total; short papers count them"},
    "review_mode": {"value": "double-blind", "source": "https://www2027.thewebconf.org/research-track-papers/", "note": "long and short papers; omit acknowledgements, cite own work in the third person"},
    "template": {"value": "acmart, \\documentclass[sigconf, anonymous, review]{acmart}; Word Interim Template accepted", "source": "https://www2027.thewebconf.org/research-track-papers/"},
    "file_format": {"value": "single PDF", "source": "https://www2027.thewebconf.org/research-track-papers/"},
    "language": {"value": "English", "source": "https://www2027.thewebconf.org/research-track-papers/"},
    "portal": {"value": "OpenReview (ACM.org/TheWebConf/2027); complete profile for every author", "source": "https://www2027.thewebconf.org/research-track-papers/"},
    "supplement_policy": {"value": "optional appendix inside the same PDF and the 12-page total; reviewers need not read past page 8", "source": "https://www2027.thewebconf.org/research-track-papers/"},
    "preprint_policy": {"value": "work already on arXiv/SSRN may be submitted without citing it; authors asked not to post papers under review on preprint servers during the review period", "source": "https://www2027.thewebconf.org/"},
    "llm_policy": {"value": "LLMs cannot be authors; may be used to rephrase text; authors responsible for all content and bound by ACM's authorship policy: AI used to conduct research is described in the methods section, AI used only to assist writing needs no disclosure", "source": "https://www2027.thewebconf.org/research-track-papers/", "note": "the disclosure part is the ACM policy text (source J, https://web.archive.org/web/20261111060031/https://www.acm.org/publications/policies/new-acm-policy-on-authorship)"},
    "conditional_statements": {"value": ["ai_use_disclosure", "ethics_approval"], "source": "https://www2027.thewebconf.org/reviewer-guidelines/", "note": "AI use: only when AI was used to conduct the research, described in the methods section (ACM policy, updated 2026-05-14, read in an archive capture). Ethics: if a review board assessed the work, state it with the approval reference (research call)"},
    "data_code_policy": {"value": "code and data release after review strongly encouraged; optional Artifacts Available badge needs a DOI-bearing archival deposit", "source": "https://www2027.thewebconf.org/research-track-papers/"},
    "apc": {"value": "none if the corresponding author's institution is in ACM Open; otherwise $500 (ACM/SIG member) or $750 (non-member), 2027 subsidised rate", "source": "https://www2027.thewebconf.org/research-track-papers/"},
    "abstract_words_max": {"value": null, "note": "not stated in the WWW 2027 call as of 2026-12-27"},
    "keywords_required": {"value": null, "note": "not stated in the WWW 2027 call as of 2026-12-27"},
    "reference_style": {"value": null, "note": "the WWW 2027 call names only the ACM template, no separate reference rule"}
  }
}
```
