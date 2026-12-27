# Official Source Map - ICCV

Access date: 2026-07-08 (2025-cycle sources); ICCV 2027 call, dates and committee
**re-verified 2026-12-27** by direct page loads of `iccv.thecvf.com`; the open items checked
again on **2026-12-28**

**Edition status, checked 2026-12-28.** The **ICCV 2027 Call for Papers is live** (posted
December 26, 2026 according to the site's announcements; source 17), with a full date chain
(source 15). The **ICCV 2027 Author Guidelines are not**: the page the call links to for
"complete dual submission guidelines and prior work policies" loads but reads "This document
is not yet available" (source 18). So the dates, dual-submission window, reviewer duty,
confidentiality/LLM and contemporaneous-work rules below are **ICCV 2027** facts, while the
page limit, author kit, anonymity wording, rebuttal format and author-side LLM rule are still
known only for **ICCV 2025** and are labelled that way everywhere in this pack.

This map records the official sources behind every ICCV-specific fact in this pack.
ICCV is biennial (odd years) and each edition's chairs rewrite process details; before
giving submission-ready advice, reopen the current-cycle Call for Papers, Dates,
Author Guidelines, and the OpenReview group for the edition you are targeting.

**How each page was read.** On 2026-12-27 the ICCV 2027 home, Dates, Call for Papers, Author
Guidelines, Committees, Call for Workshops and Call for Demos pages and the ICCV 2025 Author
Guidelines were read directly (HTTP 200). `/Conferences/2027/ReviewerGuidelines`, `/Changes`
and `/SubmissionCheckList` returned 404. The ICCV 2027 OpenReview group page is rendered by
script, so the group's existence was confirmed through OpenReview's public API; no submission
form was open there yet. Rows dated 2026-07-08 were read through search-engine renderings of
the exact URLs (direct fetches returned HTTP 403 on that date) and cross-checked against
OpenReview, CVF open access, dblp and official conference announcements; `tc.computer.org`
has not been re-checked since.

## ICCV 2027 dates (Hong Kong; all "Anywhere on Earth")

From the 2027 call and Dates page (sources 15 and 17), checked 2026-12-27. The pages say "AOE"
and give no clock time, so confirm the exact minute on the OpenReview form when it opens.

| Milestone | Date |
|---|---|
| Paper enrollment deadline (fixed, no extension) | **March 4, 2027 AoE** |
| Paper submission deadline (fixed, no extension) | **March 11, 2027 AoE** |
| Supplementary materials deadline | **March 18, 2027 AoE** |
| Reviews released | May 5, 2027 AoE |
| Rebuttal period | **May 5-12, 2027 AoE** |
| Final decisions | June 9, 2027 AoE |
| Camera-ready deadline | July 9, 2027 AoE |
| Workshop proposals | February 17, 2027 AoE (notification March 24, 2027) |
| Demo submissions | July 15, 2027 (no time zone given; notification August 15, 2027) |
| Workshops and tutorials / main conference | October 3-4 / October 5-7, 2027 |

**What moved from 2025:** the supplement again has its **own deadline, one week after the
paper** (in 2025 both were due the same day), and the clock is **AoE** (2025 used HST).

## ICCV 2027 rules stated in the call

- Submission through OpenReview, group `thecvf.com/ICCV/2027/Conference`. Every co-author
  needs an up-to-date OpenReview profile; a new profile created **without an institutional
  email** goes through moderation that can take **up to two weeks**.
- Dual submission: no substantially similar paper submitted to another conference or workshop
  during the review period, **March 11 - June 9, 2027 AoE**. The call names conferences and
  workshops and sends authors to the unpublished Author Guidelines for the full policy; the
  ICCV 2025 rule also covered journals, and the linked IEEE policy (source 19) bars work under
  review for any other refereed publication, so treat journals as covered too.
- Submission limit: "The number of submissions per author may be restricted. Details will be
  updated by Feb 1." The 2025 cap (25) must not be assumed.
- Mandatory reviewer service: all authors commit to serve as reviewers, ACs or SACs **when
  invited by the program chairs**; exceptions only for truly exceptional circumstances,
  disclosed in advance and approved by the chairs.
- Confidentiality and LLMs: reviewers and chairs must not upload any part of a submission to a
  computing or AI service that saves the content or trains on it. The conference itself **will
  use LLMs in selected parts** of the conference and reviewing process, limited to services
  that do not keep submissions beyond the review period or train on them. The call has no
  author-side LLM rule of its own, but its submission policies link the **IEEE submission
  policies** (source 19), which require AI-generated content (text, figures, images, code) to be
  **disclosed in the acknowledgments**, naming the system, the sections and the level of use;
  for editing and grammar help disclosure is recommended, not required. How to do that in an
  anonymous submission is not stated: confirm in the 2027 Author Guidelines.
- Contemporaneous work: papers that appeared online **on or after January 11, 2027** are
  generally contemporaneous; authors need not compare to them and reviewers should not
  penalize the omission. A paper that influenced the submission is prior work whatever its
  date and must be cited. The rule covers arXiv and published papers alike.
- Publication: CVF releases accepted papers two weeks before the conference; for patents, the
  public disclosure date is that release or the authors' own posting, whichever is first.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://iccv.thecvf.com/Conferences/2025/CallForPapers | ICCV 2025 identity and scope; OpenReview as the submission venue. | 2026-07-08 |
| 2 | https://iccv.thecvf.com/Conferences/2025/Dates | **ICCV 2025 only.** 2025 deadline chain: paper registration March 3, 2025; paper **and** supplementary submission March 7, 2025, 11:59pm HST; reviews released May 9, 2025; author rebuttals due May 16, 2025; main-conference paper decisions June 25, 2025, 11:59pm HST (all times Pacific/Honolulu). | re-verified 2026-11-23 |
| 3 | https://iccv.thecvf.com/Conferences/2025/AuthorGuidelines | 8-page limit including figures and tables, extra pages for cited references only; papers not anonymized, not on the template, or over eight pages excluding references are rejected without review; one-page rebuttal PDF on the author-kit template, anonymous and without external links; anonymity rules including "do not cite your public codebase — say code will be made publicly available"; arXiv posting not an anonymity violation; media embargo until acceptance with removal as the sanction; GitHub documents not treated as publications under dual submission; optional supplementary material that reviewers are encouraged but not obliged to read, code encouraged but not required; author LLM policy — authors "may use any tools they find productive" but are responsible for misrepresentation, inaccuracy or plagiarism, and papers citing non-existent material are rejected, possibly without review. Supplementary PDFs have no formatting requirement; videos, proofs, extra figures and tables are allowed; a "supplementary file size limit" is mentioned but its value is not given. No limitations or ethics section is required. A dataset claimed as a contribution must be available by the camera-ready. Still the newest published ICCV author guidelines. | re-verified 2026-12-28 |
| 4 | https://iccv.thecvf.com/Conferences/2025/ReviewerGuidelines | Reviewer-side rules: LLMs prohibited for writing reviews or meta-reviews (local or API); reviewers instructed on anonymity and arXiv. | 2026-07-08 |
| 5 | https://iccv.thecvf.com/Conferences/2025/Changes | The 2025 process changes: single submission deadline for paper + supplementary (replacing the historical two-deadline scheme, shortening the decision timeline); every author required to review unless holding another role, with exemptions for those new to or outside the vision community; 25-submission cap per author with desk rejection of the excess; strict review-deadline enforcement (late reviewers face desk rejection of all authored papers); definition of highly irresponsible reviewing (one-sentence reviews, LLM-generated reviews, irrelevant reviews, reviews overlooking substantial parts of a paper). | 2026-07-08 |
| 6 | https://iccv.thecvf.com/Conferences/2025/SubmissionCheckList | The official author-side submission checklist page for 2025. | 2026-07-08 |
| 7 | https://openreview.net/group?id=thecvf.com/ICCV/2025/Conference | The official ICCV 2025 OpenReview conference group — the live submission venue. | 2026-07-08 |
| 8 | https://openaccess.thecvf.com/menu and https://openaccess.thecvf.com/ICCV2025 | CVF open access publishes ICCV main-conference papers freely; ICCV papers additionally appear in IEEE Xplore as the version of record (IEEE/CVF co-sponsorship). Also used to verify exemplar papers (e.g., the Segment Anything ICCV 2023 page). | 2026-07-08 |
| 9 | https://www.thecvf.com/?p=137 | CVF upcoming-conferences list (updated July 28, 2026): ICCV 2027 in Hong Kong, October 2–8, 2027. The page no longer lists chairs; the official roster is now source 16. | re-verified 2026-11-23 |
| 10 | https://tc.computer.org/tcpami/awards/iccv-paper-awards/ | ICCV best-paper awards (the Marr Prize) under the IEEE Computer Society PAMI Technical Committee. | 2026-07-08 |
| 11 | https://iccv.thecvf.com/virtual/2025/awards_detail and https://x.com/ICCVConference | ICCV 2025 awards and official announcements, including the Marr Prize to "Generating Physically Stable and Buildable Brick Structures from Text" (BrickGPT; Pun, Deng, R. Liu, Ramanan, C. Liu, Zhu) and the "Next stop: #ICCV2027 Hong Kong" post. | 2026-07-08 |
| 12 | https://iccv25-findings.github.io/ and https://openreview.net/group?id=thecvf.com/ICCV/2025/Workshop/Findings | The ICCV 2025 Findings workshop: accepted technically sound papers that were rejected from or withdrawn during ICCV 2025 review; submissions June 30, 2025, notification ~July 9, 2025; did not accept work under review elsewhere or never peer reviewed. | 2026-07-08 |
| 13 | https://dblp.org/rec/conf/iccv/Lowe99.html (and sibling dblp `conf/iccv` records) | Venue verification for exemplars: Lowe's scale-invariant features paper at ICCV 1999 (pp. 1150–1157), and dblp cross-checks for the other exemplar rows. | 2026-07-08 |
| 14 | https://www.overleaf.com/latex/templates/iccv2025-author-kit/nwnvrwcqwcsh and https://github.com/cvpr-org/author-kit | The official ICCV 2025 author kit (LaTeX class with `\usepackage[review]{iccv}`, rebuttal template); the kit is maintained in the shared CVF `cvpr-org/author-kit` repository. | 2026-07-08 |
| 15 | https://iccv.thecvf.com/Conferences/2027 and https://iccv.thecvf.com/Conferences/2027/Dates | ICCV 2027 official site: Hong Kong Convention and Expo Center; meeting Sunday October 3 – Thursday October 7, 2027 (workshops/tutorials Oct 3–4, main conference Oct 5–7; the home page venue line says October 2–8); the full deadline chain in the table above; announcements dating the Call for Papers to December 26. | re-verified 2026-12-27 |
| 16 | https://iccv.thecvf.com/Conferences/2027/Committees | ICCV 2027 organizing committee: General Chairs Gang Hua (Inspiren), Nuria Oliver (Data-pop Alliance), Walter Scheirer (University of Notre Dame); Program Chairs Derek Hoiem (UIUC), Adriana Kovashka (University of Pittsburgh), Philippos Mordohai (Stevens Institute of Technology), Marcus Rohrbach (TU Darmstadt), Ping Tan (HKUST), Jingyi Yu (ShanghaiTech University). | re-verified 2026-12-27 |
| 17 | https://iccv.thecvf.com/Conferences/2027/CallForPapers | ICCV 2027 Call for Papers: topic list, dates, OpenReview group (https://openreview.net/group?id=thecvf.com/ICCV/2027/Conference), dual-submission window, submission-limit notice, mandatory reviewer service, publication and patent disclosure, LLM usage, contemporaneous work. States no page limit, template, anonymity wording, fee or rebuttal format. Links the IEEE submission policies (source 19). | checked 2026-12-27 |
| 18 | https://iccv.thecvf.com/Conferences/2027/AuthorGuidelines | ICCV 2027 Author Guidelines: placeholder reading "This document is not yet available." | checked 2026-12-28 |
| 19 | https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/ | IEEE submission policies, linked from the ICCV 2027 call: multiple submission and prior publication, disclosure of AI-generated content in the acknowledgments section (editing and grammar help exempt but recommended), statement of ethics oversight and consent for human or animal subjects. | checked 2026-12-27 |

## Verified 2025-cycle facts used in the skills

- ICCV 2025 ran October 19–23, 2025 in Honolulu, Hawai'i (workshops October 19–20,
  main conference October 21–23), under IEEE/CVF sponsorship.
