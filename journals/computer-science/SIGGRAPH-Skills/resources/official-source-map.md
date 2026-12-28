# Official Source Map - ACM SIGGRAPH Technical Papers

Access date: 2026-07-09 (first build); second pass 2026-11-24. The SIGGRAPH 2027 call, FAQ, anonymity
policy, reviewer instructions, committee and general-information pages were
**re-verified 2026-12-27** against the live `s2027.siggraph.org` site (direct `curl`, HTTP 200, read in
full). The pack now describes **SIGGRAPH 2027**; SIGGRAPH 2026 and SIGGRAPH Asia 2026 facts are kept
below and labelled with their edition.

**Edition status, checked 2026-12-27.** The full **SIGGRAPH 2027 Technical Papers call is published**
(it was still "Submission details coming soon" on 2026-11-24). SIGGRAPH 2027 meets at the **Anaheim
Convention Center, 8-12 August 2027**. All deadlines are **22:00 UTC/GMT**:

| SIGGRAPH 2027 step | Date (22:00 UTC) |
|---|---|
| Submission form (title, abstract, topic areas, complete co-author list) | Thursday 21 January 2027 |
| Paper (PDF or MD5 checksum, representative image, all supplemental) | Thursday 28 January 2027 |
| Upload of files matching MD5 checksums; every co-author's conflicts, expertise keywords **and review commitment** | Friday 29 January 2027 |
| Reviews available / rebuttal opens | 8 March 2027 |
| Rebuttal due | 15 March 2027 |
| Decisions | 5 April 2027 |
| Deferral request | 19 April 2027 (answers by 30 April 2027) |
| Revised paper | 4 May 2027 |
| Final version | 11 May 2027 |
| Papers Fast Forward video | 18 June 2027 |
| Official publication | 23 July 2027 |

**Main changes in 2027, in the call's own list:** one submission track with two possible acceptances
(Journal or Conference); a consolidated desk-rejection policy; a mandatory author commitment to
review; a prior-work cut-off of 14 December 2026. The Conference limit also moved from 7 pages plus
two figures-only pages (2026) to **9 pages with figures and tables counted**, and the minimum `acmart`
version from 2.16 to **2.21**.

**SIGGRAPH Asia 2027** is announced for the **Tokyo International Forum, 30 November - 3 December
2027** (Conference Chair Takahito Tejima); its Technical Papers call is not out (the 2027 call address
returned HTTP 404 on 2026-12-27). Until it is, the last published SIGGRAPH Asia rules are the
**SIGGRAPH Asia 2026** ones, labelled as such below. Do not assume SIGGRAPH Asia 2027 copies the
SIGGRAPH 2027 single-track, 9-page rule.

This map records the official and cross-check sources for the SIGGRAPH-specific facts used in this
pack. SIGGRAPH's **Technical Papers** program is **journal-integrated**: papers accepted as Journal
Papers appear in an issue of **ACM Transactions on Graphics (TOG)**, papers accepted as Conference
Papers in the SIGGRAPH Conference Proceedings. Calendar, page rule and review mechanics are re-decided
per edition, on two cycles a year (SIGGRAPH, deadline ~January; SIGGRAPH Asia, deadline ~May).

## Access method note

