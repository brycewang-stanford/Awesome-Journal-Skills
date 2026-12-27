# Official Source Map - STOC

Access date: 2026-07-08. STOC 2027 call, conference page, policy rationale, video
instructions, AI-feedback page and HotCRP portal, the STOC 2026 call, and the SIGACT
prize pages **re-verified 2026-12-27** by direct fetch (`curl`, HTTP 200). The 2027 call and policy
rationale, the STOC 2022-2026 calls and the 2026 accepted list were **re-verified 2026-12-28**.

**Edition status, checked 2026-12-27.** STOC 2027 (59th) is the **latest published call**.
Its paper deadline (November 2, 2026) and video deadline have passed and decisions are due
by February 1, 2027. https://acm-stoc.org/ lists STOC 2027 as the upcoming conference and
links no STOC 2028 page; https://acm-stoc.org/stoc2028/ returns HTTP 404. The rules below
and in the machine-readable block are the STOC 2027 rules. The 2027 CFP calls several of
them "policy experiments", so do not project them, or the November deadline, onto STOC 2028.

This map records the official sources behind every STOC-specific fact in this pack.
STOC policy is re-issued each cycle by that year's SIGACT-appointed program
committee; reopen the live `acm-stoc.org` pages before giving deadline-sensitive
advice.

## Access-method note

**2026-12-27:** sources 1a-4, 5, 7-10 and 12 were read by direct fetch. `dl.acm.org`
(source 6) and `www.acm.org/publications/openaccess` returned HTTP 403, so the proceedings
record keeps its 2026-07-08 date and ACM's open-access charges are stated only as the STOC
CFPs state them, plus the ACM-wide rates in sources 13 and 14. The dblp stream answered HTTP 202 and was not re-read.

