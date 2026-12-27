# Entrepreneurship Theory and Practice Official Source Map

Primary source map for facts used in the ETP skill pack. **Re-verified 2026-12-27.** Re-check editor names, fees, exact length limits, portal forms, data policies, and style details before relying on them. Items not confirmed from an official page are marked **待核实** in the skills.

**How the sources were read on 2026-12-27.** SAGE's sites refused automated reads (HTTP 403). The author guidelines were read in full from an Internet Archive capture of 24 June 2025; search-engine renderings of the current page confirmed the 40-page length, the 100-word abstract, the 2–5 keywords, and the two Research Brief figures. The Syracuse University and USASBE pages opened directly.

## Official pages

- **https://journals.sagepub.com/author-instructions/ETP** — SAGE submission guidelines. HTTP 403; search rendering only.
- **https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP** — the same guidelines, archived 24 June 2025. Read in full.
- **https://web.archive.org/web/20251210022957/https://in.sagepub.com/en-in/ind/entrepreneurship-theory-and-practice/journal202602** — SAGE product page, archived 10 December 2025: editor, frequency, portal.
- **https://journals.sagepub.com/editorial-board/etp** — editorial board. Search rendering only.
- **https://whitman.syracuse.edu/about/newsroom/whitman-news/news-detail/2026/04/08/etp-at-50--the-past--present-and-future-of-entrepreneurship-research** — Syracuse University news item of April 8, 2026 on Wiklund's farewell editorial. Read directly.
- **https://journals.sagepub.com/toc/etp/50/4** — contents of the July 2026 issue, with the "ETP at 50" editorial. Search rendering only.
- **https://journals.sagepub.com/pb-assets/cmscontent/ETP/ETP_%20Dataset_Guidelines-1562010339180.pdf** — ETP Dataset Guidelines. Search rendering only.
- **https://www.usasbe.org/publications** — USASBE publications page, which lists ETP. Read directly.
- **https://journals.sagepub.com/home/etp** — SAGE journal home. Not readable this time.

## Facts used in the skills

