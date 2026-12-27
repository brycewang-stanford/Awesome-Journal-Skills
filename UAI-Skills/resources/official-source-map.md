# Official Source Map - UAI

Access date: 2026-07-08 (UAI 2026 pages, first pass; re-read 2026-11-23). The pack was moved
to the **UAI 2027** cycle on 2026-12-27: call for papers, submission instructions, important
dates, conflict-of-interest page, code of conduct and the UAI 2027 LaTeX template were
re-read 2026-12-27 by direct page loads of `auai.org`; home page, call, submission instructions
and important dates **re-verified 2026-12-28** the same way.

**Edition status, checked 2026-12-28.** The current call is **UAI 2027**, the 43rd edition:
The Carlu, Toronto, Canada, August 16–20, 2027, submissions January 25 – February 26, 2027
(23:59 AoE). Its pages carry the stamp "Last updated: December 14, 2026" (source 1), and the
AUAI home page (source 7) lists it as the upcoming conference. UAI 2026 (42nd, Amsterdam,
August 17–21, 2026) has met and is published as PMLR volume 337 (source 14). Not yet posted for
2027, each returning HTTP 404 on 2026-12-28: organizing committee, reviewer/AC instructions,
camera-ready instructions, registration and venue pages. For those topics the UAI 2026 facts
below are the most recent ones UAI has stated, and they are labelled 2026.

This map records the official sources behind every UAI-specific fact in this pack.
UAI policies are set per edition by that year's chairs; reopen the current Call for
Papers, submission instructions, important-dates page, OpenReview group, and code of
conduct before giving submission-ready advice.

