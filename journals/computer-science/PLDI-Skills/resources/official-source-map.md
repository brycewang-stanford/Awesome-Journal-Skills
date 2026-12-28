# Official Source Map - PLDI

Access date: 2026-07-08. The PLDI 2027 pages (home, papers call and FAQ, artifact track,
organizing committee, HotCRP) and the PLDI 2025/2026 papers tracks were **re-verified
2026-12-27** by direct `curl` fetch of the live official pages; the papers call, dates,
registration and artifact pages were **re-verified 2026-12-28**.

**Edition status, checked 2026-12-27.** The latest published call is **PLDI 2027** (48th
edition, June 5-11, 2027, Hyatt Regency Atlanta, part of FCRC). Its submission deadline,
November 12, 2026 AoE, **has passed** and HotCRP is closed; the author response is
February 16-18, 2027. No PLDI 2028 site exists (https://conf.researchr.org/home/pldi-2028
returned HTTP 404 on 2026-12-27). The rules below are PLDI 2027's; do not project its dates
onto PLDI 2028.

This map records the official sources behind every PLDI-specific fact in this pack.
PLDI mechanics are reset each edition by that year's General Chair and Associate Editor
("Program Chair"); reopen the current Call for Papers, the research-papers and
research-artifacts track pages, and the SIGPLAN policy pages before giving any
submission-ready advice.

## Access-method note

