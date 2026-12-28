# Official Source Map - KDD (ACM SIGKDD)

Access date: 2026-07-08 (KDD 2026 pages); 2026-11-23 (KDD 2027 Cycle 1 pages). All KDD 2027
track CFPs, the FAQ, the artifact-badging call and the organizing committee were
**re-verified 2026-12-27** by direct fetch, when the Cycle 2 calls were found posted. The home page,
FAQ, badging call, track calls and OpenReview public records were read again **2026-12-28**.

**Edition status, checked 2026-12-28.** The live edition is **KDD 2027**: August 1-5, 2027,
San Jose McEnery Convention Center, San Jose, USA. **The Second Cycle (Cycle 2) call is open
and is the one an author asking today needs.** All four tracks (Research, Applied Data
Science, Datasets and Benchmarks, AI for Sciences) print the same Cycle 2 dates, end-of-day
**AoE**, no extensions:

| KDD 2027 Cycle 2 milestone | Date (AoE) |
|---|---|
| Abstract deadline (author list and order frozen) | **January 18, 2027** |
| Paper deadline | **January 25, 2027** |
| Author rebuttal period | March 22 - April 4, 2027 |
| Notification | May 3, 2027 |
| Camera-ready | May 17, 2027 |

The deadline is in **January**, not February: the Cycle 1 calls and the FAQ still speak of
"the February 2027 deadline" / "the February Cycle", which is superseded by the dated Cycle 2
calls. Cycle 1 is closed (abstract July 19, paper July 26, 2026; notification November 14,
2026). Cycle 1 accepted papers have an artifact-badge deadline of **January 4, 2027** (AoE),
submitted "at the same time as the camera-ready version". KDD 2026 has met; its facts below
are labeled history.

**What Cycle 2 changed from Cycle 1.** Research cap **5** submissions per author (was 7), and
**1** for an author who has never published at KDD/WSDM/WWW/ICML/NeurIPS/ICLR or another
top-tier conference; a Blue Sky Track is named (all calls but Datasets and Benchmarks); AI for Sciences drops the 2-page extended
abstract and the "Generative AI Usage" section; Datasets and Benchmarks allows **one**
rebuttal response per paper, requires code and data at submission, and no longer states Cycle
1's rule that authors disclose generative-AI use in the submission form; no late withdrawal
after the rebuttal period in any track.

This map records the official sources behind every KDD-specific fact used in this pack.
KDD runs multiple submission cycles per year and revises its track CFPs, page budgets,
review mechanics, and ACM publication terms between cycles, so reopen the current-cycle
CFP for the specific track (Research, Applied Data Science, Datasets and Benchmarks, or
AI for Sciences) plus the matching OpenReview group before giving deadline- or
policy-sensitive advice.