**Access-method note:** every `auai.org/uai2027/` page cited below, the 2027 template ZIP, the
AUAI home page and the PMLR v337 page answered a direct `curl` fetch on 2026-12-27. The
OpenReview group page renders its content by script, so the group's existence, title, location
and contact were confirmed through OpenReview's public API instead. The `auai.org/uai2026/`
pages were last read in full on 2026-11-23. The older PMLR and GitHub rows keep their
2026-07-08 date (read then through search renderings of the exact URLs, because the network used
at the time blocked direct fetches).

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://www.auai.org/uai2027/call_for_papers | UAI 2027 identity (43rd edition), Toronto, Aug 16–20, 2027, "in-person conference with virtual elements"; submission opens Jan 25, 2027 and closes Feb 26, 2027 (23:59 AoE); suggested OpenReview account creation by Jan 25, 2027; reviews Apr 23; discussion Apr 23 – May 7; notification Jun 1; double-blind review on technical correctness, novelty, justification of claims, clarity of writing; code/data strongly encouraged; posters and spotlights for all accepted papers (physically or remotely), longer talks for selected ones; PMLR publication; signed by Program Chairs Tom Claassen and Jiji Zhang. | 2026-12-27 |
| 2 | https://www.auai.org/uai2027/submission_instructions | UAI LaTeX template required; single PDF of at most 20 MB; main part at most 8 pages; unlimited references and appendices in the same file, appendices on a new page; overlength or format-violating manuscripts "will be desk-rejected"; optional supplementary ZIP up to 50 MB that reviewers need not consider; **mandatory AI-use statement** immediately before the References, uncounted; **reciprocal reviewing** (one nominated author per submission; at most five submissions per nominee; authors with three or more submissions must serve; limited exemptions); no author on more than 10 papers; Program, Workflow and Scientific Integrity Chairs cannot submit; double-blind rules; dual-submission rules; author list final at the deadline; at least one author of each accepted paper registers; split of the discussion period; post-decision publicity; contact uai2027chairs+program@gmail.com. | 2026-12-27 |
| 3 | https://www.auai.org/uai2027/important_dates | 2027 timetable: submission (incl. supplementary material) Feb 26; reviews released Apr 23; author response/discussion Apr 23 – May 7; notification Jun 1; camera-ready Jul 8 (all 23:59 AoE); tutorials Aug 16, main conference Aug 17–19, workshops Aug 20, 2027. | 2026-12-27 |
| 4 | https://www.auai.org/uai2027/public/formatting/uai2027-template.zip | Official 2027 template (`uai2027.cls`): geometry and style may not be modified, no `\vspace` squeezing; author block is stripped automatically unless the `accepted` option is passed; author–year citations; back matter order Author Contributions (optional), Acknowledgements (optional), **AI Use Statement (mandatory)**, References, none counted toward the page limit; the AI statement should not exceed half a page (one column); appendices follow the references in single-column format. | 2026-12-27 |
| 5 | https://openreview.net/group?id=auai.org/UAI/2027 | UAI 2027 OpenReview site named in the call; the venue group is `auai.org/UAI/2027/Conference`. | 2026-12-27 (public API) |
| 6 | https://www.auai.org/uai2027/code_of_conduct | Code of conduct: applies to attendees, organizers, reviewers, area chairs, speakers, sponsors and volunteers, on-site and on official channels including social media; names fabrication, falsification and plagiarism as misconduct; organizers may cancel registrations or exclude people from future UAI conferences. | 2026-12-27 |
| 7 | https://www.auai.org/ | The Association for Uncertainty in Artificial Intelligence (AUAI) as the organizing body, and the conference series index; lists the 43rd conference, Toronto, 16–20 August 2027, as upcoming. | 2026-12-27 |
| 8 | https://proceedings.mlr.press/v286/ | UAI 2025 = 41st edition, Rio Othon Palace, Rio de Janeiro, 21–25 Jul 2025; PMLR Volume 286, published 2025-07-11, edited by Silvia Chiappa and Sara Magliacane. | 2026-07-08 |
| 9 | https://proceedings.mlr.press/v244/ (also v216, v180, v161, v124, v115) | PMLR volume ↔ UAI edition mapping used throughout the pack: v115 = 2019 (Tel Aviv; https://proceedings.mlr.press/v115/, read 2026-12-28; the 2008–2018 editions are PMLR reissues R6–R16, e.g. https://proceedings.mlr.press/r16/, published October 4, 2026), v124 = 2020 (virtual), v161 = 2021 (online), v180 = 2022 (Eindhoven), v216 = 2023 (Pittsburgh), v244 = 2024 (Barcelona), v286 = 2025 (Rio), v337 = 2026 (Amsterdam, source 14). Volume editors per edition confirm rotating chairs. | 2026-07-08 |
| 10 | https://github.com/mlresearch/v244 and https://github.com/mlresearch/v161 | Machine-readable PMLR paper metadata (titles, authors, pages) used to verify every exemplar row in `exemplars/library.md`. | 2026-07-08 |
| 11 | https://www.auai.org/uai2026/instructions_for_reviewers_and_area_chairs | **2026 only** (no 2027 page yet): bidding Mar 2–9; review writing Mar 21 – Apr 11; reviewer+AC discussion May 2–8; reviewers asked to state clearly what clarification they want; LLMs may not be used to write reviews or meta-reviews except as grammar assistants. | 2026-11-23 |
| 12 | https://www.auai.org/uai2026/camera-ready_instructions | **2026 only** (no 2027 page yet): up to 9 pages of content plus unlimited references and appendices in the same file; `\documentclass[accepted]{uai2026}`; final PDF, LaTeX source ZIP and signed PMLR license agreement on OpenReview; optional supplementary ZIP and code/video links; title and author list frozen; no layout tricks. | 2026-11-23 |
| 13 | https://www.auai.org/uai2026/registration | **2026 only** (no 2027 page yet): at least one author registered per paper (online-only allowed if unable to attend); in-person EUR 350 student / 550 non-student before July 14 (450 / 650 after); online-only EUR 200 / 250 (250 / 300 after); no refunds, no on-site registration. | 2026-11-23 |
| 14 | https://proceedings.mlr.press/v337/ | UAI 2026 = PMLR Volume 337, published August 6, 2026, edited by Emilija Perković and Daniel Malinsky; conference held at KIT, Amsterdam, 17–21 August 2026. | 2026-12-27 |
| 15 | https://www.auai.org/uai2026/submission_instructions , https://www.auai.org/uai2026/call_for_papers , https://www.auai.org/uai2026/important_dates and https://www.auai.org/uai2026/organizing_committee | The superseded UAI 2026 rules and dates (deadline Feb 25, 2026; PDF cap 15 MB; no AI statement; author-volunteer reviewing clause) and the 2026 leadership: General Chairs Sara Magliacane and Silvia Chiappa, Program Chairs Emilija Perković and Daniel Malinsky. Kept as history. | 2026-11-23 |
| 16 | https://www.auai.org/uai2027/conflict_of_interest and https://www.auai.org/uai2027/subject_areas | Conflicts are declared in OpenReview profiles: domain conflicts for at least the last three years, personal conflicts under "Advisors & Other Relations"; false declarations may lead to rejection without review. Non-exhaustive subject-area list. | 2026-12-27 |

## Verified 2027-cycle facts used in the skills