- Submission ran on OpenReview: registration (title, abstract, authors, complete
  profiles) due March 3, 2025; the paper **and** supplementary material due together
  March 7, 2025, 11:59pm HST — the unified deadline was an announced 2025 change.
- Scale: 11,239 valid submissions, 2,699 accepted, a 24% acceptance rate (program-
  chair statistics as relayed by the official conference account and press).
- Format: 8 pages including figures and tables; extra pages for cited references
  only; official author kit with a one-page rebuttal template.
- Review timeline: reviews to authors May 9, 2025; one-page rebuttal due May 16,
  2025; main-conference paper decisions June 25, 2025, 11:59pm HST (Dates page,
  re-read 2026-11-23).
- Reviewer duty: every author served as a reviewer unless exempt (new to or outside
  the vision community) or holding another role; authors were capped at 25
  registered submissions; late or highly irresponsible reviewing was sanctioned by
  desk rejection of the reviewer's authored papers.
- 2025 enforcement outcome: 25 reviewers were found highly irresponsible and 29 of
  their authored papers were desk-rejected, including 12 that would otherwise have
  been accepted (program-chair announcement, widely mirrored).
- Reviewer LLM rule: reviews and meta-reviews may not be written with LLMs; LLM-
  generated reviews were listed among highly irresponsible behaviors.