**Access-method note.** On 2026-07-08 the KDD 2026 rows were read through web-search
renderings of the exact official pages, because direct fetches were blocked. On 2026-11-23
and **2026-12-27** the `kdd2027.kdd.org` pages answered direct `curl` fetches (robots.txt
allows them) and were read directly; each track page carries both a "Second Cycle" and a
"First Cycle" tab, so check which one you are reading. The homepage's "OpenReview Data Leak"
link (source 6) still returned HTTP 404. The OpenReview group pages load by script, so on
2026-12-27 the Cycle 2 groups and submission forms were read from OpenReview's own public API
(source 7d), without login. On **2026-12-28** `www.acm.org` refused the request (HTTP 403), so the ACM
APC waiver policy was read in a Wayback Machine snapshot of 2026-11-11 (source 14).

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://kdd2027.kdd.org/ | KDD 2027 identity: ACM KDD 2027, August 1-5, 2027, San Jose McEnery Convention Center, San Jose, USA; links to the four track CFPs, the calls for artifact badging, workshop proposals and the Undergraduate Consortium, the FAQ, and an "OpenReview Data Leak" notice. No Blue Sky call is linked. | 2026-12-27 (direct fetch) |
| 2 | https://kdd2027.kdd.org/research-track-call-for-papers/ | Research Track. **Cycle 2:** dates in the table above; OpenReview group `KDD.org/2027/Research_Track_Cycle_2`; at most 5 submissions per author per cycle, 1 for authors never published at KDD/WSDM/WWW/ICML/NeurIPS/ICLR or other top-tier conferences; placeholder abstracts desk-rejected; surveys out of scope; complete OpenReview profiles for every author; author list and order frozen at the abstract deadline; double-blind; single PDF, English, double-column ACM template, `\documentclass[sigconf,anonymous,review]{acmart}`; up to 8 content pages, then references and an optional appendix with no page limit; camera-ready 12 pages total with up to 9 content pages and references + appendix within 3; at least three reviews; rebuttal per review, no hyperlinks; anonymized repository optional but "highly recommended"; optional artifact pledge; reviewer nomination; Resubmit rules; withdrawal only until the end of the rebuttal period; submission, reviews and discussion of accepted papers made public; one distinct Full Conference (5-day) in-person standard-rate registration per paper. **Cycle 1 (closed):** cap 7; ACM's subsidized 2027 APC of USD 500 (ACM/SIG member) / USD 750 (non-member), a 29% discount, for "all conferences scheduled for 2027". | 2026-12-27 (direct fetch) |
| 3 | https://kdd2027.kdd.org/applied-data-science-ads-track-call-for-papers/ | ADS Track. **Cycle 2:** same dates; group `KDD.org/2027/Applied_Data_Science_Track_Cycle_2`; **single-blind** (names and affiliations must be listed, or desk rejection); `\documentclass[sigconf,review]{acmart}`; same page budget; mandatory quantification of post-launch performance or desk rejection, with limited exceptions for blocked or impractical deployments; at most 5 submissions per author per cycle; same Resubmit and withdrawal rules as Research. | 2026-12-27 (direct fetch) |
| 4 | https://kdd2027.kdd.org/datasets-and-benchmarks-track-call-for-papers/ | Datasets and Benchmarks Track. **Cycle 2:** same dates; group `KDD.org/2027/Datasets_and_Benchmarks_Track_Cycle_2`; single-blind (`\documentclass[sigconf,review]{acmart}`); same page budget; at most 2 submissions per author per cycle; **code and data must be available for review at submission** and public on acceptance; rebuttal is **one response per paper** addressing all reviewers; papers rejected in this track's last cycle ineligible. The only generative-AI disclosure it states is the reviewers'. | 2026-12-27 (direct fetch) |
| 5 | https://kdd2027.kdd.org/ai4sciences-track-call-for-papers/ | AI for Sciences Track. **Cycle 2:** same dates; group `KDD.org/2027/AI4Sciences_Track_Cycle_2`; single-blind (PDFs without author information desk-rejected); **8-page full papers only** ("Starting in this cycle"); at most 4 submissions per author per cycle; required "Limitations and Ethical Considerations" section inside the content pages; no Resubmit decisions, and a paper rejected from this track in the previous cycle is barred from it for 12 months. Cycle 1 (closed) also took 2-page extended abstracts and required a "Generative AI Usage" section; the Cycle 2 call states neither. | 2026-12-27 (direct fetch) |
| 6 | https://kdd2027.kdd.org/openreview-data-leak/ | Linked from the KDD 2027 homepage as "OpenReview Data Leak"; the target returned **HTTP 404** again on 2026-12-28, so its content is unknown (see 待核实). | 2026-12-28 (404) |
| 7 | https://kdd2027.kdd.org/acm-kdd-2027-organizing-committee/ | KDD 2027 organizing committee: General Chairs Qi He (Microsoft), Yu Liu (Google), George Karypis (University of Minnesota / NTT DATA AIVista); Research Track PCs James Caverlee (Texas A&M), Xiangliang Zhang (Notre Dame), Jingrui He (UIUC), Matteo Riondato (Amherst College); ADS Track PCs Faisal Farooq (Pinterest), Romer Rosales (YouTube), Dawn Woodard (LinkedIn), Jaewon Yang (Pinterest); Datasets and Benchmarks PCs Yan Liu (USC), Evgeniy Gabrilovich (Microsoft), Sayan Ranu (Indian Institute of Technology); AI for Science PCs Carl Yang (Emory), Yuan Fang (Singapore Management University), Leman Akoglu (CMU); **Blue Sky Ideas PCs** Evangelos Papalexakis (UC Riverside) and Nitesh Chawla (Notre Dame), email "to be announced". The Cycle 2 CFPs sign off with partly different per-cycle chairs (Research: Caverlee, He, Riondato; ADS: Woodard, Rosales, Yang; D&B: Ranu, Gabrilovich, K. Selcuk Candan; AI4Sciences: Fang, Jessie Li, Carl Yang), so use the CFP's list and email for a Cycle 2 question. | 2026-12-27 (direct fetch) |
| 7a | https://kdd2027.kdd.org/frequently-asked-questions/ | Resubmission FAQ: only Resubmit papers from Cycle 1 may return in Cycle 2; a Cycle 1 **Reject**, or a withdrawal after reviews were released, faces a **one-year waiting period**; a different track is possible only where the reason was misfit with the original track; Resubmit standing holds only in the same track and the immediately following cycle; the "Summary of Changes" page goes first and changes may not be marked elsewhere in the PDF; the author list of a Resubmit paper may change; reviews from other conferences may not be attached; Cycle 1 acceptance rates (Research 19%, 43% for resubmissions; ADS 20%, 52% for resubmissions); no virtual presentation. The page still calls the cycles "August" and "February" and leaves the Cycle 2 notification date "to be confirmed"; the dated Cycle 2 calls are newer and control. | 2026-12-27 (direct fetch) |
| 7b | https://kdd2027.kdd.org/call-for-artifact-badging/ | "Artifacts Available" badge for accepted papers of all main tracks: submit with the camera-ready version; Cycle 1 accepted papers by January 4, 2027 (AoE), no Cycle 2 day printed; artifact in an archival repository with a DOI; the DOI goes in a "Resource Availability" statement placed after `\maketitle` and before the Introduction. | 2026-12-27 (direct fetch) |
| 7c | https://kdd2027.kdd.org/call-for-workshop-proposals/ and https://kdd2027.kdd.org/call-for-undergraduate-consortium/ | Side calls: workshop proposals due February 1, 2027; workshop papers April 22, 2027; Undergraduate Consortium April 25, 2027. | 2026-12-27 (direct fetch) |
| 7d | https://api2.openreview.net/invitations?id=KDD.org/2027/Research_Track_Cycle_2/-/Submission (and the same address with `Applied_Data_Science_Track_Cycle_2`, `Datasets_and_Benchmarks_Track_Cycle_2`, `AI4Sciences_Track_Cycle_2`; group records under https://api2.openreview.net/groups) | OpenReview's public record of the Cycle 2 abstract-stage forms. **Due times:** Research January 19, 2027 12:00 UTC and D&B January 19, 2027 11:59 UTC, i.e. the end of January 18 AoE; **ADS shows January 19, 2027 19:59 UTC**, eight hours later than its CFP. AI for Sciences: group exists, submission form not posted (404). Research form: checkboxes for the caps, page limits, anonymity, author-list freeze and the "Use of Artificial Intelligence" part of the ACM Policy on Authorship; an artifact-pledge yes/no; a resubmission flag; a corresponding author; a reviewer nomination; related parallel submissions ("Failure to disclose parallel related submissions is sufficient ground for desk rejection"); PDF up to 50 MB. D&B form: certify that all datasets and code are publicly accessible through a link in the manuscript; withdrawn and desk-rejected papers count toward the cap of 2. **No form has a generative-AI usage-description field.** The Research and AI for Sciences groups are titled "33rd SIGKDD Conference". | 2026-12-27 (API) |
| 8 | https://kdd2026.kdd.org/acm-kdd-2026-organizing-committee/ | History: KDD 2026 General Chairs Won Kim (EMRO), Jae-Gil Lee (KAIST), Kyuseok Shim (Seoul National University); Research Track PCs Xiangliang Zhang, Srinivasan Parthasarathy, James Caverlee, David Gleich; ADS Track PCs WeeHyong Tok, Qi He, Faisal Farooq, Romer Rosales. | 2026-11-23 (direct fetch) |
| 9 | https://kdd2026.kdd.org/ | History: KDD 2026 = the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining, August 9-13, 2026, ICC Jeju, Jeju, Korea. | 2026-07-08 |
| 10 | https://kdd2026.kdd.org/research-track-call-for-papers/ | History: KDD 2026 Research Track (two cycles; Cycle 1 abstract July 24 / paper July 31, 2025; Cycle 2 abstract February 1 / paper February 8, 2026; double-blind; same 8 → 9-within-12 page budget; generative-AI disclosure in the submission form). | 2026-07-08 |
| 11 | https://kdd2026.kdd.org/applied-data-science-ads-track-call-for-papers/ | History: KDD 2026 ADS Track post-launch-quantification desk-reject rule. | 2026-07-08 |
| 12 | https://openreview.net/group?id=KDD.org/2026/Research_Track_Cycle_2 and https://openreview.net/group?id=KDD.org/2026/ADS_Track_Cycle_2 | History: KDD 2026 second-cycle OpenReview venue groups (the "2026 Cycle 2" that 2027 Cycle 1 Resubmit papers came from). | 2026-07-08 |
| 13 | https://dl.acm.org/doi/proceedings/10.1145/3770854 | ACM Digital Library proceedings record "Proceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining" — KDD proceedings are published by ACM in the Digital Library. | 2026-07-08 |
| 14 | https://www.acm.org/publications/policies/policy-on-discretionary-open-access-apc-waivers (read as http://web.archive.org/web/20261111061204/https://www.acm.org/publications/policies/policy-on-discretionary-open-access-apc-waivers) | ACM policy on discretionary open-access APC waivers: geographic waivers are automatic; financial-hardship waivers are requested by the corresponding author in the eRights system after acceptance and decided by the sponsoring SIG or conference leadership. | 2026-12-28 (Wayback snapshot of 2026-11-11; the live page returns HTTP 403) |

