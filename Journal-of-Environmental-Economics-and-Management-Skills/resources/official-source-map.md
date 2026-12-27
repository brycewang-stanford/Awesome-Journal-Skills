# Journal of Environmental Economics and Management Official Source Map

Primary source map for facts used in the JEEM skill pack. Official pages **re-verified 2026-12-27**. Re-check editor names, fees, portal forms, data policies, and style details before relying on them. No item in this map is currently marked 待核实.

## How the pages were read (2026-12-27)

The live ScienceDirect pages return HTTP 403 to automated reads, so each fact below comes from one of these:

- **Archive (full Guide for Authors), captured 2026-03-25:** https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors — read in full; the main source for this map.
- **Archive (home page), captured 2026-10-17:** https://web.archive.org/web/20261017075904/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management
- **Search-engine rendering** of the live Guide, https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors (undated): confirms double anonymized review, the 250-word abstract, Option C, and the short-paper limits.
- **Archive (old Guide), captured 2024-01-22:** https://web.archive.org/web/20240122085757/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors — used only to show what has changed.
- **Direct:** Editorial Manager entry, https://www.editorialmanager.com/jeem/default2.aspx; AERE journals page, https://aere.org/resources/

## Official pages

- **https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management** — journal home: scope, editors, APC.
- **https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors** — Guide for Authors.
- **https://www.elsevier.com/journals/journal-of-environmental-economics-and-management/0095-0696/guide-for-authors** — older address of the same Guide.

## Verified facts (Guide captured 2026-03-25 unless noted)

| Fact | Detail |
|------|--------|
| Scope | Theoretical and empirical papers on natural resources and the environment. No book reviews, literature reviews, or policy briefs; rarely replications or established methods applied to new cases |
| Review | **Double anonymized**; typically at least two reviewers. Title page (author details, acknowledgements, corresponding author's full address and email) and anonymized manuscript are **separate files** |
| Rejection | Rejected papers are not reconsidered unless the decision letter says so; one formal appeal per submission under Elsevier's appeal policy |
| **Submission fee** | **US$100** for all unsolicited manuscripts; **US$50** for full-time students; non-refundable, including on desk rejection; no page charges; one waiver, valid for one year, for reviewers who report on time; no second fee for papers sent through Elsevier's article transfer service |
| Abstract / keywords / JEL | At most **250 words**; **1 to 7** English keywords; "Please provide up to **6** standard JEL classification codes" |
| Notes and short papers | At most **6,000 words** excluding tables, figures, and appendices (state the exact count); at most **5** tables and figures combined, one page each; appendices unlimited but due with the first submission. The 2024 Guide's figure of under 3,000 words is out of date |
| Regular papers | No word limit stated |
| Optional items | Highlights (3 to 5 bullets, 85 characters each) and graphical abstract are encouraged |
| Research data | **Option C**: deposit data in a repository and cite/link it, or state why it cannot be shared. A data statement at submission is encouraged |
| Declarations | Competing interests through Elsevier's declarations tool (Word file); funding sources disclosed; CRediT roles required from the corresponding author; generative-AI use declared before the references at first submission |
| Files / references | Editable .doc/.docx or .tex; references in any consistent style at submission, author-year style applied at proof |
| Preprints | Allowed; optional SSRN posting during submission |
| Open-access APC | **USD 4,160** excluding taxes (home archive 2026-10-17; the Insights page still renders USD 3,980) |
| Portal | Editorial Manager, code `jeem` |

**Replication policy changed.** The 2024 Guide required code, final datasets, and readme files on Mendeley Data or an equivalent on acceptance, and proprietary-data exemption requests at initial submission. That section is not in the 2026-03 Guide, which has the Option C text instead.

## Editors (home page captured 2026-10-17)

**Co-Editors-in-Chief: Andreas Lange (University of Hamburg) and Joshua Linn (University of Maryland).** The pair recorded on 2026-06-22 (Roger H. von Haefen and Andreas Lange) is out of date: von Haefen is no longer listed.

## AERE

AERE's journals page (read directly 2026-12-27) lists two journals, JAERE and REEP, and not JEEM. An AERE newsletter of November 2013, https://www.aere.org/assets/newsletter/aerenovnewsletter2013.pdf (search rendering; the PDF address no longer serves the file), says AERE's affiliation with JEEM would formally end after the May 2014 issue.

## Inferred, not official

Sibling boundary (Review of Environmental Economics and Policy, AEJ: Economic Policy, Journal of Public Economics, Nature Climate Change) is inferred from journal scope and the local repository taxonomy.

## Unverified / volatile items

- Whether an invited resubmission after rejection pays the fee again: the [Guide](https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors) does not say (full text captured 2026-03-25, and a search-engine rendering of the current fee section read 2026-12-27). Ask the editorial office.
- The Guide was read from a capture nine months old; re-open the live page before submitting.
- **Significance stars:** the Guide states no rule.
- Exemplar articles must be verified in the official archive or DOI page before being cited as real examples.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Environmental Economics and Management",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "double-blind", "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors", "note": "'double anonymized': title page (author details, acknowledgements) and anonymized manuscript uploaded as separate files"},
    "abstract_words_max": {"value": 250, "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "keywords_required": {"value": true, "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "keywords_min": {"value": 1, "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "keywords_max": {"value": 7, "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors", "note": "English keywords"},
    "jel_codes_required": {"value": true, "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors", "note": "'Please provide up to 6 standard JEL classification codes'"},
    "submission_fee": {"value": "USD 100 for all unsolicited manuscripts; USD 50 for full-time students; non-refundable; one waiver for reviewers who report on time; no page charges", "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "separate_upload_statements": {"value": ["conflict_of_interest", "author_contributions"], "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors", "note": "competing-interests declaration: Word file from the Elsevier declarations tool; CRediT roles are required from the corresponding author. Keep both, and funding details, out of the anonymized manuscript"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors", "note": "only if AI tools were used in manuscript preparation (basic grammar/spelling/reference tools exempt): new section before the references at first submission"},
    "data_code_policy": {"value": "Option C: deposit research data in a repository and cite/link it, or state why it cannot be shared; a data statement at submission is encouraged", "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "apc": {"value": "optional open access: USD 4,160 excluding taxes (home page captured 2026-10-17)", "source": "https://web.archive.org/web/20261017075904/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management"},
    "portal": {"value": "Elsevier Editorial Manager (https://www.editorialmanager.com/jeem/)", "source": "https://www.editorialmanager.com/jeem/default2.aspx"},
    "reference_style": {"value": "any consistent style at submission; author-year journal style applied at proof stage", "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "file_format": {"value": "editable .doc/.docx (single column) or .tex source; a PDF is not an acceptable source file", "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "preprint_policy": {"value": "preprints allowed and not counted as prior publication; optional free SSRN posting during submission", "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "llm_policy": {"value": "declare AI use in manuscript preparation before the references at first submission; AI tools cannot be authors; generative AI may not create or alter images unless part of the research method", "source": "https://web.archive.org/web/20260325113345/https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management/publish/guide-for-authors"},
    "main_text_words_max": {"value": null, "note": "the Guide states no limit for regular papers. Notes and short papers: 6,000 words excluding tables, figures and appendices, and at most 5 tables and figures combined"}
  }
}
```
