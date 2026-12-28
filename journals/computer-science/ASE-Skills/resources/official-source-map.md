# Official Source Map - ASE (IEEE/ACM Automated Software Engineering)

Access date: 2026-07-09. ASE 2027 home, research-track call, Important Dates and organizing
committee **re-verified 2026-12-27** (first on 2026-11-24) against the live `conf.researchr.org`
pages (direct fetch with `curl`; the 403 seen on 2026-07-09 no longer occurs), and the pack moved
from ASE 2026 to ASE 2027.

**Edition status, checked 2026-12-27.** The live edition is **ASE 2027**, the 42nd IEEE/ACM
International Conference on Automated Software Engineering, **El Paso, Texas, United States,
October 24-28, 2027** (El Paso Convention Center). Its Research Papers call and Important Dates are
published, so this pack now describes ASE 2027: abstract submission **4 March 2027** (added to the
dates page since 2026-11-24), paper submission **10 March 2027**, early-rejection
notification **19 May 2027**, author response **19-24 May 2027**, initial notification **10 June
2027**, major-revision submission **8 July 2027**, major-revision final notification **27 July
2027**, camera-ready **11 August 2027** (all AoE), via **https://ase2027.hotcrp.com**. Only the
Research Papers track is posted; NIER, Tools and Datasets, Journal-First, Industry Showcase and
Artifact Evaluation calls for 2027 are not yet out, so their ASE 2026 rows below are kept as
labelled history. ASE 2026 (Munich, October 12-16, 2026) has met.

This map records the official and cross-check sources used for ASE-specific facts in this pack.
ASE is the **IEEE/ACM International Conference on Automated Software Engineering**, dual-sponsored
by IEEE and ACM SIGSOFT. Its calendar, page budget, required template, publisher of record and
review mechanics are decided per edition. Reopen the current-cycle research-track call, the
Important Dates page, and the HotCRP site before giving submission-ready advice.

## Access method note

