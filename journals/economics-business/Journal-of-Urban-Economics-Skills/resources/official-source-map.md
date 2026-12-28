# Journal of Urban Economics Official Source Map

Primary source map for facts used in the JUE skill pack. Official pages **re-verified 2026-12-27**. Re-check editor names, fees, portal forms, data policies, and style details before relying on them. Items not confirmed from an official page are marked **待核实** in the skills.

## How the pages were read (2026-12-27)

The live ScienceDirect pages return HTTP 403 to automated reads, so each fact below comes from one of these:

- **Archive (home page), captured 2026-10-17:** https://web.archive.org/web/20261017120640/https://www.sciencedirect.com/journal/journal-of-urban-economics
- **Archive (policies page), captured 2024-01-22:** https://web.archive.org/web/20240122085647/https://www.sciencedirect.com/journal/journal-of-urban-economics/about/policies-and-guidelines
- **Archive (Guide), captured 2024-02-25:** https://web.archive.org/web/20240225142102/https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors — the newest archived Guide that loads; the live Guide has since been rewritten.
- **Search-engine rendering** of the live Guide, https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors, and of the live replication policy, https://www.sciencedirect.com/journal/journal-of-urban-economics/about/policies-and-guidelines/mandatory-replication-policy-journal-of-urban-economics (undated)
- **Direct:** JUE's own PDFs for JUE Insight (https://api.journals.elsevier.com/media/tfladzqy/jue-insights-submissionguidelines.pdf, file dated 2024-07-17) and prior review (https://legacyfileshare.elsevier.com/promis_misc/yjuec-prior-review-submission-option.pdf, file dated 2023-08-31); Editorial Manager entry, https://www.editorialmanager.com/yjuec/default2.aspx

## Official pages

- **https://www.sciencedirect.com/journal/journal-of-urban-economics** — journal home: scope, editors, APC.
- **https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors** — Guide for Authors.
- **https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/open-access-options** — open-access options.
- **https://www.elsevier.com/journals/journal-of-urban-economics/0094-1190/guide-for-authors** — older address of the same Guide.

## Verified facts

| Fact | How read |
|------|----------|
| Review: **single anonymized** (the Guide also says single-blind); author names and affiliations are required on the title page and manuscripts without them are returned; at least two reviewers if sent out; editors may reject without outside review | search rendering |
| **Submission fee: US$100**, nonrefundable, new submissions only; **US$50** for full-time students; VAT added for European authors; possible waivers for some low-income countries; no fee for invited resubmissions; the paper is considered only after payment | search rendering; same in the 2024 Guide |
| Abstract at most **250 words** | search rendering |
| **1 to 7** English keywords | search rendering (the 2024 Guide said a maximum of 6) |
| Generative-AI declaration at first submission, before the references | search rendering |
| Competing interests: Elsevier's declarations tool must always be completed ("I have nothing to declare" if none) | search rendering; the 2024 Guide also required a statement even with nothing to declare |
| CRediT author contributions required from the corresponding author | search rendering; 2024 Guide |
| **Mandatory replication policy** for papers submitted from 1 April 2022: replication folder with data, code, and a Read Me file in a major repository (Mendeley Data integrated; ICPSR accepted; author websites not) on acceptance and before publication | policies archive 2024-01-22; search rendering |
| The 2024 Guide places the deposit after a conditional accept and before the final accept | Guide archive 2024-02-25 |
| Data exemption: only in the cover letter at initial submission, saying if and how others can get the data; editors may decline to review; no later exceptions | policies archive; search rendering |
| Experimental papers: original instructions in full as an appendix, plus pilots and quizzes, at submission | policies archive 2024-01-22 |
| **JUE Insight** short papers: at most 6,000 words (main text and footnotes/endnotes) and 5 one-page exhibits; 200 more words per exhibit below five; 7,000 with none; title must start "**JUE Insight:**" (singular, colon); article type "SI: JUE Insights Short Papers"; word count reported in the cover letter | JUE PDF, read directly |
| **Prior-review option:** authors may submit all correspondence from an earlier submission to a listed general-interest or AEJ journal, as one PDF uploaded as the cover letter; leaving anything out means rejection | JUE PDF, read directly (the 2024 Guide limited it to top-5 journals) |
| Open-access APC **USD 4,500** excluding taxes | Elsevier's APC price list, prices as of 2 December 2026, read directly 2026-12-27 (https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx); home archive 2026-10-17. The USD 4,830 in search renderings of the open-access and Insights pages does not match the current list |
| Portal: Editorial Manager, code `yjuec` | Guide archive; opened directly |

