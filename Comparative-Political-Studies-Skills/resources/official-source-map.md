# CPS Official Source Map

Primary source map for *Comparative Political Studies* (CPS)-specific facts encoded in this pack.
**Re-verified 2026-12-28.**

**How the pages were read.** journals.sagepub.com and sagepub.com returned HTTP 403 to automated reads on
2026-12-27, so the live guidelines were read as **search renderings of the official page** (marked **[S]**
below) and cross-checked against the newest Internet Archive copy, captured **5 December 2024** (marked
**[A]**). A fact marked only [A] was not re-surfaced from the live page: confirm it before relying on it. On 2026-12-28 further search renderings confirmed the former [A]-only items.

## Official pages

- **https://journals.sagepub.com/author-instructions/cps** — Sage submission guidelines (search rendering, 2026-12-27).
- **https://web.archive.org/web/20241205002845/https://journals.sagepub.com/author-instructions/CPS**
  — full archived copy of the same page, 5 December 2024.
- **https://journals.sagepub.com/editorial-board/cps** — editorial board (search rendering, 2026-12-27).
- **https://web.archive.org/web/20251118153659/https://journals.sagepub.com/home/cps** — journal home,
  archived 18 November 2025: fourteen issues a year; average 33 days from submission to first decision;
  ISSN 0010-4140 / 1552-3829.
- **https://www.sagepub.com/journals/publication-ethics-policies/artificial-intelligence-policy**
  — Sage's publisher-wide AI policy (search rendering, 2026-12-27).
- **https://journals.sagepub.com/pb-assets/cmscontent/CPS/CPS_CallsforProposals.pdf** — undated call for
  special-issue and review-essay proposals (read directly 2026-12-27): review essays are proposed to the
  editors first and run to at most 5,000 words including references.
- **https://web.archive.org/web/20261013015534/https://www.sagepub.com/docs/default-source/rp-pages/info-for-authors/hybrid-oa-sage-choice/sage-choice-price-list-2026---external.xlsx?sfvrsn=4e6e819b_8**
  — Sage Choice price list 2026 (Internet Archive copy of 13 October 2026, read 2026-12-28; sagepub.com
  refuses automated reads): Comparative Political Studies, **USD 4,170 / GBP 3,058**.
- **https://dataverse.harvard.edu/dataverse/cps** — CPS Dataverse (address given in the guidelines; the site
  refused an automated read on 2026-12-27).

## Verified facts encoded in the pack

- **Length [S][A]:** maximum **11,000 words**; "references, tables and figures do not count"; "Longer
  submissions will not be considered". Double-spaced, 1-inch margins, 12-point font (Times New Roman
  preferred). A 12,000-word all-inclusive limit still seen on an older sagepub.com page is superseded.
- **Abstract [S][A]:** unstructured, **150 words**, between title and main text; submissions that do not
  meet this are not considered.
- **Keywords [S][A]:** a minimum of **2**, after the abstract.
- **File type [S][A]:** Word preferred. LaTeX accepted, but do not prepare the submission with `Sagej.cls`
  [S][A].
- **Review [S]:** double-anonymized; "three independent reviews are required for a manuscript to reach a
  Revise or Accept decision". "To ensure the integrity of the peer review
  process we assign reviewers and cannot accept author recommendations" [S][A].
- **Anonymization and declarations [S][A]:** the main file is fully anonymized. A separate **title page**,
  not sent to reviewers, carries authors, contact details, acknowledgments, and a section headed
  "Statements and Declarations" with every sub-heading: ethical considerations, consent to participate,
  consent for publication, declaration of conflicting interest, funding statement, data availability. If one
  does not apply, keep the heading and write "Not applicable".
- **ORCID [S][A]:** required for the submitting author; co-authors should link theirs before acceptance.
- **Replication [S][A]:** papers with quantitative analyses are not granted final acceptance until data,
  code, log files, and related materials are deposited at the CPS Dataverse.
- **Pre-analysis plans [S][A]:** allowed, not required; anonymized, as supplementary material.
- **AI:** AI chatbots may not be listed as authors, and the CPS page refers to Sage's policy [S][A]. That
  policy asks authors to disclose qualifying AI use on the **title page and in the main manuscript** (tool,
  purpose, how output was checked); basic language assistance generally needs no disclosure [S].