## Verified KDD 2027 facts used in skills (re-verified 2026-12-27)

- KDD 2027 is held **August 1-5, 2027** at the **San Jose McEnery Convention Center**,
  San Jose, USA (source 1). The conference site does not state the edition number; two of its
  OpenReview groups are titled the **33rd** SIGKDD Conference (source 7d).
- **Cycle 2 (all four tracks):** abstract **January 18, 2027**, full paper **January 25,
  2027**, rebuttal **March 22 - April 4, 2027**, notification **May 3, 2027**, camera-ready
  **May 17, 2027**; end-of-day AoE, strict, no extensions (sources 2-5). The Research and D&B
  OpenReview forms carry the same abstract clock; the ADS form shows a later one (19:59 UTC on
  January 19), which authors should not rely on: the CFP's AoE time governs planning (source 7d).
  Cycle 1 (closed):
  abstract July 19, paper July 26, 2026; rebuttal September 29 - October 13; notification
  November 14, 2026.
- Tracks with a call: Research, Applied Data Science (ADS), Datasets and Benchmarks, AI for
  Sciences. A paper goes to a **single track**, with no transfers between tracks. The Cycle 2
  Research, ADS and AI for Sciences calls also name a **Blue Sky Track** and the committee page lists its chairs, but no Blue
  Sky call, format or date is posted (sources 1-5, 7).
