# Official Source Map - ACM SIGCOMM

Access date: 2026-07-09 (SIGCOMM 2026 snapshot); 2026-11-24 (first SIGCOMM 2027 pass, SIGCOMM
2025 Call for Artifacts, sigcomm.org award pages). The SIGCOMM 2027 home page, Call for Papers,
submission instructions, organizing committee, program overview, Call for Pods, camera-ready page,
HotCRP site and LaTeX template were **re-verified 2026-12-27** by direct fetch with `curl`; the home,
call, camera-ready, registration and HotCRP deadlines pages were **re-verified 2026-12-28**.

**Edition status, checked 2026-12-27.** The live edition is **SIGCOMM 2027**, the **41st**
edition of the ACM SIGCOMM conference, **August 8-12, 2027, Queen Sirikit National Convention
Center, Bangkok, Thailand**. **One paper deadline: February 2, 2027, AoE** ("a hard deadline and
no extensions will be given"); no separate abstract-registration date is published. SIGCOMM 2026
(Denver, August 17-21, 2026) has met; its rows below are labelled history.

**The CFP text changed after this map's 2026-11-24 reading**, although the site's news list still
dates the CFP October 19, 2026 and announces no revision. As read on 2026-12-27:

- papers are submitted to, and accepted into, the **PACMNET** SIGCOMM issue (Proceedings of the
  ACM on Networking) rather than conference proceedings;
- the earlier third outcome, acceptance into CCR, **is gone**; in its place is a **journal-only
  option** for papers that have PC support but need a **major revision**, in a journal still under
  discussion ("further details in January");
- decisions of **minor or major revision** are overseen by a PC shepherd, and **every acceptance is
  conditional** on the shepherd's approval; there is still **no author response period**;
- the deadline now carries a time zone (AoE), and the recommended class is
  `\documentclass[sigplan,review]{acmart}`, with an official template.

Reopen the CFP before submitting: it has changed once without notice and promises more in January.

This map records the official sources behind every SIGCOMM-specific fact in this pack.
SIGCOMM reissues its Call for Papers, single-deadline calendar, track list, formatting rules,
review model, and artifact policy for every edition, so a number that held for SIGCOMM 2026 is
not evidence for SIGCOMM 2027. Reopen the current `conferences.sigcomm.org/sigcomm/<year>` pages
and the per-edition HotCRP site before giving submission-ready advice.

## Access-method note

On 2026-07-09 direct fetches of `conferences.sigcomm.org`, `sigcomm.org`, `sigcomm26.hotcrp.com`,
and `dblp.org` returned **HTTP 403**, and the 2026 facts were read through search-engine
renderings of the exact official URLs. On 2026-11-24 and **2026-12-27** the conference site and
HotCRP answered direct `curl` requests (HTTP 200; the site's robots.txt asks for a 20-second
crawl delay, which was kept), so every SIGCOMM 2027 fact below was read from the live page text.
`dl.acm.org` returned HTTP 403, so PACMNET's author guidelines were read in an Internet Archive copy
of 2025-02-21 and its open-access page through a search rendering, both on 2026-12-28 (rows 12, 13).

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://conferences.sigcomm.org/sigcomm/2027/ | SIGCOMM 2027 identity: the 41st edition, August 8-12, 2027, Queen Sirikit National Convention Center, Bangkok, Thailand; news items "October 19, 2026 — Call for Papers and Submission Instructions posted" and "December 10, 2026 — Call for Pods posted"; upcoming deadline "Tuesday, February 2, 2027 — Main Conference Paper Submission". | 2026-12-27 |
| 2 | https://conferences.sigcomm.org/sigcomm/2027/cfp/ | SIGCOMM 2027 CFP (current text): papers accepted to **PACMNET**; journal-only option for major-revision papers (journal not named, details expected in January); "collaborative reviewing" with at least three non-conflicted PC reviewers and a single, relatively short consensus review; all acceptances conditional on an assigned shepherd, who oversees minor and major revisions and must approve appendix necessity; **no author response period**; authors may decline the invitation to present, but those who accept owe a **video** and an in-person discussion-session presentation, with a smaller set also given single-track plenary talks (not a quality mark); a reciprocal reviewer per submission (normally holding a PhD); general-accessibility criterion; research and experience tracks (experience judged on depth of insight; titles prefixed "Experience:"; surveys and tutorials out of scope); two-column 10-point format, up to 12 pages plus unlimited references and optional appendices that reviewers need not read; ORCID required at submission; official publication date July 18th, 2027 for papers accepted after a minor revision; at most eight submissions per author across both tracks; an ethics description on the submission form; GenAI under the ACM Policy on Authorship with compliance stated on the form; voluntary artifact evaluation for papers accepted to the PACMNET SIGCOMM issue, with badges printed on the paper. | 2026-12-27 |
| 3 | https://conferences.sigcomm.org/sigcomm/2027/submission/ | Submission instructions: "submit a paper to PACMNET" on `sigcomm27.hotcrp.com` **by February 2, 2027 AoE** (hard deadline, no extensions); paper body at most twelve (12) single-spaced, two-column pages including figures and tables, pre-reference content over 12 pages not reviewed; main-body claims cannot depend on appendix experiments; Letter paper, ACM double-column text block, 10-point font or larger, no more than 55 lines per column; `\documentclass[sigplan,review]` recommended for LaTeX; author block must state the paper number and page counts (e.g. "Paper #N, 12 pages body, 14 pages total"); abstract of no more than 200 words; numbered pages; PDF only; file under 15 MB; Banal format check with possible rejection for substantial violations; registration metadata (track, ethical concerns, PC conflicts); double-blind anonymity rules (experience papers may name the company or system but not the authors); arXiv/technical reports and talks permitted; ethics considerations (IRB approval should be mentioned); prior-workshop-paper handling with an anonymized self-citation; post-acceptance title/author changes need chair approval. | 2026-12-27 |
| 3a | https://github.com/epfl-laser/sigcomm27-latex-template | The LaTeX template linked from the submission instructions: `\documentclass[sigplan,review]{acmart}`, folios on, a "Paper #" author line; README repeats the 12-page body, 200-word abstract and 15 MB limits. | 2026-12-27 |
| 4 | https://conferences.sigcomm.org/sigcomm/2027/organization/ | SIGCOMM 2027 General Chairs Kanchana Kanchanasut (Asian Institute of Technology) and Jim Kurose (University of Massachusetts Amherst); Program Chairs Ranjita Bhagwan (Google), Nate Foster (EPFL and Jane Street), Aurojit Panda (New York University) and Scott Shenker (University of California, Berkeley); Publication Chairs Romain Fontugne (Internet Initiative Japan) and Zhaowei Tan (University of California, Riverside). | 2026-12-27 |
| 5 | https://conferences.sigcomm.org/sigcomm/2027/cameraready/ | **Still the SIGCOMM 2026 text** on 2026-12-27: it states the 2026 deadline (July 3, 2026 23:59 UTC) and the 2026 proceedings format (`\documentclass[sigconf,9pt]{acmart}`, TAPS, PDF plus source, shepherd approval by HotCRP comment). It predates the move to PACMNET, so neither its date nor its format is evidence for 2027. | 2026-12-27 |
| 6 | https://sigcomm27.hotcrp.com and https://sigcomm27.hotcrp.com/deadlines | The SIGCOMM 2027 submission site. It now exists (it did not on 2026-11-24) and accepts account creation, but stated "Submissions are currently closed", and its deadlines page listed no dates. | 2026-12-27 |
| 6a | https://conferences.sigcomm.org/sigcomm/2027/pods/ and https://conferences.sigcomm.org/sigcomm/2027/program/overview/ | Call for Regional Pods (proposals encouraged by June 30) and a placeholder program: community-building workshop August 8, workshops August 9, technical sessions August 10-12, 2027. | 2026-12-27 |
| 7 | https://conferences.sigcomm.org/sigcomm/2025/cf-artifacts/ | SIGCOMM Call for Artifacts (2025 edition, the latest published; no 2026 or 2027 call page exists — `/2027/cf-artifacts/` still returned 404 on 2026-12-27): artifact evaluation open to accepted papers; authors choose the criteria at artifact submission; **two** ACM badges awarded — Artifacts Available (permanent public retrieval) and Artifacts Evaluated - Functional; 2025 dates: artifact submission August 15th, 2025 23:59 UTC, reviews September 15th, author response September 16th to 30th, notification October 14th, 2025. | 2026-11-24 |
| 8 | https://www.sigcomm.org/awards/acm-sigcomm-test-of-time-paper-award | ACM SIGCOMM Test of Time Paper Award: recognizes papers published 10 to 12 years earlier in CCR or any SIGCOMM-sponsored or co-sponsored conference; the canonical source for aging SIGCOMM exemplars. | 2026-11-24 |
| 9 | https://www.sigcomm.org/awards/best-paper-award | ACM SIGCOMM Best Paper Award page: per-edition best-paper recognition. | 2026-11-24 |
| 10 | https://www.sigcomm.org/events/sigcomm-conference | SIGCOMM's standing identity as the ACM SIGCOMM flagship on Applications, Technologies, Architectures, and Protocols for Computer Communication, and its single annual conference. | 2026-11-24 |
| 11 | https://dblp.org/db/conf/sigcomm/ (read via search renderings) | Exemplar verification: SIGCOMM edition, proceedings title, author list, and page range for the papers in `exemplars/library.md`. | 2026-07-09 |
| 12 | https://dl.acm.org/journal/pacmnet/author-guidelines | PACMNET's own (non-SIGCOMM) author guidelines: 'the standard "acmsmall" journal ACM format' (single column), no more than 16 pages plus references and up to four appendix pages. They do not describe the SIGCOMM issue. | 2026-12-28 (copy of 2025-02-21 at https://web.archive.org/web/20250221205753/https://dl.acm.org/journal/pacmnet/author-guidelines) |
| 13 | https://dl.acm.org/journal/pacmnet/open-access | 2027 subsidised APC for "Proceedings of the ACM" articles outside ACM Open: $500 with at least one ACM/SIG member author, $750 otherwise. | 2026-12-28 (search rendering; the same rates are printed in the 2027 calls of the PACM venues PLDI, POPL and SIGMETRICS) |
| 14 | https://conferences.sigcomm.org/sigcomm/2027/registration/ | Still the SIGCOMM 2026 text and rates (early full conference plus workshops $1,100 member, $1,515 non-member). No 2027 rate. | 2026-12-28 |

### SIGCOMM 2026 sources (history, read 2026-07-09 via search renderings)

| # | Source URL | What it verified for the 2026 edition | Access date |
|---|---|---|---|
| H1 | https://conferences.sigcomm.org/sigcomm/2026/ | 40th edition, August 17-21, 2026, Colorado Convention Center, Denver, Colorado, USA (re-read directly 2026-11-24). | 2026-11-24 |
| H2 | https://conferences.sigcomm.org/sigcomm/2026/cfp/ | 2026 CFP: research and experience tracks; 12-page body; double-blind; early notification for consensus rejects; rebuttal for discussion-phase papers; shepherd-run one-shot revision ending in accept or reject only (one-shot section re-read directly 2026-11-24). | 2026-11-24 |
| H3 | https://conferences.sigcomm.org/sigcomm/2026/submission/ | 2026 submission mechanics: abstract registration, then full paper on HotCRP. | 2026-07-09 |
| H4 | https://sigcomm26.hotcrp.com/ and https://sigcomm26.hotcrp.com/deadlines | 2026 clock: abstract registration January 30, 2026 (AoE), full paper February 6, 2026 (AoE). | 2026-07-09 |
| H5 | https://conferences.sigcomm.org/sigcomm/2026/cameraready/ | 2026 camera-ready due in HotCRP July 3, 2026 23:59 UTC; PDF plus source through ACM TAPS. | 2026-07-09 |

## Verified facts used in the skills (SIGCOMM 2027, re-verified 2026-12-27)

- SIGCOMM 2027 is the **41st** edition, **August 8-12, 2027, Queen Sirikit National Convention
  Center, Bangkok, Thailand** (source 1).
- **One deadline: full paper February 2, 2027, AoE**, a hard deadline with no extensions
  (sources 1, 3). No separate abstract-registration date is published; track, topics, ethics
  description, conflicts and the reciprocal reviewer are entered on the submission form
  (sources 2, 3). HotCRP exists but was not accepting submissions on 2026-12-27 (source 6).
- **Publication venue (new for 2027): PACMNET.** The submission page asks authors "to submit a
  paper to PACMNET in response to this call", and accepted papers form the PACMNET SIGCOMM issue
  (sources 2, 3).
- **Two tracks**, research and experience. Experience-track papers present insights from deploying
  or operating networks and are judged on the **depth of those insights**, not on deployment size
  or duration, and their titles start with **"Experience:"**; surveys and tutorials are out of
  scope (source 2).
- **Format:** paper body (everything before references and appendices) **at most 12
  single-spaced pages including figures and tables**; pre-reference content longer than 12
  pages is **not reviewed**; references and optional appendices may run as long as needed, but
  reviewers are not required to read appendices and main-body claims cannot depend on appendix
  experiments. Letter paper, ACM double-column, **10-point** font or larger, **55** lines per
  column at most; recommended `\documentclass[sigplan,review]{acmart}` or the official template;
  numbered pages; an author block stating "Paper #N, 12 pages body, 14 pages total"-style counts;
  **abstract of no more than 200 words**; PDF only, **under 15 MB**; Banal format checking, with
  possible rejection for substantial violations (sources 2, 3, 3a).
- **ORCID** for authors is required at submission time (source 2).
- **Double-blind**; experience-track papers may name the company or system but never the
  authors; arXiv/technical reports and talks are permitted; prior workshop papers are cited
  anonymously and explained on the form (source 3).
- **Review model (new for 2027):** "collaborative reviewing" — at least three non-conflicted PC
  members discuss a paper from the start and, after the decision, write **one relatively short
  consensus review**. There is **no author response period** (source 2).
- **Outcomes (as the current CFP describes them)** (source 2):
  - *minor revision*, overseen by a PC shepherd, leading to acceptance in **PACMNET** and an
    **invitation to present** at the conference; official publication date July 18th, 2027;
  - *major revision* for papers with PC support: a **journal-only option**. These papers "will not
    appear at the SIGCOMM conference". The journal is unnamed and terms are expected in January;
  - rejection (rejected papers stay confidential).
  All acceptances are conditional on the shepherd's approval, and authors interact with the
  shepherd during the revision period. The CFP does not number or define the decision categories
  more precisely than this.
- **Presentation (new for 2027):** authors may accept a paper's publication and **decline** the
  invitation to present. Those who accept supply a **video** and attend to present at an
  **in-person small-scale discussion session**; a small subset also gets a single-track
  **plenary** talk with a talk shepherd and a respondent; remote "pods" continue (source 2).
- **Reciprocal reviewing:** every submission names an author willing to review; a reciprocal
  reviewer may be asked to review as many papers as they submitted and, except in exceptional
  circumstances, must hold a PhD (source 2).
- **Submission cap:** at most **eight** submissions per author across both tracks; surplus
  submissions are desk-rejected, and the cap also applies to authorship changes on accepted
  papers (source 2).
- **General accessibility** is an explicit criterion: the PC will reject papers whose motivation or
  approach most SIGCOMM attendees would likely not understand (source 2).
- **Ethics:** every paper describes any ethical issues on the submission form; papers with
  significant issues must discuss them in the paper, and IRB approval should be mentioned
  (sources 2, 3).
- **Generative AI:** governed by the ACM Policy on Authorship; authors state compliance on the
  submission form (source 2).
- **Publication date:** **July 18th, 2027** for papers accepted after a minor revision, three
  weeks before the conference (relevant to patent filings) (source 2).
- **Artifact evaluation** is voluntary, for papers accepted to the PACMNET SIGCOMM issue, run by a
  separate committee, and has no influence on acceptance; successful artifacts receive badges
  printed on the paper (source 2). The latest published Call for Artifacts (SIGCOMM 2025)
  awarded **two** ACM badges — **Artifacts Available** and **Artifacts Evaluated - Functional**
  (source 7); a "Results Reproduced" badge was not offered in that call.
- SIGCOMM confers a **Test of Time Paper Award** (10-12-year lookback) and a per-edition **Best
  Paper Award**; these anchor the exemplar canon (sources 8, 9; read 2026-11-24).

## SIGCOMM 2026 (history, verified 2026-07-09)

- 40th edition, August 17-21, 2026, Colorado Convention Center, Denver (H1).
- Abstract registration **January 30, 2026** and full paper **February 6, 2026** (AoE; shown as
  6:59:59 AM EST the next morning on HotCRP) (H4).
- Review pipeline: early notification for consensus rejects; rebuttal for papers reaching the
  discussion phase; a shepherd-run **one-shot revision** — merits summary plus required changes,
  resubmitted about a month later, re-reviewed by the same reviewers where possible, ending in
  accept or reject only (H2). SIGCOMM 2027 has no early-reject notice or rebuttal in its CFP, and
  its revisions run under a different, shepherded minor/major scheme.
- Camera-ready due **July 3, 2026, 23:59 UTC** in HotCRP via TAPS, PDF plus source, 12-page body in
  `\documentclass[sigconf,9pt]{acmart}`, shepherd approval by HotCRP comment (H5, source 5).

## Organizers and fee model

- SIGCOMM is the flagship conference of **ACM SIGCOMM** (the ACM Special Interest Group on Data
  Communication). Like every CS/networking conference in this collection, it has **no standing
  editor-in-chief**; the rotating analogue is the per-edition General Chairs and Program
  Chairs. **SIGCOMM 2027:** General Chairs **Kanchana Kanchanasut** (Asian Institute of
  Technology) and **Jim Kurose** (University of Massachusetts Amherst); Program Chairs
  **Ranjita Bhagwan** (Google), **Nate Foster** (EPFL and Jane Street), **Aurojit Panda** (New
  York University) and **Scott Shenker** (University of California, Berkeley) (source 4).
- The SIGCOMM 2027 pages state **no submission fee and no article-processing charge (APC)**.
  Accepted papers appear in PACMNET, a gold open-access "Proceedings of the ACM" journal. For authors
  outside ACM Open, ACM's 2027 subsidised rate for those journals is **$500** with an ACM/SIG member
  author and **$750** without (source 13). The 2027 calls of three other PACM venues print the same
  figures, e.g. https://pldi27.sigplan.org/track/pldi-2027-papers. `dl.acm.org` refuses direct reads
  (HTTP 403), so confirm the rate on ACM's page before budgeting.

## Not published yet (state confirmed 2026-12-28; recheck, first in January 2027)

- **The journal-only option:** which journal, on what terms and timetable, and whether authors
  who decline it may resubmit elsewhere freely. The CFP says the chairs are "engaged in discussions
  with a top journal and expect to be able to give further details in January".
- SIGCOMM 2027 **decision date**, **revision timetable** and **final-version deadline**: the CFP gives
  none, and `/2027/cameraready/` still shows the 2026 text.
- The **final (published) format** of the SIGCOMM issue: the 2027 pages give only the submission
  format. PACMNET's regular articles use single-column `acmsmall` (source 12).
- A HotCRP registration step: the `/deadlines` page lists no dates.
- The SIGCOMM 2027 **Call for Artifacts** (badge set, dates): `/2027/cf-artifacts/` returns 404; only
  the 2025 call is published.
- The format and length of the 2027 **video** and of the small-scale discussion sessions ("at a
  later date").
- **Registration** rates and travel-grant terms for Bangkok: the 2027 registration page still shows
  2026 (source 14).

## Still cycle-volatile

The deadline date and time-zone rendering, track list, page budget, anonymization wording, the
review model (collaborative reviewing in 2027; early reject/rebuttal/one-shot revision in 2026),
the PACMNET and journal-only publication routes, presentation formats, artifact badges, camera-ready toolchain, HotCRP
site name, submission cap and registration duties. Every skill treats the numbers above as a
SIGCOMM 2027 snapshot, not a standing rule.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "ACM SIGCOMM 2027",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 12, "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/", "note": "SIGCOMM 2027 paper body: everything before references and appendices, single-spaced, figures and tables included; over-length bodies are not reviewed"},
    "page_limit_includes_references": {"value": false, "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/"},
    "abstract_words_max": {"value": 200, "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/"},
    "review_mode": {"value": "double-blind", "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/"},
    "conditional_statements": {"value": ["ethics_approval"], "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/", "note": "every paper describes ethical issues on the submission form; papers raising significant issues must discuss them in the paper and should mention IRB approval"},
    "template": {"value": "ACM acmart two-column, \\documentclass[sigplan,review]{acmart} recommended (official template linked from the instructions), Letter paper, 10-point or larger, at most 55 lines per column; author block 'Paper #N, X pages body, Y pages total'; numbered pages", "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/"},
    "file_format": {"value": "PDF only, under 15 MB", "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/"},
    "portal": {"value": "HotCRP (sigcomm27.hotcrp.com; site up but submissions closed on 2026-12-27); deadline February 2, 2027 AoE, no extensions; submission is to PACMNET", "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/"},
    "supplement_policy": {"value": "optional appendices after the references, unlimited; reviewers need not read them and main-body claims cannot depend on them; may include anonymized videos, datasets and code", "source": "https://conferences.sigcomm.org/sigcomm/2027/cfp/"},
    "preprint_policy": {"value": "arXiv and institutional technical reports and talks permitted; prior workshop paper cited anonymously and explained on the form", "source": "https://conferences.sigcomm.org/sigcomm/2027/submission/"},
    "llm_policy": {"value": "ACM Policy on Authorship governs generative-AI use; compliance stated on the submission form", "source": "https://conferences.sigcomm.org/sigcomm/2027/cfp/"},
    "data_code_policy": {"value": "voluntary artifact evaluation for papers accepted to the PACMNET SIGCOMM issue, by a separate committee, no influence on acceptance; badges printed on the paper", "source": "https://conferences.sigcomm.org/sigcomm/2027/cfp/"},
    "submission_fee": {"value": null, "note": "no submission fee stated on the official SIGCOMM pages as of 2026-12-27; costs are carried by registration"},
    "apc": {"value": "none for authors covered by ACM Open; otherwise the 2027 subsidised rate for Proceedings of the ACM articles: USD 500 with an ACM/SIG member author, USD 750 without", "source": "https://dl.acm.org/journal/pacmnet/open-access", "note": "read as a search rendering on 2026-12-28; the SIGCOMM 2027 pages themselves state no APC"}
  }
}
```