**2026-07-08 (original method):** direct fetches of `acm-stoc.org`, `sigact.org` and
`dblp.org` were blocked at the verification environment's gateway, so facts were read
through search-engine renderings of the exact official URLs. That method missed several
facts the pages state (see "Corrected" below).

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1a | https://acm-stoc.org/stoc2027/stoc2027-cfp.html | **STOC 2027 CFP.** Dates: papers November 2, 2026, 11:59 p.m. AoE; author video two weeks later (header says November 17, dates list says November 16, both AoE); notification on or before February 1, 2027; camera-ready April 1, 2027; conference June 6-10, 2027, Atlanta, part of FCRC 2027, AI day June 11. Format: title page with title, **names and affiliations of all authors**, abstract of a few paragraphs; no page limit, full version encouraged; abstract, table of contents and first twelve pages read, rest at the committee's discretion; 11-point or larger, single-column, single-spaced, 1-inch margins, letter paper; PDF without copying/printing restrictions; references preferably alphanumeric (`alpha`/`alphaurl`), avoid "et al.". Policies: **no anonymous submissions**; at most **five** submissions per author; organizers post all submissions publicly with author consent; required 20-30 minute author video; AI methodology statement at the end of the paper for substantive generative-AI use; reviewers may use LLMs and must disclose it; COI categories; SIGACT prior/simultaneous-publication policy (nothing published or scheduled before July 2027, no simultaneous conference or journal submission, Science/Nature exception). Accepted papers: 12-page proceedings version in `acmart` (v2.16 or newer) sigconf; ORCID iDs; one author expected to register and present; open access, an APC may apply unless covered by ACM Open or waived; up to three Best Papers; Lewin award $500, box ticked on the form. PC chair Shachar Lovett. | 2026-12-27 (direct fetch) |
| 1b | https://acm-stoc.org/stoc2027/ | STOC 2027 conference page: 59th edition, dates, organizers (local: Dana Randall; TheoryFest: Elena Grigorescu), workshop proposals due April 1, 2027; gives the video deadline as November 17, 2026. | 2026-12-27 (direct fetch) |
| 1c | https://acm-stoc.org/stoc2027/stoc2027-video-instructions.pdf | Video rules: deadline November 16, 2026 AoE; about 20-30 minutes, longer allowed; presented by a listed author who is visible, not AI generated; no new claims, corrections or missing proofs; reviewers need not watch it but may reject on a poor talk alone; no video by the deadline means the paper is considered withdrawn; never made public. | 2026-12-27 (direct fetch) |
| 1d | https://acm-stoc.org/stoc2027/stoc2027-policy-explanations.pdf | Rationale for the 2027 policy experiments: submission cap, named authors, public submissions, video, LLM use; 99-member PC; STOC 2025 and 2026 had about 800 submissions each. Suggests an "AI methodology" paragraph in every paper, even if no AI was used. | 2026-12-27 (direct fetch) |
| 1e | https://acm-stoc.org/stoc2027/stoc2027-LLM_feedback.html | Optional private pre-submission feedback through Google DeepReview for papers registered on the STOC 2027 HotCRP; one review per submission; independent of the PC. | 2026-12-27 (direct fetch) |
| 1f | https://stoc27.hotcrp.com/ | STOC 2027 submission portal; its deadlines page shows November 3, 2026, 6:59 AM EST (= November 2 AoE) as past. | 2026-12-27 (direct fetch) |
| 1 | https://acm-stoc.org/stoc2026/ | STOC 2026 identity: 58th ACM Symposium on Theory of Computing, Salt Lake City, Utah, USA, June 22-26, 2026, with Saturday June 27 extending a five/six-day TheoryFest program including a "Can AI do Theory?" workshop. | 2026-07-08; re-read 2026-12-27 |
| 2 | https://acm-stoc.org/stoc2026/stoc2026-cfp.html | Submission deadline Tuesday November 4, 2025, 4:59pm EST (no separate abstract deadline); notification on or before February 1, 2026; camera-ready March 31, 2026 (AoE); no length bound but only abstract + table of contents + first twelve pages guaranteed to be read; 11-point-or-larger single-column format, 1-inch margins, letter paper; double-blind reviewing; SIGACT prior/simultaneous-publication policy (no work published or scheduled before July 2026 elsewhere; Science/Nature exception); expectation that accepted authors post full papers with proofs to arXiv/ECCC or similar by camera-ready. Re-read 2026-12-27, which additionally pinned: 12-page `acmart` sigconf camera-ready; one author expected to register and present; up to three Best Papers; preprints and talks allowed under double-blind; ACM Policy on Authorship for generative AI; ACM open-access APC for papers outside ACM Open (the page shows no amount; a $250/$350 subsidy paragraph sits in its HTML source but is commented out). | 2026-07-08; re-read 2026-12-27 |
| 3 | https://stoc26.hotcrp.com/ | HotCRP as the STOC 2026 submission system. | 2026-07-08; answers 2026-12-27 |
| 4 | https://acm-stoc.org/stoc2026/stoc2026-LLM_feedback.html | STOC 2026 experimental program: opt-in automated pre-submission feedback from a Gemini-based tool tuned for mathematical rigor; full paper due November 1, 2025, 5pm EST; output visible to authors and organizers only, not passed to the PC. | 2026-07-08 |
| 5 | https://acm-stoc.org/ | STOC series entry point; SIGACT sponsorship of the annual symposium; upcoming edition STOC 2027. | 2026-07-08; re-read 2026-12-27 |
| 6 | https://dl.acm.org/doi/proceedings/10.1145/3798129 | Proceedings of the 58th Annual ACM Symposium on Theory of Computing in the ACM Digital Library (STOC 2026 proceedings record). | 2026-07-08 |
| 7 | https://sigact.org/prizes/best_paper.html | STOC Best Paper Award: the PC may designate up to four accepted papers; this standing rules page still says four, while the STOC 2026 and 2027 CFPs (sources 1a, 2) say up to three, which controls for those editions. | 2026-07-08; re-read 2026-12-27 |
| 8 | https://sigact.org/prizes/student.html | Danny Lewin Best Student Paper Award: $500, eligible when all authors are full-time students at submission time. | 2026-07-08; re-read 2026-12-27 |
| 9 | https://sigact.org/prizes/knuth/citation2025.html | 2025 Knuth Prize to Micha Sharir (Tel Aviv University); the Knuth Prize is awarded jointly by ACM SIGACT and IEEE TCMF. | 2026-07-08; re-read 2026-12-27 |
| 10 | https://sigact.org/prizes/g%C3%B6del/citation2026.html | 2026 Gödel Prize to Diakonikolas, Kamath, Kane, Li, Moitra, and Stewart for polynomial-time robust learning of high-dimensional distributions under adversarial corruption. | 2026-07-08; re-read 2026-12-27 |
| 11 | https://focs.computer.org/2026/ and https://focs26.hotcrp.com/ | FOCS 2026 (67th IEEE Symposium on Foundations of Computer Science): New York, November 8-11, 2026; submission deadline April 1, 2026, 21:00 UTC — the other beat of the STOC/FOCS year. | 2026-07-08 |
| 12 | https://thmatters.wordpress.com/2025/10/24/stoc-2026-experimental-program-announcement/ | Community announcement (Theory Matters, the SIGACT blog) of the STOC 2026 experimental LLM-feedback program, corroborating source 4; names the organizing PC members. | 2026-07-08 |
| 13 | https://iui.acm.org/2027/camera-ready-instructions/ | Another ACM conference (IUI 2027), used only for the ACM-wide charge: USD 500 for ACM/SIG members and USD 750 for non-members, "temporarily subsidized rates (29% below ACM's list price) that apply to all ACM conferences in 2027". | 2026-12-27 (direct fetch) |
| 14 | https://www.acm.org/special-interest-groups/volunteer-resources/conference-planning/proceedings | ACM's own proceedings page, same 2027 subsidized rates ($500 / $750); ACM's transition page gives $250 / $350 for 2026. | 2026-12-27 (search rendering; direct fetch returned HTTP 403) |
| 15 | https://acm-stoc.org/stoc2022/cfp.html, https://acm-stoc.org/stoc2023/cfp.html and https://acm-stoc.org/stoc2024/stoc2024-cfp.html | Anonymity history. STOC 2022: no anonymity rule. STOC 2023: PDFs without author names, although PC members could look the names up. STOC 2024: the first of these calls to say "double-blind". | 2026-12-28 (direct fetch) |
| 16 | https://acm-stoc.org/stoc2026/accepted-papers.html | STOC 2026 accepted list: 212 papers. | 2026-12-28 (direct fetch) |
| 17 | https://www.cs.columbia.edu/2026/the-theory-group-wins-big-at-stoc-2026/ | Two STOC 2026 Best Papers, per Columbia's computer science department: "Boolean function monotonicity testing requires (almost) n^1/2 queries" (Mark Chen, Xi Chen, Hao Cui, William Pires, Jonah Stockwell) and "Separating QMA from QCMA with a classical oracle" (Bostanci, Haferkamp, Nirkhe, Zhandry). | 2026-12-28 |
| 18 | https://www.cwi.nl/en/news/best-student-paper-award-for-breakthrough-in-quantum-complexity/ and https://barc.ku.dk/news/barc-phd-receives-best-student-paper-at-stoc26 | STOC 2026 Best Student Paper awards, per the winners' institutions: Junqiao (Randy) Lin (CWI) and Jack Stade (BARC), "NP-Membership for the Boundary-Boundary Art-Gallery Problem". | 2026-12-28 |