- **Review mode differs by track**: Research is **double-blind**; ADS, Datasets and
  Benchmarks, and AI for Sciences are **single-blind** with author names and affiliations
  in the PDF (sources 2-5).
- **Per-author caps, Cycle 2**: Research **5** (Cycle 1 allowed 7), and only **1** for an
  author who has never published at KDD/WSDM/WWW/ICML/NeurIPS/ICLR or another top-tier
  conference; ADS 5; AI for Sciences 4; Datasets and Benchmarks 2. Papers beyond the cap (by
  submission ID) are desk-rejected (sources 2-5). The never-published limit is stated only in
  the Research call.
- OpenReview manages submission and review; every listed author needs a complete profile
  (affiliations back at least five years, homepage, DBLP if any prior publications, ORCID,
  advisors, recent publications) or the paper can be desk-rejected; profiles created without
  an institutional email can take **up to two weeks** to be moderated, so for the January 18
  abstract deadline that means creating them by January 4, 2027 (our arithmetic). The author
  list, including order, is frozen at the abstract deadline. Placeholder abstracts are
  desk-rejected; large title or abstract changes may be (sources 2-5).
- Research Track format: single PDF, English, double-column ACM template, recommended
  `\documentclass[sigconf,anonymous,review]{acmart}`; **up to 8 content pages** as the main
  paper, then references and an optional appendix with **no page limit** (reviewers need not
  read past page 8); format violations are desk-rejected (source 2). Despite double-blind review, the
  call lets authors "explicitly refer in the paper to organizations that provided datasets, hosted
  experiments, or deployed solutions and tools" (source 2, read 2026-12-28). The single-blind tracks
  use `\documentclass[sigconf,review]{acmart}` (sources 3-5).