`s2027.siggraph.org`, `s2026.siggraph.org` and `asia.siggraph.org` answer direct fetches. On
2026-12-27 `www.siggraph.org/preparing-your-content/author-instructions/` answered HTTP 307 (bot
check), `dl.acm.org`, `www.acm.org` and `libraries.acm.org` HTTP 403, and `ssl.linklings.net` disallows
crawlers in robots.txt; none was retried or worked around. Rows 5-7 therefore keep their 2026-07-09
search-engine reading, and row 17 is a search-engine rendering. The Linklings sample forms (Stages 1
and 2) were not read: open them yourself before filling the form.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://s2027.siggraph.org/program/technical-papers/ | **SIGGRAPH 2027 Technical Papers call**: single track, two acceptance types, no page limit on submission, 9-page Conference eligibility, acmart 2.21 or higher, dates, submission policy, desk-reject conditions, review process, camera-ready, APC, deferrals; Chair Tamy Boubekeur, Assistant Chair Etienne Vouga | 2026-12-27 |
| 2 | https://s2027.siggraph.org/technical-papers-submissions-faq/ | SIGGRAPH 2027 Technical Papers FAQ: appendix rule, MD5 mechanism, three 500 MB supplemental files, representative image, rebuttal examples, review obligation (N papers, up to N reviews) | 2026-12-27 |
| 3 | https://s2027.siggraph.org/technical-papers-reviewer-instructions-ethics/ | SIGGRAPH 2027 reviewer instructions: six-point scale judged against the Journal standard, no LLM-written reviews, reviews due 5 March 2027 | 2026-12-27 |
| 4 | https://s2027.siggraph.org/anonymity-policy/ | SIGGRAPH 2027 anonymity policy: review period starts 14 January 2027; what is and is not a violation | 2026-12-27 |
| 5 | https://dl.acm.org/journal/tog | ACM Transactions on Graphics home; SIGGRAPH and SIGGRAPH Asia Journal papers appear as TOG issues | 2026-07-09 (HTTP 403 on 2026-11-24) |
| 6 | https://dl.acm.org/journal/tog/author-guidelines | ACM TOG author guidelines; rolling direct-to-TOG submission via ScholarOne | 2026-07-09 (HTTP 403 on 2026-12-27) |
| 7 | https://www.siggraph.org/preparing-your-content/author-instructions/ | ACM SIGGRAPH author instructions (the "publication guidelines" the call points to for template and citation format) | 2026-07-09 (HTTP 307 on 2026-12-27) |
| 8 | https://www.replicabilitystamp.org/ | Graphics Replicability Stamp Initiative (GRSI), since 2016; volunteers verify code replicates a paper's results; Software Heritage archiving since 2023 | 2026-07-09 |
| 9 | https://replicability.graphics/ | Code Replicability in Computer Graphics (CRCG); since July 2020 checks whether SIGGRAPH papers' results are replicable | 2026-07-09 |
| 10 | https://blog.siggraph.org/2025/06/siggraph-2025-technical-papers-awards-best-papers-honorable-mentions-and-test-of-time.html/ | SIGGRAPH Technical Papers awards; SIGGRAPH 2025 submission/acceptance figures | 2026-07-09 |
| 11 | https://s2027.siggraph.org/technical-papers-committee/ | SIGGRAPH 2027 Technical Papers Committee: chair, assistant chair, sorting team, members | 2026-12-27 |
| 12 | https://s2027.siggraph.org/general-conference-information/ | SIGGRAPH 2027 venue: Anaheim Convention Center | 2026-12-27 |
| 13 | https://s2027.siggraph.org/siggraph-2027-committee/ | SIGGRAPH 2027 conference committee: Technical Papers Chair Tamy Boubekeur (Adobe Research) | 2026-12-27 |
| 14 | https://s2027.siggraph.org/submissions-faq/ | SIGGRAPH 2027 general submissions FAQ: Technical Papers are the anonymous program; image guidelines; no Technical Paper + Talk double submission | 2026-12-27 |
| 15 | https://asia.siggraph.org/2026/submissions/technical-papers/ | SIGGRAPH Asia 2026 call (last published SIGGRAPH Asia rules): KLCC, Kuala Lumpur, 1-4 Dec 2026; two tracks, 7-page dual-track cap | 2026-11-24 |
| 16 | https://asia.siggraph.org/2026/about-the-event/siggraph-asia-2027/ | SIGGRAPH Asia 2027 announcement: Tokyo International Forum, 30 Nov - 3 Dec 2027 | 2026-12-27 |
| 17 | https://libraries.acm.org/acmopen/apc-list-pricing | ACM APC list pricing: journal articles processed after 1 January 2027 return to list price (USD 1,300 member / 1,800 non-member); 2027 subsidy only for conference proceedings and Proceedings of the ACM | 2026-12-27 (search rendering; direct fetch HTTP 403) |
| 18 | https://s2026.siggraph.org/program/technical-papers/ | SIGGRAPH 2026 call (historical): dual-track model, 7-page cap, acmart 2.16, APC USD 250 / 350 | 2026-11-24 |
| 19 | https://s2026.siggraph.org/anonymity-policy/ | SIGGRAPH 2026 anonymity policy (historical) | 2026-11-24 |
| 20 | https://dl.acm.org/doi/10.1145/3815597 | TOG 45(4) editorial by Technical Papers Chair Mirela Ben-Chen: SIGGRAPH 2026 received 1,177 complete submissions (216 journal-only, 961 dual-track) and accepted 327 papers (132 Journal, 195 Conference), 27% overall | 2026-12-27 (abstract read directly in the Crossref record, https://api.crossref.org/works/10.1145/3815597; dl.acm.org refuses automated fetches) |