On 2026-12-27 `pldi27.sigplan.org`, `pldi26.sigplan.org`, `pldi25.sigplan.org`, `sigplan.org`
and `pldi2027.hotcrp.com` answered direct fetches, so sources 13-18 and the re-read rows
below are first-hand. `dl.acm.org`, `pacmpl.acm.org` and `www.acm.org` returned HTTP 403, so
the ACM policy pages were **not** read directly; ACM's open-access and AI wording is taken from
the text the PLDI 2027 call itself reproduces. The original 2026-07-08 pass read everything
through search-engine renderings because the SIGPLAN sites then returned 403; rows that still
carry only that date have not been re-read since. On **2026-12-28** ACM's Policy on Authorship was read in an
Internet Archive copy of 2026-11-11 (row 21); `www.acm.org` itself was not pressed.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://www.sigplan.org/announce/2025-09-24-pldi-2026/ | PLDI 2026 Call for Papers (47th ACM SIGPLAN Conference on Programming Language Design and Implementation): submission format of no more than 20 pages of text excluding bibliography, single-column ACM (acmsmall) layout with 10 pt font and 12 pt line spacing, text block 5.478 in x 7.884 in, `sample-acmsmall-conf.tex` from the acmart package, and summary rejection for format deviations chosen for PACMPL compatibility. | 2026-07-08 |
| 2 | https://pldi26.sigplan.org/track/pldi-2026-papers | PLDI 2026 research-papers track: scope (all aspects of PL research — design, implementation, theory, applications, performance), double-blind reviewing in use for several years, HotCRP submission at https://pldi2026.hotcrp.com/, author response Feb 17-22 2026 (this map said 17-21 before the re-read), notification Mar 5 2026, camera-ready Apr 16 2026; two-round reviewing with conditional acceptance; appendices only as supplementary material; 2026 conference APC $250 ACM/SIG members / $350 others; accepted-papers list with 106 entries, 10 marked Distinguished Paper. | 2026-07-08; re-read 2026-12-27 (direct fetch) |
| 3 | https://pldi26.sigplan.org/dates | PLDI 2026 timetable: paper deadline Thu Nov 13, 2025; author response opening Feb 17, 2026 (the 2026 papers page, reread 2026-12-27, gives Feb 17-22); notification Thu Mar 5, 2026; registration opens Mon Mar 16, 2026. | 2026-07-08 |
| 4 | https://pldi26.sigplan.org/ | PLDI 2026 venue and dates: Limelight Boulder, Boulder, Colorado, USA; workshops/tutorials Mon-Tue Jun 15-16, main conference Wed-Fri Jun 17-19, 2026. | 2026-07-08 |
| 5 | https://pldi26.sigplan.org/committee/pldi-2026-organizing-committee | PLDI 2026 rotating leadership: General Chair Bor-Yuh Evan Chang (University of Colorado & Amazon); Program Chair Manu Sridharan (UC Riverside); Artifact Evaluation Co-Chairs Raphaël Monat (Inria & University of Lille) and Qirun Zhang (Georgia Tech). | 2026-07-08 |
| 6 | https://pldi26.sigplan.org/track/pldi-2026-pldi-research-artifacts | PLDI 2026 artifact evaluation: artifacts submitted only after paper acceptance to keep paper and artifact review separate; badges Functional, Reusable (only for artifacts judged Functional and judged well packaged/documented for reuse), and Available (earned by archiving a snapshot on Zenodo with a DOI); no artifact camera-ready deadline because Zenodo accepts new versions at any time. | 2026-07-08 |
| 7 | https://blog.sigplan.org/2022/08/08/pldi-will-join-pacmpl/ | The structural pivot: PLDI publishes its proceedings as an issue of PACMPL starting with PLDI 2023, following a community survey; POPL, OOPSLA, and ICFP already published in PACMPL. | 2026-07-08 |
| 8 | https://dl.acm.org/journal/pacmpl | PACMPL (Proceedings of the ACM on Programming Languages) as a Gold Open Access journal publishing papers selected by the major SIGPLAN conferences; author-side APC of 400 USD (discounted through SIGPLAN support), with SIGPLAN covering the fee for authors who cannot pay, and ACM Open institutional coverage; ACM became a fully open-access publisher on Jan 1, 2026. The 400 USD figure is superseded: see the PLDI 2027 rates in row 13. HTTP 403 on 2026-12-27, so not re-read. | 2026-07-08 |
| 9 | https://dl.acm.org/toc/pacmpl/2025/9/PLDI | PACMPL Volume 9, Issue PLDI (June 2025) as the published form of PLDI 2025 — the PACMPL volume/issue anchor used for exemplar verification (Vol 7 = 2023, Vol 8 = 2024, Vol 9 = 2025). | 2026-07-08 |
| 10 | https://pldi25.sigplan.org/ and https://pldi25.sigplan.org/track/pldi-2025-papers | PLDI 2025 anchor edition: Westin Josun Seoul, South Korea, Jun 16-20 2025 (main conference Jun 18-20); PACMPL Issue PLDI authors invited — but not required — to present at the June conference; 89 accepted papers with 6 designated Distinguished Papers under the up-to-10% rule. | 2026-07-08; accepted-papers count re-read 2026-12-27 |
| 11 | https://www.sigplan.org/Resources/EmpiricalEvaluation/ | SIGPLAN Empirical Evaluation Guidelines (Blackburn, Hauswirth, Berger, Hicks, Krishnamurthi, 2018) and their one-page checklist: clearly stated claims, suitable comparison, principled benchmark choice, and adequate data analysis — the methodological yardstick PLDI reviewers and artifact evaluators are pointed to. The checklist has seven categories, which the PLDI 2027 call asks empirical papers to consider. | 2026-07-08; re-read 2026-12-27 |
| 12 | https://conf.researchr.org/series/pldi and https://conf.researchr.org/home/pldi-2027 | The PLDI series index and the PLDI 2027 site, a placeholder on 2026-07-08; superseded by the live PLDI 2027 pages in rows 13-16. | 2026-07-08; superseded 2026-12-27 |
| 13 | https://pldi27.sigplan.org/track/pldi-2027-papers | **PLDI 2027 Call for Papers and double-blind FAQ** (the current rules): 20 pages of text including any AI Use section, excluding the Data-Availability Statement, references and supplementary material; acmsmall single column; author-year or numeric citations; PDF; double-blind until after the second reviewing round; two-round reviewing with conditional acceptance; Reserve Reviewer policy; Data-Availability Statement; mechanized-proof and AI Use rules; open-access rates; no remote presentations; up to 10% Distinguished Papers; important dates. | 2026-12-27 (direct fetch) |
| 14 | https://pldi27.sigplan.org/ | PLDI 2027 identity: 48th edition, June 5-11, 2027, Hyatt Regency Atlanta, Atlanta, Georgia, USA, part of the Federated Computing Research Conference (FCRC). | 2026-12-27 (direct fetch) |
| 15 | https://pldi27.sigplan.org/committee/pldi-2027-organizing-committee | General Chair Satish Chandra (Meta); Program Committee Chair Zhendong Su (ETH Zurich); Artifact Evaluation Co-Chairs Raphaël Monat (Inria and University of Lille) and Chengyu Zhang (Loughborough University). | 2026-12-27 (direct fetch) |
| 16 | https://pldi27.sigplan.org/track/pldi-2027-pldi-research-artifacts | PLDI 2027 artifact evaluation: voluntary, after acceptance, single-anonymous, judged against the **submitted** version; badges Functional, Reusable, Available (Zenodo snapshot, or upload to the ACM through Conference Publishing); reviewer phase deadlines March 31 and April 23, 2027. The author-side Call for Artifacts was still "We will update this page in the coming weeks". | 2026-12-27 (direct fetch) |
| 17 | https://pldi2027.hotcrp.com/ | PLDI 2027 submission site; "Submissions are currently closed" on 2026-12-27. | 2026-12-27 (direct fetch) |
| 18 | https://www.sigplan.org/Resources/Policies/Republication/ | SIGPLAN Republication Policy: no substantially identical simultaneous submissions; a paper holding a major/minor revision decision still counts as under submission; closely related prior publications must be cited and disclosed to the chair. | 2026-12-27 (direct fetch) |
| 19 | https://blog.sigplan.org/2026/07/20/sigplan-budget/ | SIGPLAN Treasurer's post of July 20, 2026: SIGPLAN agreed "to help pay the Article Processing Charge (APC) for anyone who needs financial help and is not covered by ACM Open". Fee goal for POPL, PLDI, ICFP and SPLASH: about US$300 a day for ACM members at the early rate, before tax, with 20% off for students. | 2026-12-28 (direct fetch) |
| 20 | https://sigplan.org/PACMPL/pacmpl_procedures.pdf | The Procedures of PACMPL, version 2.1 (2023-08-23): SIGPLAN covers the charge when authors are unable to pay. Its 400 USD rate is superseded by row 13. | 2026-12-28 (direct fetch) |
| 21 | https://www.acm.org/publications/policies/new-acm-policy-on-authorship | ACM Policy on Authorship, updated May 14, 2026: AI used to conduct research must be described in the methods section; AI help with writing needs no disclosure; ORCID required before eRights. | 2026-12-28 (Internet Archive copy of 2026-11-11) |