- Accepted papers in every track get **12 pages total, of which up to 9 are content pages**,
  with references plus appendix capped at **3 pages** (sources 2-5).
- ADS submissions must **quantify post-launch performance**; without it they are
  desk-rejected, and offline-only tests on real data do not count. Exceptions exist for
  blocked deployments and for cases where live deployment is impractical (source 3).
- AI for Sciences requires a "Limitations and Ethical Considerations" section within the
  main paper and, in Cycle 2, takes 8-page full papers only (source 5).
- **Rebuttal:** Research, ADS and AI for Sciences authors respond to **each review**;
  Datasets and Benchmarks authors give **one response per paper** addressing all reviewers.
  Rebuttals and discussion do not allow hyperlinks, so the code repository must be referenced
  in the submission (sources 2-5).
- Code: for Research an anonymized repository is optional but "highly recommended"; Datasets
  and Benchmarks submissions **must** make code and data available for review and release them
  on acceptance; its form asks authors to certify a public link in the manuscript (source 7d).
  In all four calls an artifact pledge can be made at submission (reneging can retract
  acceptance), and an artifact evaluation committee checks artifacts after acceptance; the
  "Artifacts Available" badge needs an archival DOI (sources 2-5, 7b).
- **Resubmit (Research, ADS):** a paper with a Resubmit decision from 2027 Cycle 1 may return
  to Cycle 2 in the same track, with the prior OpenReview forum id and a one-page summary of
  changes as PDF page 1 (not counted in the 8 pages; running past one page is a violation).
  **A paper rejected in Cycle 1, or withdrawn after its reviews arrived, should not be
  submitted to Cycle 2, not even as a fresh submission**; the FAQ states a one-year wait. Some
  Cycle 2 papers may get Resubmit for 2028 Cycle 1. AI for Sciences has no Resubmit decision;
  Datasets and Benchmarks bars papers rejected in its last cycle (sources 2-5, 7a).
- **Withdrawal** is possible only until the end of the rebuttal period, and a withdrawal after
  reviews are revealed carries a 12-month wait before returning to KDD (sources 2-5).
- Every submission nominates at least one qualified reviewer from its authors (at least three
  papers in KDD or related conferences); authors listed on 3 or more papers (2 or more in
  Datasets and Benchmarks) may be signed up as reviewers automatically; failing the reviewing
  duty is grounds for desk rejection of all that person's submissions (sources 2-5).
- By submitting, authors agree that the original submission, reviews, meta-reviews and
  discussion of **accepted** papers become public in OpenReview (sources 2-5).