The general research-data section of the current Guide renders as Elsevier Option A (deposit encouraged). JUE's own mandatory replication policy is stricter and is the one to follow.

## Editors (home page captured 2026-10-17)

**Editors: Kristian Behrens (University of Quebec in Montreal) and Stephan Heblich (University of Toronto).** The pair recorded on 2026-06-22 (Nathaniel Baum-Snow and Kristian Behrens) is out of date: Baum-Snow is no longer listed as Editor.

## Inferred, not official

Sibling boundary (Journal of Public Economics, Journal of Economic Geography, Regional Science and Urban Economics, AEJ: Applied) is inferred from journal scope and the local repository taxonomy.

## Unverified / volatile items

- **JEL codes:** the 2024 Guide asked for up to 6; the current wording could not be read: **待核实** (tried 2026-12-27: live Guide HTTP 403, no 2025–26 archive capture, three searches of sciencedirect.com did not surface the section).
- **Highlights:** the 2024 Guide has no Highlights section, only "Graphical Abstracts / Highlights files (where applicable)" in its checklist; the current rule could not be read: **待核实** (same attempts as for JEL codes).
- **Significance stars:** the archived Guide (2024-02-25, read 2026-12-27) states no rule.
- Exemplar articles: bibliographic details of the five in `resources/exemplars/library.md` were read in the DOI records on 2026-12-27. Check any added paper the same way.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Urban Economics",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "single-blind", "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors", "note": "'single-blind anonymized'; author names and affiliations must be on the title page or the manuscript is returned; at least two reviewers if sent out; read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "abstract_words_max": {"value": 250, "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors", "note": "read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "keywords_required": {"value": true, "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors"},
    "keywords_min": {"value": 1, "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors"},
    "keywords_max": {"value": 7, "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors", "note": "English keywords; read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "submission_fee": {"value": "USD 100 nonrefundable for new submissions; USD 50 for full-time students; VAT added for European authors; waivers for some low-income countries; no fee for invited resubmissions", "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors", "note": "read via search-engine rendering of the live Guide (page itself HTTP 403); same figures in the 2024 archived Guide"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors", "note": "only if AI tools were used in manuscript preparation: new section before the references at first submission"},
    "separate_upload_statements": {"value": ["conflict_of_interest"], "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors", "note": "the Elsevier declarations tool must always be completed, even with nothing to declare; read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "data_code_policy": {"value": "mandatory replication folder (data, code, Read Me) in a major repository on acceptance and before publication; exemption for proprietary data only if requested in the cover letter at initial submission", "source": "https://web.archive.org/web/20240122085647/https://www.sciencedirect.com/journal/journal-of-urban-economics/about/policies-and-guidelines", "note": "the replication policy page also surfaced in a search rendering on 2026-12-27"},
    "apc": {"value": "optional open access: USD 4,500 excluding taxes (Elsevier price list as of 2 December 2026)", "source": "https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx"},
    "portal": {"value": "Elsevier Editorial Manager (https://www.editorialmanager.com/yjuec/)", "source": "https://www.editorialmanager.com/yjuec/default2.aspx"},
    "reference_style": {"value": "any consistent style at submission; author-year journal style applied at proof stage", "source": "https://web.archive.org/web/20240225142102/https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors", "note": "2024 archived Guide; this section did not surface in the current rendering"},
    "llm_policy": {"value": "declare AI use in manuscript preparation in a new section before the references at first submission; AI tools cannot be authors", "source": "https://www.sciencedirect.com/journal/journal-of-urban-economics/publish/guide-for-authors", "note": "read via search-engine rendering of the live Guide (page itself HTTP 403)"},
    "main_text_words_max": {"value": null, "note": "no limit for full articles is stated on the pages read. JUE Insight short papers: 6,000 words and 5 exhibits, plus 200 words for each exhibit below five (7,000 with none)"},
    "jel_codes_required": {"value": null, "note": "could not be checked in the current Guide (HTTP 403; section did not surface in search renderings); the 2024 archived Guide asked for up to 6 codes"},
    "cover_letter": {"value": null, "note": "no general requirement found; a cover letter is needed to request a data exemption, to report the JUE Insight word count, or to use the prior-review option"}
  }
}
```