| Fact | Value | Source |
|------|-------|--------|
| Scope | Entrepreneurship theory, new ventures, founder teams, entrepreneurial finance, ecosystems, and family business; empirical (quantitative or qualitative), conceptual, and brief papers | SAGE guidelines |
| Publisher | SAGE; bi-monthly; eISSN 1540-6520. The undated Dataset Guidelines carry the address "c/o Whitman School of Management" (Syracuse, Wiklund's school), which may change with the editor; the author guidelines give no office address | SAGE product page (archive); Dataset Guidelines |
| Editor-in-Chief | Johan Wiklund (Syracuse University) is still shown on the SAGE editorial-board page. His "ETP at 50" editorial (volume 50, issue 4, July 2026) marks his departure after nine years. No successor was found | SAGE editorial board; Syracuse news item; issue contents page |
| Submission portal | ScholarOne, https://mc.manuscriptcentral.com/ETP | SAGE product page and guidelines |
| Review model | Double-anonymized; the journal assigns reviewers and cannot accept author recommendations; two independent reviews are required for a Revise or Accept decision; the Editor-in-Chief decides | SAGE guidelines |
| Selectivity | Fewer than 10% of submissions are accepted | SAGE guidelines (June 2025 archive) |
| Original Articles | Typically no more than 40 pages, all inclusive; double-spaced, 12-point Times New Roman, 1-inch margins; no lower limit | SAGE guidelines |
| Research Briefs | **The page gives two figures:** no longer than 20 pages plus tables and references, and typically no more than 25 pages. Four types: replication studies, registered reports, theoretical briefs, methodological briefs | SAGE guidelines |
| Abstract | Unstructured, 100 words; submissions that do not meet this will not be considered | SAGE guidelines |
| Keywords | 2–5, listed after the abstract | SAGE guidelines |
| References | APA | SAGE guidelines |
| File type | Word preferred; LaTeX accepted, with a SAGE template | SAGE guidelines |
| Files | Cover letter saying why the manuscript is suitable; title page; anonymized manuscript | SAGE guidelines |
| Declarations | "Statements and Declarations" on the title page: ethical considerations, consent to participate, consent for publication, declaration of conflicting interest, funding statement, data availability; "Not applicable" where one does not apply | SAGE guidelines |
| ORCID | Required for the submitting author | SAGE guidelines |
| Data | Authors are encouraged to share data, include a data availability statement, and cite the data | SAGE guidelines |
| Reused datasets | Disclose in the cover letter all earlier or ongoing work from the same dataset, with a table comparing research questions, theory, variables, and sample | ETP Dataset Guidelines |
| Preprints | Accepted; give the DOI, tell the office, and do not update the preprint during review | SAGE guidelines |
| Generative AI | AI chatbots should not be listed as authors; SAGE's generative-AI policy applies | SAGE guidelines |
| Fees | No fees payable to submit or publish; optional open access through Sage Choice for a fee, amount not stated | SAGE guidelines |
| Sibling boundary | Journal of Business Venturing, Strategic Entrepreneurship Journal, Research Policy, and Academy of Management Journal | Inferred from journal scope and local repository taxonomy |

## Corrections made on 2026-12-27

- The workflow skill called Johan Wiklund "executive editor". He is listed as Editor-in-Chief, and has announced his departure.
- The review skill expected two to three reviewers. The guidelines require two independent reviews and refuse author recommendations.
- The abstract limit (100 words), keyword range, required declarations, and ORCID rule had been left open; they are now stated.
- It was unclear whether tables and references count toward the 40 pages. They do ("all inclusive").

## Unverified / volatile items

- **Editor-in-Chief from the second half of 2026:** confirm on the SAGE editorial-board page before naming anyone in a cover letter.
- **Ownership:** SAGE's product page (archive captures of 2026-02-13 and 2026-12-07, https://web.archive.org/web/20261207174730/https://uk.sagepub.com/en-gb/eur/entrepreneurship-theory-and-practice/journal202602) and the author guidelines name no owner or sponsoring society, read 2026-12-27. The journal's partner site FamilyBusiness.org (EIX, April 2023, https://www.familybusiness.org/content/announcing-our-new-partnership-with-entrepreneurship-theory-and) says the journal was transferred to Baylor University and that the publishing rights went to SAGE in 2018. Do not state a current owner, or call ETP the official journal of USASBE.
- **Sage Choice amount** and the text of SAGE's AI policy: not readable (sagepub.com HTTP 403). A search rendering of SAGE's Sage Choice page on 2026-12-27 gives a general range of USD 3,000 to 4,000, with exceptions by title; no ETP figure was found.
- **Research Brief length:** ask the editorial office if a brief falls between the two figures.
- Exemplar articles: bibliographic details of the five in `resources/exemplars/library.md` were read in the DOI records on 2026-12-27. Check any added paper the same way.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree. Limits are for an Original Article.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Entrepreneurship Theory and Practice",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "double-blind", "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP", "note": "'double-anonymized'; author reviewer recommendations are not accepted"},
    "main_text_pages_max": {"value": 40, "soft": true, "source": "https://journals.sagepub.com/author-instructions/ETP", "note": "Original Article, 'typically no more than 40 pages ... all inclusive'. Research Briefs are shorter (the page gives both 20 pages plus tables and references, and 25 pages)"},
    "page_limit_includes_references": {"value": true, "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP", "note": "'all inclusive'"},
    "abstract_words_max": {"value": 100, "source": "https://journals.sagepub.com/author-instructions/ETP", "note": "'Submissions that do not meet this requirement will not be considered'"},
    "abstract_format": {"value": "unstructured", "source": "https://journals.sagepub.com/author-instructions/ETP"},
    "keywords_required": {"value": true, "source": "https://journals.sagepub.com/author-instructions/ETP"},
    "keywords_min": {"value": 2, "source": "https://journals.sagepub.com/author-instructions/ETP", "note": "page wording: 'a minimum of 2-5 keywords'"},
    "keywords_max": {"value": 5, "source": "https://journals.sagepub.com/author-instructions/ETP", "note": "page wording: 'a minimum of 2-5 keywords'"},
    "significance_stars": {"value": null, "note": "the guidelines do not address significance asterisks"},
    "separate_upload_statements": {"value": ["ethics_approval", "informed_consent", "conflict_of_interest", "funding", "data_availability"], "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP", "note": "'Statements and Declarations' section on the title page, not in the anonymized manuscript; write 'Not applicable' where one does not apply"},
    "cover_letter": {"value": "required", "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP", "note": "listed among the submission files; also disclose other work from the same dataset"},
    "submission_fee": {"value": "none", "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP"},
    "apc": {"value": null, "note": "optional open access through Sage Choice carries a fee; the guidelines do not state the amount; SAGE's general range is USD 3,000 to 4,000 with exceptions by title (search rendering, 2026-12-27)"},
    "portal": {"value": "ScholarOne (https://mc.manuscriptcentral.com/ETP)", "source": "https://web.archive.org/web/20251210022957/https://in.sagepub.com/en-in/ind/entrepreneurship-theory-and-practice/journal202602", "note": "ORCID iD of the submitting author required"},
    "file_format": {"value": "Word preferred, LaTeX accepted; double-spaced, 12-point Times New Roman, 1-inch margins", "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP"},
    "reference_style": {"value": "APA", "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP"},
    "data_code_policy": {"value": "data sharing, a data availability statement and data citation are encouraged; other work from the same dataset must be disclosed in the cover letter", "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP", "note": "dataset disclosure: https://journals.sagepub.com/pb-assets/cmscontent/ETP/ETP_%20Dataset_Guidelines-1562010339180.pdf"},
    "preprint_policy": {"value": "accepted; give the preprint DOI at submission and do not update the preprint during review", "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP"},
    "llm_policy": {"value": "AI chatbots should not be listed as authors; SAGE's generative-AI policy applies", "source": "https://web.archive.org/web/20250624202015/https://journals.sagepub.com/author-instructions/ETP"}
  }
}
```