On 2026-07-09 direct fetches of `conf.researchr.org` returned **HTTP 403 Forbidden** from the
verification gateway, and the 2026 facts were read through **WebSearch renderings of the exact
URLs**, cross-checked against the ASE HotCRP sites, **dblp** (ASE proceedings under the historical
series key `conf/kbse`, from the conference's original name *Knowledge-Based Software Engineering*),
the **ACM Digital Library**, **IEEE Xplore**, and `se-deadlines.github.io`. On **2026-11-24** the
ASE 2027 pages (sources 1-4) and the ASE 2026 research-track page (source 6) were fetched
**directly** with `curl` and read in full; sources 1-4, 9 and 12 were read again the same way on
**2026-12-27**. Beware acronym collisions: "ASE" is also the
*Association for Science Education* and the *Association for Surgical Education*; none of their
pages informs this pack, and the Springer journal *Automated Software Engineering* (AUSE) is a
related but distinct venue.

## Primary official sources

| # | Source URL | What it verifies | Access date |
|---|---|---|---|
| 1 | https://conf.researchr.org/track/ase-2027/ase-2027-research-track | ASE 2027 Research Papers call: eight research areas, one primary and optional secondary area per paper; five review criteria (Significance, Novelty, Soundness, Verifiability, Presentation); outcomes **Accept, Major revision, or Reject**; **early rejection** of papers with all negative scores before the rebuttal; major revisions of up to four weeks against concrete criteria, with a point-by-point summary of changes checked by the discussion lead; **double-anonymous** review (no names/affiliations, third-person self-citation, no author-revealing URLs, anonymized organization names, acknowledgements discouraged at submission, arXiv allowed without naming ASE 2027), non-compliant papers desk-rejected; anonymity kept in the major-revision response letter; no concurrent submission; supplementary material may be published anonymously before submission and cited by DOI; HotCRP https://ase2027.hotcrp.com, English only, title/abstract/areas/conflicts at the abstract stage (dummy placeholders rejected); **IEEE Conference Proceedings format** (24pt title, 10pt text, `\documentclass[10pt,conference]{IEEEtran}` without compsoc/compsocconf); **at most 10 pages** of main text including figures, tables and appendices, **plus up to 2 pages** containing references and the Data Availability statement, over-length or misformatted papers desk-rejected; HotCRP format checker encouraged; camera-ready **11 pages** + 2; author list frozen after acceptance; one author must register and present; IEEE policy on research involving humans (IRB/ethics statement and consent report in the article); Open Science policy: replication package encouraged, and a supporting statement on its availability (or lack thereof) in a section named **Data Availability** after the Conclusion, not counted toward the page limit; separate ASE 2027 artifact evaluation committee; **IEEE generative-AI policy**: AI-generated content (text, figures, images, code) disclosed in the acknowledgments with the system and sections identified, editing/grammar use exempt (disclosure recommended), reviewers may not process manuscripts through public AI platforms; official publication date = availability in the IEEE Digital Library; PC Co-Chairs Jie M. Zhang (Mistral and King's College London) and Aldeida Aleti (Monash University). | 2026-12-27 |
| 2 | https://conf.researchr.org/dates/ase-2027 | ASE 2027 Important Dates (AoE): **abstract submission Thu 4 Mar 2027**; paper submission Wed 10 Mar 2027; early rejection notification Wed 19 May 2027; author response Wed 19 - Mon 24 May 2027; initial notification Thu 10 Jun 2027; major revision submission Thu 8 Jul 2027; major revision final notification Tue 27 Jul 2027; camera ready Wed 11 Aug 2027. | 2026-12-27 |
| 3 | https://conf.researchr.org/home/ase-2027 | ASE 2027 = 42nd edition, El Paso Convention Center, El Paso, Texas, USA, October 24-28, 2027; "More information coming soon"; only the Research Papers track listed. | 2026-12-27 |
| 4 | https://conf.researchr.org/committee/ase-2027/ase-2027-organizing-committee | ASE 2027 General Chair Marcelo F. Frias (University of Texas at El Paso); Program Co-Chairs Jie M. Zhang and Aldeida Aleti; Tools and Datasets Co-Chairs Jacques Klein (University of Luxembourg) and Mehrdad Sabetzadeh (University of Ottawa). | 2026-12-27 |
| 5 | https://ase2027.hotcrp.com | ASE 2027 research-track HotCRP submission site (address as given in source 1). | 2026-11-24 |
| 6 | https://conf.researchr.org/track/ase-2026/ase-2026-research-track | ASE 2026 (history): ACM Proceedings Template, `\documentclass[sigconf,review,anonymous]{acmart}`; 10 pages + up to 2 pages of ONLY references; mandatory data-availability statement; outcomes Accept, Revision, Reject; ACM authorship/generative-AI policy; ACM open-access APC subsidy for 2026 ($250 members / $350 non-members); camera-ready 3 August 2026; HotCRP `ase26.hotcrp.com`. | 2026-11-24 |
| 7 | https://conf.researchr.org/home/ase-2026 | ASE 2026 (41st edition) home: Munich, Germany, October 12-16, 2026 (history). | 2026-07-09 |
| 8 | https://conf.researchr.org/dates/ase-2026 | ASE 2026 Important Dates (history): research submission 26 March 2026; author response 25-27 May 2026. | 2026-07-09 |
| 9 | https://conf.researchr.org/track/ase-2026/ase-2026-nier | ASE 2026 NIER (New Ideas and Emerging Results) track: 4-page limit; groundbreaking / reflection / late-breaking-advances categories; separate HotCRP (`ase2026-nier.hotcrp.com`). No 2027 NIER call yet. | 2026-12-27 |
| 10 | https://conf.researchr.org/track/ase-2026/ase-2026-tools-and-data-sets | ASE 2026 Tools and Datasets (tool demonstrations) track: submissions not to exceed 4 pages including text, references, and figures. No 2027 call yet (2027 co-chairs named in source 4). | 2026-07-09 |
| 11 | https://conf.researchr.org/track/ase-2026/ase-2026-journal-first | ASE 2026 Journal-First track: eligible journals IEEE TSE, ACM TOSEM, EMSE (Springer); paper accepted after 1 Jan 2025. No 2027 call yet. | 2026-07-09 |
| 12 | https://conf.researchr.org/track/ase-2026/ase-2026-artifact-evaluation | ASE 2026 Artifact Evaluation track: authors apply for the Artifacts Available and Artifacts Reusable badges; the outcome section lists **Functional, Reusable and Available**; ACM's "Results Validated" badges are **not awarded**; three single-anonymous reviews; Distinguished Artifact award. No 2027 call yet. | 2026-12-27 |
| 13 | https://conf.researchr.org/home/ase-2025 + https://dblp.org/db/conf/kbse/ | ASE 2025 (40th edition): Seoul, Republic of Korea, November 16-20, 2025; ASE proceedings series (dblp `conf/kbse`) | 2026-07-09 |
| 14 | http://ase-conferences.org/most-influential-papers + https://conf.researchr.org/track/ase-2025/ase-2025-mip-award | ASE Most Influential Paper (MIP) award: the page says the selection window was originally 15±1 years and "then transitioned" to 10±1; honoree list 2010-2026; and the ASE steering-committee awards lineage | first URL 2026-12-28; second URL 2026-07-09 |
| 15 | https://conf.researchr.org/attending/ase-2027/registration | ASE 2027 registration page: no content posted, so no fees. | 2026-12-27 |
| 16 | ASE 2025 proceedings, "Message from the Chairs" (front matter; IEEE Xplore was not opened, the text was read in a copy of the front-matter PDF at https://tsingpig.github.io/files/ASE%202025%20papers/ASE%202025/pdfs/ASE2025-5DQL9ko9OwpjaORDC0qal7/573300z057/573300z057.pdf) | ASE 2025 research track: 1,190 submissions, 9 withdrawn and 45 desk-rejected, 1,136 reviewed; 113 accepted at the end of the discussion period and 134 after the major-revision round, **247 accepted in total**. | 2026-12-27 |

## Verified ASE 2027 facts used in skills

- **ASE 2027 is the 42nd IEEE/ACM International Conference on Automated Software Engineering**,
  **El Paso, Texas, USA, October 24-28, 2027** (source 3).
- **Research-track calendar (one cycle):** abstract submission **4 March 2027**; paper submission
  **10 March 2027**; early
  rejection notification **19 May 2027**; author response **19-24 May 2027**; initial notification
  **10 June 2027**; major-revision submission **8 July 2027**; final notification **27 July 2027**;
  camera-ready **11 August 2027**; all AoE, via `ase2027.hotcrp.com` (sources 1, 2, 5). The
  abstract stage takes title, abstract, areas and conflicts; submissions with dummy placeholders are
  rejected and cannot go on to the full-paper stage (source 1).
- **Format is IEEE for 2027** — the IEEE Conference Proceedings Formatting Guidelines: 24pt title,
  10pt text, LaTeX `\documentclass[10pt,conference]{IEEEtran}` **without** `compsoc` or
  `compsocconf` (source 1). ASE 2026 used ACM `acmart` sigconf (source 6): the template follows the
  dual IEEE/ACM sponsorship and flips between editions.
- **Page budget:** **10 pages** of main text (figures, tables, appendices included) **plus up to 2
  pages** containing references **and the Data Availability statement**; violations are
  desk-rejected. Camera-ready: **11 pages** + 2 (source 1). Unlike ASE 2026, the Data Availability
  statement no longer counts inside the 10 pages.
- **Data Availability section:** authors are asked to state the availability of a replication
  package (or why there is none) in a section named **Data Availability** after the Conclusion; it
  does not count toward the page limit and must stay anonymous (source 1).
- **Review is double-anonymous**, enforced by desk rejection; anonymity continues through the
  major-revision response letter (source 1).
- **Review model:** **early rejection** before rebuttal for papers with all negative scores; then
  **Accept / Major revision / Reject**. A Major revision is criteria-bound: reviewers specify
  concrete, actionable criteria needing up to four weeks and commit to accept in principle if they
  are met; authors return a revised paper with a **point-by-point summary of changes**, re-checked
  by the discussion lead (source 1). ASE 2026 called this outcome "Revision" (source 6).
- **Review criteria (2027):** Significance, Novelty, Soundness, Verifiability, Presentation (source 1).
- **Generative AI (2027 follows IEEE policy):** AI-generated content in the article must be
  disclosed in the **acknowledgments**, naming the system and the sections it produced; AI for
  editing and grammar is exempt from mandatory disclosure (recommended). Reviewers may not upload
  manuscripts to public AI platforms (source 1).
- **Human-subjects research:** IEEE policy requires an IRB/ethics statement (naming the body) and a
  consent statement, or an explanation of why not (source 1).
- **Publisher of record for 2027:** the official publication date is when the proceedings appear
  in the **IEEE Digital Library** (source 1); ASE 2026's was the ACM Digital Library (source 6).
- **Tracks (2026 pattern, 2027 calls pending):** Research Papers; **NIER** (4 pages; source 9);
  **Tools and Datasets** (≤4 pages; source 10); **Journal-First** (TSE / TOSEM / EMSE; source 11);
  Industry Showcase; Doctoral Symposium; workshops. **Artifact Evaluation** offered **Available** and
  **Reusable** badges in 2026, with **Functional** also listed as an outcome (source 12); ASE 2027 announces a separate artifact evaluation committee.
- **ASE 2026** (history) was the 41st edition, Munich, Germany, October 12-16, 2026; **ASE 2025**
  was the 40th, Seoul, November 16-20, 2025 (sources 7, 13).
- **The ASE Most Influential Paper award** revisits an influential paper from 10±1 years
  prior (originally 15±1; read 2026-12-28); ACM SIGSOFT Distinguished Paper awards are also given at
  ASE (source 14).
- **ASE 2025 acceptance (research track):** 247 of the 1,136 papers that went to review, about
  21.7% (20.8% of all 1,190 submissions); counts from the chairs' message, percentages computed here
  (source 16).

## The Accept/Major-revision/Reject model (honest reading of the "two-round" question)

ASE's research track is not a single accept/reject vote. Two mechanisms make it a two-stage
process: (1) an **early-rejection stage** that ends the process before rebuttal for papers with
uniformly negative initial scores; and (2) a first-class **Major revision** outcome (called
"Revision" in 2026) in which reviewers commit to acceptance-in-principle against explicit criteria
and re-read a revised paper plus its summary-of-changes. This is closer to a lightweight journal
revision than to a one-shot conference rebuttal. ASE 2027 has a single submission deadline; verify
the cadence on the current Important Dates page and never carry a previous year's structure forward.

## No editor-in-chief; dual sponsorship

ASE has **no standing editor-in-chief**; the rotating analogue is the per-edition General Chair and
Program Co-Chairs (for 2027: General Chair Marcelo F. Frias; PC Co-Chairs Jie M. Zhang and Aldeida
Aleti; source 4). ASE is **jointly sponsored by IEEE and ACM SIGSOFT**; which publisher's template
and digital library is "of record" alternates by edition (ACM for 2026, IEEE for 2027).

## Still cycle-volatile (recheck each cycle)

- ASE 2027 NIER, Tools and Datasets, Journal-First, Industry Showcase, Doctoral Symposium and
  Artifact Evaluation calls (page limits, deadlines, badges): not posted. The ASE 2027 home page
  lists only the Research Papers track (read 2026-12-27).
- ACM Digital Library indexing of ASE 2027 papers: the call names only the IEEE Digital Library and
  does not mention the ACM Digital Library (read 2026-12-27).
- Registration fees and any APC for ASE 2027: the call does not state either, and the registration
  page is empty (read 2026-12-27).

Resolved on 2026-12-27: the abstract deadline (4 March 2027, source 2), the 2026 badge set
(source 12) and the ASE 2025 acceptance counts (source 16). Resolved on 2026-11-24 (source 1/4): the
generative-AI disclosure policy wording, the Program Co-Chair / General Chair roster, and the ASE
2027 host city, dates and deadlines.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "ASE 2027",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 10, "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track", "note": "ASE 2027 research track: 10 pages of main text including figures, tables and appendices, plus up to 2 pages containing references and the Data Availability statement; camera-ready 11 + 2"},
    "page_limit_includes_references": {"value": false, "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "review_mode": {"value": "double-blind", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track", "note": "double-anonymous; non-compliant papers desk-rejected"},
    "anonymized_supplement_required": {"value": true, "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "required_statements": {"value": ["data_availability"], "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track", "note": "section named Data Availability after the Conclusion, not counted toward the 10 pages; must stay anonymous"},
    "conditional_statements": {"value": ["ai_use_disclosure", "ethics_approval", "informed_consent"], "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track", "note": "AI-generated content disclosed in the acknowledgments (IEEE policy; editing/grammar exempt); IRB/ethics and consent statements if the research involves human subjects"},
    "template": {"value": "IEEE Conference Proceedings format: \\documentclass[10pt,conference]{IEEEtran}, no compsoc/compsocconf; 24pt title, 10pt text", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "portal": {"value": "HotCRP (ase2027.hotcrp.com)", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "language": {"value": "English", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "file_format": {"value": "PDF", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "preprint_policy": {"value": "arXiv/preprints allowed but must not state submission to ASE 2027", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "llm_policy": {"value": "IEEE policy: disclose AI-generated content in the acknowledgments, naming the system and sections; editing/grammar use exempt (disclosure recommended)", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "data_code_policy": {"value": "open science: replication package encouraged (anonymous link or archive); Data Availability section required; separate post-acceptance artifact evaluation", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "supplement_policy": {"value": "supplementary material may be published anonymously before submission and cited by DOI; must conform to the double-anonymous policy", "source": "https://conf.researchr.org/track/ase-2027/ase-2027-research-track"},
    "abstract_words_max": {"value": null, "note": "not stated on the official pages as of 2026-12-27"},
    "apc": {"value": null, "note": "not stated on the ASE 2027 call as of 2026-12-27 (ASE 2026 listed ACM APCs; 2027 publishes via IEEE)"}
  }
}
```