- Generative AI: the Cycle 2 calls defer to ACM's authorship policy and generative-AI FAQ and
  state **no separate author-side disclosure step** in any track; reviewers must disclose any
  generative-AI use and may not upload any passage of a paper to a generative-AI tool
  (sources 2-5). The Research form requires acknowledging the "Use of Artificial Intelligence"
  part of the ACM Policy on Authorship; the Research, ADS and D&B forms have no field describing
  AI use (source 7d). Cycle 1 differed: D&B required that any use "be disclosed and elaborated in
  the submission form" and AI for Sciences required a "Generative AI Usage" section. ACM's policy
  still applies, so disclose in the paper where it requires that.
- The Research form asks authors to list related submissions under review elsewhere that share an
  author; not disclosing them is ground for desk rejection (source 7d).
- Preprints on arXiv or SSRN are allowed; the Research call allows anonymized work already
  available as a preprint, without citing it. Work under review at or published in a
  peer-reviewed venue with proceedings may not be submitted (sources 2-5).
- Every accepted paper must be presented in person and covered by its **own** Full Conference
  (5-day) registration at the standard (non-student) in-person rate (sources 2-5, 7a).
- ACM publishes KDD proceedings in the Digital Library. Under ACM Open, about 76% of
  ACM-sponsored conference papers need no APC; other authors pay unless waived. The **2027
  subsidized APC of USD 500 for ACM/SIG members and USD 750 for non-members** (29% off list)
  is printed in the Cycle 1 calls for "all conferences scheduled for 2027"; the Cycle 2 calls
  do not repeat the amounts (sources 2-5, 13).
- **APC waivers (ACM policy, source 14):** geographic waivers are automatic. A financial-hardship
  waiver must show genuine inability to pay; being a student or unaffiliated is not enough. Papers with
  a co-author from a for-profit company are not eligible, and authors at ACM Open Tier 1-5 institutions
  are unlikely to get one.
- **Supplementary upload:** the Cycle 2 abstract-stage forms take one PDF of at most 50 MB and show no
  supplementary-material field (source 7d, read 2026-12-28). Appendices go in that PDF; the full-paper
  stage was not yet shown.
- **Rebuttal length:** the Cycle 2 calls state no character or word limit (read 2026-12-28). The
  OpenReview rebuttal form is not public before March 2027.
- KDD 2027 chairs are listed in source 7. Chairs rotate per edition.

## KDD 2026 (history, verified 2026-07-08)

- KDD 2026 was the 32nd ACM SIGKDD Conference, August 9-13, 2026, ICC Jeju, Korea.
  Cycle 1: abstract July 24, 2025, full paper July 31, 2025; Cycle 2: abstract February
  1, 2026, full paper February 8, 2026. It fielded Research, ADS, Datasets and
  Benchmarks, AI for Sciences, and Blue Sky Ideas tracks; the 2026 Research CFP required
  generative-AI disclosure in the submission form, and ACM announced a temporary 2026 APC
  subsidy of 65%. These are superseded by the 2027 facts above (sources 8-12).

## 待核实 — no official source could be read (2026-12-28)

- **The "OpenReview Data Leak" notice** (source 6): linked from the homepage, but the page returned
  404 on 2026-11-23, 2026-12-27 and 2026-12-28. Do not tell authors what it says.

## Recheck this cycle (official pages read 2026-12-28)