- Author LLM rule (2025 Author Guidelines FAQ): authors may use any tools they find
  productive and remain responsible for misrepresentation, factual inaccuracy, or
  plagiarism; papers citing non-existent material are rejected and may be desk-
  rejected; "an LLM did it" is no defence. That FAQ asks for no disclosure statement
  (the IEEE policy linked from the 2027 call does; source 19).
- Supplement content (2025 Reviewer Guidelines FAQ): it may not contain results from an
  improved version of the method, or an updated or corrected version of the submitted PDF.
- Attendance (2025 Author Guidelines): authors agree that at least one author of an accepted
  paper registers for the conference and presents it there.
- Anonymity: double-blind; arXiv posting is not an author-side anonymity violation;
  authors must not cite their public codebase (write "code will be made publicly
  available"); papers under review are media-embargoed until acceptance, with
  removal from conference and proceedings as the sanction.
- Dual submission: GitHub documents are not publications for the policy's purposes.
- Publication: CVF open access (free) plus IEEE Xplore (version of record); no
  article-processing charge — and like every CS conference in this collection, ICCV
  has **no standing editor-in-chief**: General and Program Chairs rotate per
  edition.
- The Marr Prize (ICCV best paper) 2025 went to the BrickGPT paper; earlier Marr
  Prizes anchor the exemplars library (Mask R-CNN 2017, Swin Transformer 2021,
  ControlNet 2023).
- The Findings workshop (new in 2025) offered a peer-reviewed outlet for technically
  sound papers rejected from or withdrawn from the main conference.

## Reported but not officially re-verified (second-class; label as reported)

- 263 Highlight papers among the 2025 acceptances (~9.7% of accepted) and orals at
  roughly 0.56% of submissions — consistent across community trackers and press,
  not re-read from an official statistics page.

## Not stated, not yet published or open (2026-12-28; recheck each cycle)

- ICCV 2025 camera-ready: the 2025 Dates page lists no camera-ready deadline, and the 2025 Author
  Guidelines state no final-version page allowance or IEEE form (read 2026-12-28).
- ICCV 2025 supplement: the Author Guidelines mention a file size limit without its value and list
  no permitted file types (source 3).
- ICCV 2025 attendance: **待核实**. A web search on 2026-12-28 found no official figure; attendees'
  own reports say about 7,000.
- ICCV 2027, still unpublished on 2026-12-28: page limit and reference rule, author kit,
  anonymity and preprint wording, author-side LLM rule, rebuttal length and format,
  supplement size and file types, the per-author submission limit (promised by February 1,
  2027), reviewer guidelines and penalties, camera-ready page allowance, registration and
  presentation duties, and whether Findings recurs.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "ICCV",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": null, "note": "ICCV 2027 page limit not published yet (Author Guidelines 'not yet available' on 2026-12-28). ICCV 2025 allowed eight pages including figures and tables, excluding references, and rejected longer papers without review"},
    "page_limit_includes_references": {"value": null, "note": "not published yet for ICCV 2027; ICCV 2025 allowed extra pages containing only cited references"},
    "review_mode": {"value": "double-blind", "source": "https://iccv.thecvf.com/Conferences/2025/AuthorGuidelines", "note": "ICCV 2025 rule (last published guidelines); the ICCV 2027 call does not restate it"},
    "portal": {"value": "OpenReview, group thecvf.com/ICCV/2027/Conference; enrollment March 4, paper March 11, supplement March 18, 2027 (all AoE)", "source": "https://iccv.thecvf.com/Conferences/2027/CallForPapers", "note": "ICCV 2027"},
    "template": {"value": null, "note": "ICCV 2027 author kit not published yet; do not submit on the ICCV 2025 kit"},
    "supplement_policy": {"value": "ICCV 2027: separate deadline March 18, 2027 AoE, one week after the paper; size, format and content rules not published yet", "source": "https://iccv.thecvf.com/Conferences/2027/CallForPapers", "note": "ICCV 2025 made it optional, with reviewers encouraged but not obliged to read it, and barred citing a public codebase"},
    "preprint_policy": {"value": "ICCV 2025: arXiv/technical-report posting allowed and not an anonymity violation; no media discussion until acceptance", "source": "https://iccv.thecvf.com/Conferences/2025/AuthorGuidelines", "note": "ICCV 2025 rule; the ICCV 2027 wording is not published yet"},
    "llm_policy": {"value": "ICCV 2027 call links the IEEE submission policies: AI-generated text, figures, images or code must be disclosed in the acknowledgments (system, sections, level of use); editing and grammar help is exempt but disclosure is recommended", "source": "https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/", "note": "ICCV-specific author rule for 2027 not published yet; ICCV 2025 allowed any tools, held authors responsible, and rejected papers citing non-existent material. The 2027 call bars reviewers and chairs from uploading submissions to services that save or train on them, and says the conference will use LLMs in selected parts of reviewing"},
    "required_statements": {"value": null, "note": "not published yet for ICCV 2027; ICCV 2025 listed none for the manuscript"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://conferences.ieeeauthorcenter.ieee.org/author-ethics/guidelines-and-policies/submission-policies/", "note": "only if the paper contains AI-generated content (IEEE policy linked from the ICCV 2027 call); keep the wording anonymous and confirm placement in the 2027 Author Guidelines"},
    "submission_fee": {"value": null, "note": "not stated on the official pages as of 2026-12-28"},
    "abstract_words_max": {"value": null, "note": "not stated on the official pages as of 2026-12-28"}
  }
}
```