## Verified facts used in the skills

### PLDI 2027 (current call; sources 13-17, read 2026-12-27)

- 48th ACM SIGPLAN Conference on Programming Language Design and Implementation, June 5-11,
  2027, Hyatt Regency Atlanta, as part of FCRC.
- Timetable (AoE): submission Thursday November 12, 2026, with **no abstract deadline**;
  author response February 16-18, 2027; author notification March 4; **revision deadline
  March 23**; final acceptance notification April 1; camera-ready April 15, 2027.
- Submission runs on HotCRP (`pldi2027.hotcrp.com`); only the last upload before the deadline
  is reviewed, and author-list changes after it need the Associate Editor's approval. Potential
  conflicts of interest are declared on the submission site, not in the paper; listing spurious ones
  can be grounds for rejection.
- Format: at most **20 pages of text, including the AI Use section** if there is one, but
  excluding the Data-Availability Statement, references and supplementary material (such as
  appendices); single-column `acmsmall`, 10 pt font, 12 pt line spacing, 5.478 in x 7.884 in
  text block; recommended class line
  `\documentclass[acmsmall,screen,review,anonymous,nonacm]{acmart}`; PDF printable on US
  Letter and A4; author-year or numeric citations. A different format is grounds for summary
  rejection, and over-length, off-format or late papers "will be rejected".
- **Data-Availability Statement (new in 2027):** a section right before the references in the
  *initial submission*, at most a few paragraphs, saying whether an artifact exists, its nature
  and limitations, and whether it will go to artifact evaluation; ideally with links to
  anonymized preliminary artifacts. Papers with no artifact are asked to explain why.