## Verified 2027-cycle facts used in the skills

- STOC 2027 is the 59th edition: Atlanta, June 6-10, 2027, part of FCRC, AI day June 11;
  PC chair Shachar Lovett, UC San Diego (sources 1a, 1b).
- Papers were due November 2, 2026, 11:59 p.m. AoE on HotCRP; decisions by February 1,
  2027; camera-ready April 1, 2027 (source 1a).
- **Conflict between official pages:** the author-video deadline is November 17, 2026 in the
  CFP header and on https://acm-stoc.org/stoc2027/, but November 16 in the CFP's dates list
  and in the video instructions. Two weeks after November 2 is November 16.
- Submissions are not anonymous, are posted publicly by the organizers, are capped at five
  per author, and need a 20-30 minute author video (sources 1a, 1c).
- Reading rule unchanged from 2026: no length bound; abstract, table of contents and first
  twelve pages (source 1a).
- Substantive generative-AI use goes in an AI methodology statement at the end of the
  paper; minor copy-editing is exempt (source 1a).
- Repository posting (arXiv, ECCC, ePrint) is recommended, not required; the 2026 sentence
  expecting full papers online by camera-ready is not in the 2027 CFP (sources 1a, 2).
- No author-response or rebuttal round is announced (source 1a).

## Verified 2026-cycle facts used in the skills