- **Fees [S][A]:** "There are no fees payable to submit or publish in this journal"; open access is optional and
  charged separately (USD 4,170 / GBP 3,058 on Sage's 2026 price list).
- **Preprints [S][A]:** considered; enter the DOI at submission and do not post updated versions during review.
- **References [S][A]:** APA style; in-text citations and list must match.
- **Submission files and portal [S][A]:** Sage Track (ScholarOne); cover letter saying why the manuscript is
  suitable, title page, anonymized manuscript, figures, supplemental material.
- **Editors [S]:** Benjamin W. Ansell (Oxford), David J. Samuels (Minnesota), Dawn Teele (Johns Hopkins).

## UNVERIFIED / verify-before-quoting

- **Notes and the word limit:** the exclusion covers references, tables, and figures only; footnotes are not
  mentioned, so count them.
- Desk-rejection rate and special tracks such as registered reports: not mentioned on the pages read.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Comparative Political Studies",
  "verified": "2026-12-28",
  "rules": {
    "main_text_words_max": {"value": 11000, "source": "https://journals.sagepub.com/author-instructions/cps", "note": "references, tables and figures excluded; footnotes not listed as excluded, so add them. Longer submissions are not considered. Read via search rendering (live page 403)"},
    "abstract_words_max": {"value": 150, "source": "https://journals.sagepub.com/author-instructions/cps", "note": "'unstructured abstract of 150 words'; submissions without it are not considered"},
    "abstract_format": {"value": "unstructured", "source": "https://journals.sagepub.com/author-instructions/cps"},
    "keywords_required": {"value": true, "source": "https://journals.sagepub.com/author-instructions/cps"},
    "keywords_min": {"value": 2, "source": "https://journals.sagepub.com/author-instructions/cps"},
    "keywords_max": {"value": null, "note": "no maximum stated in the guidelines (search rendering 2026-12-27; December 2024 archive)"},
    "review_mode": {"value": "double-blind", "source": "https://journals.sagepub.com/author-instructions/cps", "note": "'double-anonymized'; three independent reviews needed for a Revise or Accept decision"},
    "separate_upload_statements": {"value": ["ethics_approval", "informed_consent", "conflict_of_interest", "funding", "data_availability", "acknowledgments"], "source": "https://journals.sagepub.com/author-instructions/cps", "note": "on the separate title page under 'Statements and Declarations'; write 'Not applicable' rather than omitting a heading"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://www.sagepub.com/journals/publication-ethics-policies/artificial-intelligence-policy", "note": "if generative AI was used beyond basic language help: Sage policy asks for disclosure on the title page and in the manuscript"},
    "cover_letter": {"value": "required", "source": "https://journals.sagepub.com/author-instructions/cps", "note": "says why the manuscript suits CPS; search rendering 2026-12-28 and December 2024 archive"},
    "submission_fee": {"value": "none to submit or publish; optional open access charged separately", "source": "https://journals.sagepub.com/author-instructions/cps", "note": "search rendering 2026-12-27; same sentence in the December 2024 archive"},
    "apc": {"value": "optional open access (Sage Choice) USD 4,170 / GBP 3,058", "source": "https://web.archive.org/web/20261013015534/https://www.sagepub.com/docs/default-source/rp-pages/info-for-authors/hybrid-oa-sage-choice/sage-choice-price-list-2026---external.xlsx?sfvrsn=4e6e819b_8", "note": "Sage Choice price list 2026, Internet Archive copy of 2026-10-13; GBP rounded"},
    "portal": {"value": "Sage Track (ScholarOne)", "source": "https://journals.sagepub.com/author-instructions/cps"},
    "reference_style": {"value": "APA", "source": "https://journals.sagepub.com/author-instructions/cps"},
    "file_format": {"value": "Word preferred; LaTeX accepted but not with Sagej.cls; double-spaced, 1-inch margins, 12-point", "source": "https://journals.sagepub.com/author-instructions/cps"},
    "data_code_policy": {"value": "quantitative papers: data, code and log files on the CPS Dataverse before final acceptance", "source": "https://journals.sagepub.com/author-instructions/cps"},
    "preprint_policy": {"value": "preprints considered; enter the DOI at submission and do not update the preprint during review", "source": "https://journals.sagepub.com/author-instructions/cps"},
    "llm_policy": {"value": "AI cannot be an author; Sage policy: disclose generative use on the title page and in the manuscript (tool, purpose, checking)", "source": "https://www.sagepub.com/journals/publication-ethics-policies/artificial-intelligence-policy"}
  }
}
```