## Verified facts used in skills (SIGGRAPH 2027 call, read 2026-12-27)

- **One track, two acceptances.** "Authors do not choose a track at submission time, and there is no
  page limit." Every submission is considered for acceptance as a **Journal Paper** (TOG). Only a
  submission of **at most 9 pages excluding references** can instead be accepted as a **Conference
  Paper** (SIGGRAPH 2027 Conference Proceedings) (source 1).
- **What counts toward the 9 pages.** Figures and tables in the main document count; references are
  unlimited; **appendices are not allowed in the main document** and go in the supplemental. The 2026
  figures-only pages are gone. Longer submissions are reviewed the same way but only for the Journal;
  typical length is 8-12 pages without references. Reviewers may not ask authors to cut a paper to 9
  pages to make it eligible (sources 1-3).
- **How a Conference acceptance happens.** Only after the rebuttal, and only if (a) the preliminary
  recommendation is "rejected" or "tabled", (b) most reviewers recommending rejection named
  insufficient validation or comparisons as the primary reason, and (c) the submission is at most 9
  pages. Authors cannot ask for it; the committee decides (source 1).
- **English Review Service (optional).** For the best chance of being reviewed, a *completed* Technical
  Papers submission should be in the system by **5 January 2027**; no turnaround is guaranteed
  (https://s2027.siggraph.org/english-review-service-for-submissions/, read 2026-12-27; source 2).
- **Submission form, 21 January 2027.** Title, abstract, topic areas, complete co-author list. After it
  no submission can be created and the author list cannot be edited (source 1).
- **Paper deadline, 28 January 2027.** Paper PDF (or MD5 checksum, which becomes compulsory at some
  point that day), representative image, all supplemental files or their checksums (sources 1, 2).
- **Upload and conflicts deadline, 29 January 2027.** Only files matching the registered checksums. By
  this time **every** co-author must have entered conflicts and expertise keywords **and confirmed on
  Linklings ("Linklings - My submissions"), for each submission, the commitment to review**; a missing
  field means rejection, "no exception" (sources 1, 2).
- **Review obligation.** An author on N submissions may be asked for up to N tertiary reviews. Declining,
  not finishing, or handing in low-quality reviews gets **all** that author's submissions
  desk-rejected; no reply within five business days can count as declining. Conflicts, and Technical
  Papers Committee members, are exempt (source 2).
- **Format.** ACM double column, `acmtog` template "without any alteration", required citation style,
  `\documentclass[acmtog,anonymous,review]{acmart}`, `\acmSubmissionID{paper ID}`, **acmart 2.21 or
  higher** ("earlier versions ... will not produce a valid submission"), TAPS-accepted packages only;
  LuaLaTeX with TeX Live 2025 or newer recommended; pages numbered and carrying the paper ID; Adobe PDF
  only, fonts embedded. Non-conforming papers "will be desk rejected" (sources 1, 2).
- **Double-blind, at least four full reviews** (secondary plus three or more tertiary; the primary moderates and
  writes no full review). Acknowledgements out, PDF metadata clean, no recognisable narrator; own
  published work in the third person; overlapping work under review elsewhere cited anonymously and
  supplied; a public prepublication of the same work is **not** cited but listed in the form's hidden
  "Prepublication" field (source 1).
- **Anonymity policy.** From **14 January 2027** (two weeks before the paper deadline) until the
  decision: no listing on personal or project pages, no PR, no publicising talks, no social media, no
  identifying repositories. arXiv is allowed before or after the deadline if it does not say the paper
  is under review at SIGGRAPH, carry the submission ID, or use the ACM TOG/conference format. A direct
  anonymity break in paper, supplemental or linked code is desk-rejected (source 4).
- **Prior work.** Papers published after **14 December 2026** are generally not held against a
  submission for missing comparisons; comparison to methods without public code or data cannot be
  required; recent prepublications need not be compared but must be cited if they inspired the work
  (source 1). The reviewer instructions still say 31 October 2026 (source 3), so the two pages disagree;
  the call, which is the author-facing rule, lists 14 December 2026 among its main changes.
- **Desk-reject conditions (one list).** Off topic or clearly below standard; double submission;
  plagiarism; non-existent citations or obvious factual errors; any anonymity break, including metadata
  and linked material changed after the deadline; altered format; a PDF that contacts the authors; any
  prompt injection; a co-author without the review commitment or conflicts by 29 January 2027, 22:00
  UTC; lobbying a committee member or reviewer; an author who does not complete review duty (source 1).
- **Generative AI.** ACM Policy on Authorship: disclose generative-AI use that creates new content
  (beyond grammar correction). Hidden text or prompts aimed at reviewers mean rejection without review
  and further sanctions (source 1). Reviewers may not use an LLM to write reviews (source 3).
- **Supplemental, all optional except the image:** a video of **five minutes or less** (up to 500 MB);
  code and data (one zip, up to 500 MB); extra details, ablations, comparisons, related papers (one zip
  or PDF, up to 500 MB). Everything is published in the ACM DL on acceptance unless labelled **"For
  review only"** in the file or a README. Missing code/data is not penalised. A link is allowed only to
  a fully anonymized repository with a verifiable pre-deadline timestamp. Main results and method must be
  in the paper itself (sources 1, 2).
- **Representative image:** required; JPEG, landscape, at least 1,500 x 1,000 px, 3 x 2 crop (sources 2,
  14).
- **Rebuttal:** 8-15 March 2027 (due 22:00 UTC), at most **1,000 words** of plain text, no images, video
  or URLs, anonymous. New results only if they answer a reviewer's specific question about the submitted
  technique (sources 1, 2).
- **Scale:** Strong Reject, Reject, Borderline Reject, Borderline Accept, Accept, Strong Accept, judged
  against the Journal standard; reviewers recommending rejection also say whether insufficient
  validation or comparisons is the main reason (sources 1, 3).
- **Outcomes:** conditionally accepted Journal Paper, conditionally accepted Conference Paper (required
  changes must fit in 9 pages), or rejected. A second stage checks the final version. "Referral to TOG"
  does not exist (sources 1, 2). Acceptance has stayed around 20-30%, without a quota (source 1).
- **Camera-ready:** Conference Papers at most **10 pages plus references** (the 9 pages plus one only
  for authors, affiliations, copyright and acknowledgements), delivered through TAPS; Journal Papers may
  change length only with the referee's approval (more than one page is unlikely) and go to the
  Publication Chair. ORCIDs are required for journal authors. Promised code or data must be public
  before publication; the FAQ says by 1 July 2027 (sources 1, 2).
- **Presentation:** one author in person in Anaheim, plus Papers Fast Forward on 8 August 2027. Authors
  with verifiable barriers may ask by 19 April 2027 to defer to SIGGRAPH Asia 2027 (source 1).
- **Publication:** 23 July 2027; Journal Papers in **TOG Volume 46, Issue 4** (source 1; the FAQ prints
  "Volume 47", inconsistent with Volume 45 in 2026).
- **APC:** none when the corresponding author is at an ACM Open institution and uses that e-mail.
  Otherwise the call gives subsidised 2027 rates of **USD 500 (ACM/SIG member) / 750 (non-member)**
  for 2027 conferences (source 1). ACM's list-pricing page limits the 2027 subsidy to conference
  proceedings and Proceedings of the ACM, and returns journal articles processed after 1 January 2027 to
  list price, USD 1,300 / 1,800 (source 17). A Journal (TOG) paper may therefore cost the higher amount;
  which rate applies is **待核实**: the call does not separate Journal from Conference papers, and TOG's
  own open-access page refuses automated reading (tried 2026-12-27). Ask before budgeting.
- **Portal:** Linklings, `ssl.linklings.net/conferences/siggraph/`; questions to
  `papersadmin@siggraph.org`, not to the chair (sources 1, 2).
- **Double submission inside SIGGRAPH:** the same work cannot go to Technical Papers and Talks at once;
  rejected papers may be submitted as Posters (sources 2, 14).
- **People:** Technical Papers Chair **Tamy Boubekeur** (Adobe Research), Assistant Chair **Etienne
  Vouga**; a committee of about 130 (sources 1, 11, 13).
- **Direct-to-TOG** submission is rolling, via ScholarOne; revised or extended versions of conference or
  workshop papers go to TOG, not SIGGRAPH (sources 1, 6).
- **Reproducibility culture:** the **Graphics Replicability Stamp (GRSI, since 2016)** and **Code
  Replicability in Computer Graphics (CRCG, since July 2020)** are community-run, post-acceptance
  checks, not the ACM Artifact Review and Badging scheme (sources 8, 9).

## SIGGRAPH Asia 2026 rules (last published SIGGRAPH Asia call, read 2026-11-24)

KLCC, Kuala Lumpur, 1-4 December 2026. Submission form 5 May 2026, paper 12 May 2026, upload 13 May 2026
(23:59 AoE; all closed). Authors chose **dual-track** (Journal or Conference) or **Journal-only**;
dual-track papers were capped at **7 pages excluding references and up to two figures-only pages**;
double-blind, four reviews; Chair Ravi Ramamoorthi, Assistant Chair Huamin Wang; in-person presentation
(source 15). These are the rules to plan with for a ~May 2027 deadline only until the 2027 call appears.

## SIGGRAPH 2026 facts (historical, read 2026-11-24)

- 53rd conference, Los Angeles Convention Center, 19-23 July 2026. Form 15 January, paper 22 January,
  upload and conflicts 23 January 2026 (22:00 UTC); reviews 5 March, rebuttals 12 March, decisions 30
  March 2026; published 3 July 2026 as **TOG Volume 45, Issue 4** (source 18).
- Dual-track or Journal-only choice at submission; dual-track cap 7 pages excluding references and at
  most two figures-only pages; acmart 2.16 or higher; APC USD 250 (ACM/SIG member) / 350 (non-member);
  embargo from 8 January 2026 (sources 18, 19). **None of these applies to SIGGRAPH 2027.**
- Chair Mirela Ben-Chen, Assistant Chair Justin Solomon (source 18).

## Reported facts (secondary renderings; labeled as such)

- **SIGGRAPH 2026** received **1,177** complete submissions and accepted **132 Journal + 195
  Conference = 327** papers, 27% overall (source 20). The earlier ACM SIGGRAPH blog figure was "more
  than 1,120".
- **SIGGRAPH 2025** received **more than 970** submissions and accepted **132 Journal + 174 Conference =
  306** papers (~31.5%) (source 10 rendering). A prior-cycle reference point, not a quota.

## The journal-integrated model (honest reading)

A Journal acceptance is an ACM TOG article with a TOG DOI and issue; a Conference acceptance is a paper
in the SIGGRAPH Conference Proceedings. The single-round review resembles a conference (one deadline,
external referees, a short rebuttal, a committee meeting) but folds in a journal-grade
conditional-accept second stage. From 2027 the paper is judged once, against the Journal standard, and
the Conference acceptance is a fallback for short papers whose new ideas outrun their validation.

## No editor-in-chief role in the conference; rotating committee

The process is run by a per-edition **Technical Papers Chair**, an Assistant Chair, an Advisory Board
and the **Technical Papers Committee**, not by a standing journal editor-in-chief. ACM TOG has its own
Editor-in-Chief for the rolling direct-submission stream; do not conflate the two paths.

## Still open or cycle-volatile

- **SIGGRAPH Asia 2027** Technical Papers call: dates, page rule and track model not published (checked
  2026-12-27).
- Whether the subsidised APC covers SIGGRAPH 2027 Journal (TOG) papers (**待核实**; see the APC entry for
  what was tried).
- Prior-work cut-off: the call says 14 December 2026, reviewer instructions 31 October 2026.
- The call's deadline widget labels 21 January 2027 "Submissions Form & Conflicts" while the call text
  and FAQ put conflicts at 29 January 2027; enter them by 21 January to be safe.
- Linklings sample-form fields, and the current siggraph.org author instructions (not readable by
  automated fetch).
- Settled 2026-12-27: the SIGGRAPH 2026 submission and acceptance counts (source 20).

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "SIGGRAPH Technical Papers (SIGGRAPH 2027)",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 9, "source": "https://s2027.siggraph.org/program/technical-papers/", "note": "applies only to eligibility for acceptance as a Conference Paper (figures and tables count, references do not); SIGGRAPH 2027 sets no page limit on submissions, and longer papers are considered for the Journal. SIGGRAPH Asia 2026 (last published Asia call): 7 pages dual-track; SIGGRAPH Asia 2027 not published yet"},
    "page_limit_includes_references": {"value": false, "source": "https://s2027.siggraph.org/program/technical-papers/"},
    "review_mode": {"value": "double-blind", "source": "https://s2027.siggraph.org/program/technical-papers/", "note": "SIGGRAPH 2027; at least four full reviews per paper"},
    "anonymized_supplement_required": {"value": true, "source": "https://s2027.siggraph.org/program/technical-papers/"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://s2027.siggraph.org/program/technical-papers/", "note": "disclose generative-AI use that generates new content (beyond grammar correction), per the ACM Policy on Authorship"},
    "cover_letter": {"value": "optional", "source": "https://s2027.siggraph.org/program/technical-papers/", "note": "anonymous cover letter in the supplemental, labelled 'For review only', for overlapping work under review elsewhere; expected when resubmitting with reviewer continuity"},
    "template": {"value": "ACM acmart class v2.21 or higher, acmtog double-column, unaltered: \\documentclass[acmtog,anonymous,review]{acmart} with \\acmSubmissionID; pages numbered with paper ID", "source": "https://s2027.siggraph.org/program/technical-papers/"},
    "file_format": {"value": "paper as Adobe PDF only, fonts embedded; representative image JPEG, landscape; videos MP4, still images JPG/PNG encouraged; each of the three supplemental files up to 500 MB", "source": "https://s2027.siggraph.org/technical-papers-submissions-faq/"},
    "portal": {"value": "Linklings (ssl.linklings.net/conferences/siggraph/)", "source": "https://s2027.siggraph.org/program/technical-papers/"},
    "supplement_policy": {"value": "optional anonymized supplemental, published in the ACM DL unless labelled 'For review only'; companion video five minutes or less; no appendices in the main document; representative image required", "source": "https://s2027.siggraph.org/program/technical-papers/"},
    "preprint_policy": {"value": "arXiv/tech-report preprints allowed but must not mention SIGGRAPH review, the submission ID, or use ACM TOG/conference format; not cited in the paper but listed in the hidden Prepublication field; no publicity from 14 January 2027 until the decision", "source": "https://s2027.siggraph.org/anonymity-policy/"},
    "llm_policy": {"value": "ACM Policy on Authorship: disclose generative-AI use beyond grammar correction; citations of non-existent material and hidden prompts or text aimed at reviewers lead to rejection", "source": "https://s2027.siggraph.org/program/technical-papers/"},
    "data_code_policy": {"value": "code and data encouraged as anonymized supplemental, absence not penalised; external repo link only if fully anonymized with a verifiable pre-deadline timestamp; community GRSI replicability stamp is separate and voluntary", "source": "https://s2027.siggraph.org/technical-papers-submissions-faq/"},
    "apc": {"value": "none for a corresponding author at an ACM Open institution; otherwise USD 500 (ACM/SIG member) / 750 (non-member), the subsidised rate stated for 2027 conferences", "source": "https://s2027.siggraph.org/program/technical-papers/", "note": "ACM's list-pricing page returns journal articles to list price (USD 1,300 / 1,800) in 2027; whether Journal (TOG) papers get the subsidised rate is not settled by either page (read 2026-12-27)"},
    "abstract_words_max": {"value": null, "note": "not stated on the SIGGRAPH 2027 pages read 2026-12-27 (a separate 50-word website summary is requested only after acceptance)"}
  }
}
```