- STOC 2026 was the 58th ACM Symposium on Theory of Computing, held June 22-26,
  2026 in Salt Lake City, Utah, inside an expanded TheoryFest week (sources 1, 6).
- Submissions were due November 4, 2025, 4:59pm EST on HotCRP, with decisions by
  February 1, 2026 and camera-ready March 31, 2026 AoE (sources 2, 3).
- The reading rule: no length bound; the abstract, table of contents, and first
  twelve pages are read, the remainder at the committee's discretion (source 2).
- Submission format: 11-point or larger, single-column, single-spaced with ample
  spacing, 1-inch margins, letter-size paper (source 2).
- STOC 2026 used double-blind reviewing (source 2).
- SIGACT prior/simultaneous-publication policy applied, with the Science/Nature
  exception; arXiv/ECCC posting does not count as prior publication (source 2).
- Accepted authors were expected to post full versions with proofs on arXiv,
  ECCC, or similar by the camera-ready deadline (source 2).
- The PC chair was Artur Czumaj, University of Warwick (source 2).
- The opt-in LLM pre-submission feedback experiment ran with a November 1, 2025,
  5pm EST upload cutoff and authors-only visibility (sources 4, 12).
- Prize structure: up to three STOC Best Papers under the 2026 and 2027 CFPs (four on
  SIGACT's standing page); Danny Lewin Best Student Paper
  for all-student papers; Knuth and Gödel Prizes administered through SIGACT
  (sources 7-10).

## Organizers and fee model

STOC has no standing editor-in-chief; the rotating analogue is the per-edition
program-committee chair and local organizers appointed by ACM SIGACT (2026: Artur Czumaj;
2027: Shachar Lovett — one-cycle facts). There is no submission fee in the CFP. **ACM
proceedings are open access and an article processing charge may apply**: papers covered by
an ACM Open institution pay nothing; others may owe an APC unless ACM grants a waiver or
discount (source 1a). The STOC 2027 CFP gives no amount. ACM's general rates for 2027
conferences are reported as USD 500 for ACM/SIG members and USD 750 for non-members, after a
temporary subsidy (sources 13, 14); the 2026 rates were $250 and $350 (source 14). None of these
is STOC-specific, so confirm with ACM at acceptance. Other direct costs are registration and
travel. The public full version on arXiv/ECCC costs nothing.

## Corrected on 2026-12-27

- Review model: "double-blind" -> STOC 2027 is not anonymous (source 1a).
- "There is no article-processing charge" -> an ACM APC may apply (sources 1a, 2).
- "Up to four Best Papers" -> up to three in the 2026 and 2027 CFPs (sources 1a, 2).
- STOC 2027 "no official CFP locatable" -> CFP published; anchors moved to 2027.
- Settled: camera-ready format (12 pages, `acmart` sigconf) and the expectation that one
  author registers and presents, both already stated in the 2026 CFP (source 2).

## Not published or not stated (state confirmed 2026-12-28; recheck each cycle)

- **STOC 2028**: no page, call or deadline; https://acm-stoc.org/stoc2028/ returns HTTP 404.
- The APC amount as a STOC page would state it: the STOC 2027 CFP gives none. The ACM-wide 2027
  rates ($500 / $750) come from sources 13 and 14.
- Talk length and the camera-ready production route for STOC 2027: the CFP states neither.
- Camera-ready date: the CFP says April 1, 2027 (source 1a), but the conference page still says "Final
  STOC Papers Version Due: TBA" (source 1b, read 2026-12-28). Follow the CFP and recheck.
- An official full list of STOC 2026 awards: the SIGACT prize pages still stop at 2025.

## Settled on 2026-12-28

- **Double-blind history:** STOC 2024 is the first call to say "double-blind"; STOC 2023 already asked
  for PDFs without author names; STOC 2022 had no anonymity rule (source 15). A SoCG task-force report
  of May 7, 2021 lists STOC as single-blind
  (https://www.computational-geometry.org/documents/Double_blind_proposal.pdf, read 2026-12-28).
  STOC 2027 dropped anonymity.
- **STOC 2026 awards**, from the winners' institutions (sources 17, 18). These cover only their own
  winners, so the list may be incomplete.
- **STOC 2026 acceptance:** 212 papers accepted (source 16) from "about 800 submissions" (source 1d),
  roughly a quarter. STOC publishes no exact rate.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "STOC 2027",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": null, "note": "STOC 2027 rules (latest published call; no STOC 2028 call as of 2026-12-27): no page limit, full version encouraged; only the abstract, table of contents and first twelve pages after the title page are sure to be read. The 12-page cap applies to the camera-ready version, not the submission"},
    "abstract_words_max": {"value": null, "note": "no word limit stated in the STOC 2027 CFP; it asks for an abstract of a few paragraphs on the title page"},
    "review_mode": {"value": "single-blind", "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html", "note": "the CFP's words are 'will not use anonymous submissions': names and affiliations of all authors must appear, submissions are posted publicly, reviews stay confidential. STOC 2026 was double-blind"},
    "template": {"value": "submission: no class file; 11-point or larger, single-column, single-spaced, 1-inch margins, letter paper. Camera-ready: acmart sigconf", "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html"},
    "file_format": {"value": "PDF without security restrictions on copying or printing", "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html"},
    "portal": {"value": "HotCRP (stoc27.hotcrp.com for STOC 2027, closed November 2, 2026 AoE)", "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html"},
    "supplement_policy": {"value": "required 20-30 minute author video, uploaded to HotCRP two weeks after the paper deadline; no video means the paper is considered withdrawn; it may not add claims or missing proofs", "source": "https://acm-stoc.org/stoc2027/stoc2027-video-instructions.pdf"},
    "separate_upload_statements": {"value": ["conflict_of_interest"], "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html", "note": "declared against PC members in the submission process, using only the CFP's listed categories"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html", "note": "STOC 2027: an 'AI methodology' statement at the end of the paper if generative AI generated or materially affected substantive content; minor copy-editing exempt"},
    "llm_policy": {"value": "humans only as authors; disclose substantive generative-AI use in an end-of-paper AI methodology statement; authors responsible for errors and fabricated references; authors must consent to reviewers using LLMs", "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html"},
    "preprint_policy": {"value": "organizers post every submission publicly (consent required); also posting to arXiv, ECCC or ePrint is recommended, not required; SIGACT prior/simultaneous-submission policy", "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html"},
    "reference_style": {"value": "preferably alphanumeric (BibTeX alpha/alphaurl); avoid 'et al.' in favour of all surnames; references at the very end", "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html", "note": "recommended best practice, not a rejection criterion"},
    "apc": {"value": "ACM open-access APC may apply to accepted papers not covered by ACM Open, subject to waivers; no amount in the STOC 2027 CFP (ACM-wide 2027 rates are reported as USD 500 ACM/SIG member, USD 750 non-member)", "source": "https://acm-stoc.org/stoc2027/stoc2027-cfp.html"}
  }
}
```