- UAI 2027 is the 43rd Conference on Uncertainty in Artificial Intelligence, held August
  16–20, 2027 at The Carlu, Toronto, Canada, as an in-person conference with virtual elements;
  tutorials Monday, main conference Tuesday–Thursday, workshops Friday (the venue is named on
  https://www.auai.org/uai2027/).
- Submissions run on OpenReview from January 25, 2027 to **February 26, 2027**, 23:59 AoE;
  supplementary material is due at the same time. An OpenReview account is required; the call
  suggests creating it by January 25, with an institutional email address. No separate
  abstract-registration deadline is posted.
- Format: UAI LaTeX template (`uai2027.cls`); main part ≤ 8 pages; unlimited references and
  appendices after the main part **in the same PDF**, appendices starting on a new page; single
  PDF ≤ **20 MB** (15 MB in 2026); optional supplementary ZIP (source code, data) ≤ 50 MB, which
  reviewers are not required to consider. An overlength main part or a format violation "will be
  desk-rejected (rejected without review)". Reviewers "primarily base their assessment" on the
  main part without appendices, so it must hold enough detail, "including proofs or proof
  sketches", to convince them (source 2, read 2026-12-28).
- **AI-use statement (new in 2027, mandatory).** Every submission must describe, immediately
  before the References, how AI tools were used in the research and preparation, or state
  explicitly that none were used. It does not count toward the page limit, the template asks
  for no more than half a page, and disclosure "does not in itself count against a
  submission". AI use for research and writing is generally permitted, LLMs and AI agents
  cannot be authors, and authors bear full responsibility for the content.
- **Reciprocal reviewing (new in 2027).** Each submission must nominate one qualified author to
  serve as reviewer or (senior) area chair. Qualified means at least one accepted publication at
  UAI, ICML, NeurIPS, ICLR, AISTATS, JMLR, TMLR, CVPR, AAAI, IJCAI, AIJ, JAIR, KDD or COLT, judged
  from the OpenReview profile. At most five submissions may share a nominee; an author with three
  or more submissions must serve on the Program Committee or Organising Committee. An exemption is
  possible only when no author qualifies, and no author may receive more than one. Reviewers who
  fail their duties risk desk rejection of every submission they co-author, and cannot see reviews
  of their own papers until their assigned reviews are done.
- **Submission cap (new in 2027):** no author may appear on more than 10 papers.
- Review is double-blind, supplementary material included: third person for own work, no names in
  acknowledgements, no detailed grant information; links that may reveal identity or affiliation
  are forbidden.
- Dual submission: nothing under review, accepted or published in a refereed venue with
  proceedings, including substantially identical manuscripts; arXiv, technical-report
  repositories and venues without proceedings do not count.
- The author list (names and order) is final at the submission deadline. After decisions,
  accepted papers (and rejected papers whose authors opt in) are made public on OpenReview with
  reviews, meta-reviews and author responses, and non-anonymous public commenting opens.
- Judged on: technical correctness, novelty, whether claims are supported by convincing evidence,
  clarity of writing; reproducibility and ethical aspects are also considered. Code and data
  availability is strongly encouraged, not required.
- 2027 pipeline: reviews released Apr 23; author response/discussion Apr 23 – May 7;
  notification Jun 1; camera-ready Jul 8. Source 2 splits the window: **Apr 23–30** is discussion
  among reviewers, authors and area chairs, and **May 1–7** is discussion among reviewers and
  (senior) area chairs. Plan on being heard by April 30. Bidding and review-writing dates are not
  posted for 2027.
- At least one author of each accepted paper must register. All accepted papers are presented in
  poster sessions and spotlight presentations (physically or remotely), selected papers get
  longer presentations, and all are published in a PMLR volume.
- UAI 2027 Program Chairs: **Tom Claassen and Jiji Zhang** (source 1). General Chairs are not
  posted. UAI has no standing editor-in-chief; leadership rotates per edition (2026 Program Chairs:
  Emilija Perković and Daniel Malinsky).
- UAI is organized by the AUAI; PMLR is open access. No author-side publication fee is
  stated on the UAI pages or the PMLR FAQ (https://proceedings.mlr.press/faq.html, read
  2026-12-27); registration is the stated cost.

## UAI 2026 facts still in use (no 2027 page yet)

- Camera-ready (2026): up to 9 pages of content plus unlimited references and appendices in one
  file, `accepted` class option, LaTeX source ZIP and signed PMLR license agreement on OpenReview
  (source 12).
- Registration (2026): online-only registration satisfied the one-author rule for authors who
  could not travel; fees EUR 350–650 in person and EUR 200–300 online (source 13).
- Reviewer side (2026): bidding Mar 2–9, reviews written Mar 21 – Apr 11, no LLM-written reviews or
  meta-reviews beyond grammar checking (source 11).

## Not posted for 2027 as of 2026-12-28 — recheck each cycle

The UAI 2027 site was read on 2026-12-28. Its menu lists only the call, important dates,
submission instructions, subject areas, conflicts of interest and code of conduct. Not there yet:

- 2027 organizing committee beyond the two Program Chairs; reviewer/AC instructions, bidding and
  review-writing dates, and the 2027 reviewer LLM policy.
- 2027 camera-ready page allowance and forms; registration fees, deadlines and whether online-only
  registration again satisfies the one-author rule.
- A submission fee, an abstract deadline, a reproducibility checklist and an artifact track or badge:
  neither the call nor the submission instructions mention any of them. OpenReview's own fee page (https://openreview.net/legal/payments, read 2026-12-27)
  describes a standard US$20 per-paper fee at *participating* venues and says each venue states its
  fee in its call.
- Response length caps: the submission instructions give the discussion dates and state no cap. The
  submission may be updated only until the paper deadline.
- Best-paper and award mechanics. The PMLR volume number of UAI 2027 is known only when PMLR
  publishes the volume. The last two came out shortly before the conference (v286 on July 11, 2025;
  v337 on August 6, 2026).

Resolved on 2026-12-27 and removed from this list: the next edition (UAI 2027, sources 1–4) and the
UAI 2026 PMLR volume number (v337, source 14).

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "UAI 2027",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 8, "source": "https://www.auai.org/uai2027/submission_instructions", "note": "UAI 2027. Main part only; references, appendices, the AI-use statement and other back matter do not count. Overlength is desk-rejected. Camera-ready allowance not posted for 2027 (it was 9 in 2026)"},
    "page_limit_includes_references": {"value": false, "source": "https://www.auai.org/uai2027/submission_instructions", "note": "unlimited references and appendices after the main part, same PDF (UAI 2027)"},
    "review_mode": {"value": "double-blind", "source": "https://www.auai.org/uai2027/submission_instructions", "note": "UAI 2027; accepted papers and their reviews are made public after decisions"},
    "required_statements": {"value": ["ai_use_disclosure"], "source": "https://www.auai.org/uai2027/submission_instructions", "note": "new in UAI 2027: mandatory AI-use statement immediately before the References, even when no AI tools were used; uncounted; the template asks for at most half a page"},
    "anonymized_supplement_required": {"value": true, "source": "https://www.auai.org/uai2027/submission_instructions", "note": "double-blind rules cover all supplementary material; identity-revealing links are forbidden"},
    "portal": {"value": "OpenReview (auai.org/UAI/2027/Conference), January 25 - February 26, 2027, 23:59 AoE; each submission nominates a reciprocal reviewer", "source": "https://www.auai.org/uai2027/call_for_papers"},
    "template": {"value": "UAI 2027 LaTeX template (uai2027.cls), unmodified", "source": "https://www.auai.org/uai2027/public/formatting/uai2027-template.zip"},
    "reference_style": {"value": "author-year citations, consistent citation and reference style (template uses natbib/plainnat)", "source": "https://www.auai.org/uai2027/public/formatting/uai2027-template.zip"},
    "file_format": {"value": "single PDF, at most 20 MB; appendices start on a new page after the references", "source": "https://www.auai.org/uai2027/submission_instructions"},
    "supplement_policy": {"value": "optional ZIP up to 50 MB (code, data), anonymized; reviewers not required to consider it", "source": "https://www.auai.org/uai2027/submission_instructions"},
    "preprint_policy": {"value": "arXiv, technical-report repositories and venues without proceedings are not dual submissions", "source": "https://www.auai.org/uai2027/submission_instructions"},
    "llm_policy": {"value": "AI tools generally permitted for research and writing, never as authors; authors fully responsible; a mandatory AI-use statement is required in every submission", "source": "https://www.auai.org/uai2027/submission_instructions"},
    "data_code_policy": {"value": "code and data release strongly encouraged, not required", "source": "https://www.auai.org/uai2027/call_for_papers"},
    "submission_fee": {"value": null, "note": "not stated on the UAI 2027 pages as of 2026-12-28 (registration fees apply to accepted papers)"},
    "abstract_words_max": {"value": null, "note": "not stated on the UAI 2027 pages as of 2026-12-28"}
  }
}
```