- **AI Use (new in 2027):** if AI tools were used to create code, proofs, data, tests or other
  research artifacts, the main text needs a clearly identifiable "AI Use" section or paragraph
  naming the tools and how they were used. The call reproduces ACM's revised policy: AI
  assistance with *writing* no longer has to be disclosed, all authors stay accountable, and
  citations to non-existent work are grounds for desk rejection.
- **Mechanized proofs (new in 2027):** if they are a main contribution, supply the scripts as
  anonymized supplementary material at submission. Proofs missing at submission cannot be
  presented at author response.
- **Reserve Reviewer policy (new in 2027):** unless exempt, at least one senior author per
  paper (PhD five or more years ago, or a faculty-equivalent position) must be named as a
  reserve reviewer on the form and register on TPMS; failure may mean desk rejection.
- Double-blind: authors omitted, third-person self-citation, all supplementary material
  anonymized. If a system's name essentially reveals the authors, the FAQ says to anonymize it
  and state that you did; a public repository is cited with its URL removed. Posting on a home
  page or arXiv is allowed, broad advertising is not.
- Supplementary material goes up at the same time as the paper; reviewers are not required to
  read it.
- Two reviewing rounds: round one ends in conditional acceptance or rejection; conditionally
  accepted papers are revised and re-assessed by the same reviewers, and inadequate revisions
  are rejected. Stated criteria: accuracy, significance, originality, clarity.
- Presentation is invited, not required; remote presentations will not be possible.
- Open access: no APC for authors at ACM Open institutions (the PLDI 2026 call specified the *corresponding* author); otherwise the
  subsidized rate for conferences scheduled in 2027 is **$500 for ACM/SIG members and $750 for
  non-members**. ACM grants financial or discretionary waivers, described as rare. SIGPLAN has
  agreed to help pay for authors who need it and are outside ACM Open (rows 19, 20); the PLDI
  2027 call does not mention this, so ask the chairs. ORCIDs are required for every co-author.