- **Blue Sky track**: named in the Cycle 2 calls and staffed on the committee page; OpenReview now has
  a group `KDD.org/2027/Blue_Sky_Ideas_Track` (https://api2.openreview.net/groups?parent=KDD.org/2027),
  but no call, page limit, deadline or form is posted. Do not reuse KDD 2026's.
- **OpenReview, still open:** the AI for Sciences Cycle 2 submission form was not posted; the
  full-paper stage (January 25) is not yet shown on any form; and why the ADS form closes eight
  hours after AoE is unexplained. Forms can change, so reread yours before submitting.
- **Cycle 1 camera-ready date**: the CFP tab prints none; the badging call gives January 4,
  2027 (AoE) for artifacts, "at the same time as" the camera-ready. Cycle 1 authors must take
  the camera-ready day from their acceptance email.
- **Cycle 2 artifact-badge day**: the badging call prints none beyond "with the camera-ready".
- **Registration fee amounts and deadline**: not posted. The registration menu item has no page and the
  FAQ prints the deadline as "[exact date to be confirmed], 2027" (source 7a).
- The official publication date: the calls say it will be "confirmed at a later stage".
- **Reproducibility checklist**: none is mentioned in the 2027 calls.
- KDD-specific TAPS instructions: e-rights then TAPS source upload is the standard ACM
  proceedings pipeline, but no KDD 2027 camera-ready page was found.

## Still cycle-volatile

- Future cycle counts and deadlines, OpenReview group ids, track lineup (Blue Sky
  named for 2027 but without a call yet), per-track review mode and per-author caps, page
  budgets, rebuttal mechanics and link policy, Resubmit rules, generative-AI policy
  wording, ACM Open APC amounts and subsidy, and presentation obligations.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "KDD 2027 (Research Track, Cycle 2)",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 8, "source": "https://kdd2027.kdd.org/research-track-call-for-papers/", "note": "KDD 2027 Cycle 2 Research Track, up to 8 content pages (a Resubmit paper adds a one-page summary of changes in front, not counted); references and optional appendix follow with no page limit. ADS, Datasets and Benchmarks and AI for Sciences full papers also use 8 content pages; camera-ready is up to 9 content within 12 total"},
    "page_limit_includes_references": {"value": false, "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "review_mode": {"value": "double-blind", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/", "note": "Research Track only; the KDD 2027 ADS, Datasets and Benchmarks and AI for Sciences tracks are single-blind"},
    "required_statements": {"value": [], "source": "https://kdd2027.kdd.org/research-track-call-for-papers/", "note": "Research Track requires no manuscript statement at submission; an ethical-use-of-data / informed-consent section is encouraged when appropriate. AI for Sciences requires a Limitations and Ethical Considerations section"},
    "template": {"value": "ACM acmart double-column, \\documentclass[sigconf,anonymous,review]{acmart} (Word Interim Template accepted)", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "file_format": {"value": "single PDF", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "language": {"value": "English", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "portal": {"value": "OpenReview (KDD.org/2027/Research_Track_Cycle_2); abstract January 18, 2027, paper January 25, 2027, end-of-day AoE; at most 5 submissions per author, 1 for authors never published at a top-tier conference", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "supplement_policy": {"value": "Optional appendix after the references in the same PDF, no page limit, same format as the body; reviewers need not read beyond page 8; nothing may be shared with reviewers after the deadline", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "data_code_policy": {"value": "Anonymized code repository optional but highly recommended at submission; public release strongly encouraged on acceptance; ACM Artifacts Available badge needs a DOI archive; optional artifact pledge", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "preprint_policy": {"value": "Anonymized preprints (e.g., arXiv, SSRN) allowed without citing them", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "llm_policy": {"value": "ACM authorship and generative-AI policy applies; the KDD 2027 Cycle 2 CFP states no separate author disclosure step (the OpenReview form requires acknowledging the ACM policy); reviewers must disclose generative-AI use and may not upload paper text to such tools", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/"},
    "apc": {"value": "None for ACM Open institutions; otherwise 2027 subsidized APC USD 500 ACM/SIG member / 750 non-member unless waived", "source": "https://kdd2027.kdd.org/research-track-call-for-papers/", "note": "amounts printed in the Cycle 1 call for all conferences scheduled for 2027; the Cycle 2 call does not repeat them"},
    "submission_fee": {"value": null, "note": "no submission fee stated on the KDD 2027 CFPs as of 2026-12-27"},
    "abstract_words_max": {"value": null, "note": "no word limit stated as of 2026-12-27; the OpenReview abstract field takes up to 5,000 characters"},
    "keywords_required": {"value": null, "note": "the OpenReview form asks for keywords; whether the manuscript must print them at submission is not stated as of 2026-12-27"}
  }
}
```