- Up to 10% of accepted papers may be Distinguished Papers.
- Leadership (one-cycle fact): General Chair Satish Chandra; Associate Editor ("Program
  Chair") Zhendong Su.

### Earlier editions and series facts

- PLDI 2026 (47th) took place at Limelight Boulder, Boulder, Colorado, June 15-19, 2026:
  deadline November 13, 2025; author response February 17-22, 2026; notification March 5;
  camera-ready April 16. Its papers track lists 106 accepted papers, 10 of them Distinguished.
  It published in PACMPL Volume 10, Issue PLDI (Crossref record for DOI 10.1145/3808278, read
  2026-12-27).
- Reviewing is double-blind and has been for several PLDI cycles.
- Since PLDI 2023, accepted papers are published as **PACMPL, Issue PLDI**, a
  journal-formatted proceedings; PLDI thereby joined POPL, OOPSLA, and ICFP. PACMPL
  volume-to-edition mapping: Vol 7 = 2023, Vol 8 = 2024, Vol 9 = 2025, Vol 10 = 2026.
- Artifact evaluation runs after paper acceptance; badges are Functional, Reusable
  (Functional plus reuse-quality packaging), and Available (public archive with a DOI).
  No artifact camera-ready deadline is set, thanks to Zenodo versioning.
- PLDI 2025 named 6 Distinguished Papers among 89 accepted (about 6.7%).
- SIGPLAN publishes Empirical Evaluation Guidelines with a one-page checklist that
  PLDI evaluations are measured against.
- PLDI has no standing editor-in-chief; PACMPL has an editorial board, but acceptance
  decisions for Issue PLDI come from that year's PLDI review process.

## Not published yet or not stated (list re-checked 2026-12-28)

Recheck each cycle:

- PLDI 2028 dates, location, and submission deadline: nothing published
  (https://conf.researchr.org/home/pldi-2028 still returns HTTP 404). The November pattern is an
  extrapolation, not a fact.
- PLDI 2027 artifact **registration and submission dates** for authors: the Call for Artifacts tab
  still says "We will update this page in the coming weeks", and the deadlines page of the linked
  site, https://pldi27ae.hotcrp.com/, lists no date.
- PLDI 2027 registration fees: the registration page is still empty. The SIGPLAN-wide goal is in
  row 19.

Not stated by the PLDI 2027 call (read 2026-12-28): a length limit for the author response, and a
size limit for supplementary material.

Settled 2026-12-28: SIGPLAN's help with the APC (rows 19, 20). Settled 2026-12-27: PLDI 2027
dates and venue; the 2026 camera-ready date, volume number and accepted count; the AI policy;
conditional acceptance; supplementary-material rules; no abstract registration; presentation
wording.

## Still cycle-volatile (recheck every year)

Deadlines, page caps and template versions, the HotCRP instance URL, double-blind
FAQ wording, dual-submission and republication policy references, artifact badge
criteria and AE timeline, distinguished-paper mechanics, registration and
presentation rules, open-access rates, and the identity of all chairs.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "PLDI 2027",
  "verified": "2026-12-28",
  "rules": {
    "main_text_pages_max": {"value": 20, "source": "https://pldi27.sigplan.org/track/pldi-2027-papers", "note": "PLDI 2027 rules (latest published call; deadline Nov 12, 2026 has passed, no PLDI 2028 call yet): counts the AI Use section, excludes the Data-Availability Statement, references and supplementary material (appendices)"},
    "page_limit_includes_references": {"value": false, "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "review_mode": {"value": "double-blind", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers", "note": "anonymity holds through both reviewing rounds; supplementary material must be anonymized too"},
    "template": {"value": "\\documentclass[acmsmall,screen,review,anonymous,nonacm]{acmart}: single column, 10 pt font, 12 pt line spacing, 5.478 in x 7.884 in text block", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers", "note": "a different format is grounds for summary rejection"},
    "file_format": {"value": "PDF, printable on US Letter and A4", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "reference_style": {"value": "author-year or numeric, author's choice", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "portal": {"value": "HotCRP (pldi2027.hotcrp.com for PLDI 2027; closed)", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "required_statements": {"value": ["data_availability"], "source": "https://pldi27.sigplan.org/track/pldi-2027-papers", "note": "section titled 'Data-Availability Statement' right before the references in the initial submission; the call words it as 'we ask you to add'; explain it if there is no artifact"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://pldi27.sigplan.org/track/pldi-2027-papers", "note": "a clearly identifiable 'AI Use' section or paragraph in the main text if AI tools helped create code, proofs, data, tests or other research artifacts; writing assistance exempt"},
    "separate_upload_statements": {"value": ["conflict_of_interest"], "source": "https://pldi27.sigplan.org/track/pldi-2027-papers", "note": "potential conflicts are declared on the HotCRP submission site, not in the manuscript"},
    "llm_policy": {"value": "ACM authorship policy: disclose AI use in the research itself (AI Use section); no disclosure needed for writing assistance; authors accountable for all content; references to non-existent work are grounds for desk rejection", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "supplement_policy": {"value": "optional, uploaded with the paper, reviewers not required to read it; scripts for mechanized proofs that are a main contribution should be supplied at submission", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "anonymized_supplement_required": {"value": true, "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "preprint_policy": {"value": "home page and arXiv posting allowed; do not publicize broadly or contact Review Committee members; no concurrent submission (SIGPLAN Republication Policy)", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "data_code_policy": {"value": "voluntary artifact evaluation after acceptance; Data-Availability Statement in the submission", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers"},
    "apc": {"value": "none for ACM Open institutions; otherwise $500 (ACM/SIG members) or $750 (non-members) for 2027 conferences; ACM waivers rare; SIGPLAN says it helps authors in need who are outside ACM Open", "source": "https://pldi27.sigplan.org/track/pldi-2027-papers", "note": "the SIGPLAN help is stated at https://blog.sigplan.org/2026/07/20/sigplan-budget/ (read 2026-12-28), not in the call; ask the chairs"},
    "abstract_words_max": {"value": null, "note": "not stated in the PLDI 2027 call (read 2026-12-27)"},
    "submission_fee": {"value": null, "note": "the PLDI 2027 call mentions none (read 2026-12-27)"}
  }
}
```
