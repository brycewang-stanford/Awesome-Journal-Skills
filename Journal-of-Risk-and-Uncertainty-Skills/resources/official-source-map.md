# Journal of Risk and Uncertainty Official Source Map

Primary source map for facts used in the JRU skill pack. **Re-verified 2026-12-27.** Re-check editor names, charges, limits and policies before relying on them. Items not confirmed from an official page are marked **待核实** in the skills.

Live pages on link.springer.com answered every request on 2026-12-27 with a Springer Nature "HTTP 503 Service Unavailable" page (tried twice, not worked around), so the sources below are **Internet Archive snapshots**, read on 2026-12-27, plus a **search-engine rendering** of the current pages the same day where stated.

## Official pages

| # | URL | What it verifies | How it was read |
|---|---|---|---|
| 1 | https://link.springer.com/journal/11166 | Hybrid model; overview; Editor-in-Chief; metrics; ISSNs; submission link | archive snapshot of 2026-10-15 |
| 2 | https://link.springer.com/journal/11166/submission-guidelines | Length limit, fee, abstract, keywords, JEL codes, files, declarations, references, data statement, LLM rule | archive snapshot of 2025-10-08; length limit, "no submission fee" and contact address confirmed in a search rendering on 2026-12-27 |
| 3 | https://link.springer.com/journal/11166/ethics-and-disclosures | Peer-review model | archive snapshot of 2025-10-07 |
| 4 | https://link.springer.com/journal/11166/aims-and-scope | Scope and exclusions | archive snapshot of 2026-03-12; exclusions confirmed in a search rendering on 2026-12-27 |
| 5 | https://link.springer.com/journal/11166/editorial-board | Editor, managing editor, associate and advisory editors | archive snapshot of 2025-10-08 |
| 6 | https://link.springer.com/journal/11166/how-to-publish-with-us | APC and subscription route | search rendering on 2026-12-27 (two queries); no archive copy exists |

## Verified facts (2026-12-27)

- **Length:** "Manuscripts should not exceed 40 pages in length (including notes, references, tables, and legends). Any manuscript longer than 50 pages will be rejected without review." (#2)
- **Submission fee:** "There is no submission fee." Enquiries: JRU@vanderbilt.edu. (#2)
- **Review model:** "Research content published in this journal is peer reviewed (single-anonymous)." Referees see the authors' names. (#3)
- **Scope:** original empirical, experimental and theoretical work on risk-bearing behavior and decision making under uncertainty, including decision theory, experiments, real-world risk taking, behavioral models of choice, and risk and public policy. Review papers are welcome. (#4)
- **Exclusions:** JRU "does not publish finance or behavioral finance research, game theory, note length work, or papers that treat Likert-type scales as having cardinal significance." (#4)
- **Introductions** must set out the research and its implications in a manner accessible to knowledgeable researchers in other disciplines. (#4)
- **Editor-in-Chief:** W. Kip Viscusi (Vanderbilt University). Managing Editor: Mia Barnes (2025-10 board). (#1, #5)
- **Submission system:** Springer Nature's own system (https://submission.springernature.com/new-submission/11166/3), not Editorial Manager. (#1)
- **Abstract:** 150 to 250 words. **Keywords:** 4 to 6. **JEL codes:** an appropriate number should be provided. (#2)
- **Files:** "Manuscripts should be submitted in Word"; LaTeX is accepted for manuscripts with mathematical content, Springer Nature template recommended. Without a complete set of editable source files the article is not considered for review. (#2)
- **Declarations:** a "Statements and Declarations" section with Competing Interests; submissions without the relevant declarations are returned as incomplete. Funding, ethics approval and consent are added there where they apply. Author contributions and competing interests must **also** be entered in the submission interface. (#2)
- **Data availability:** all original research must include a data availability statement; repository deposit is strongly encouraged, not required. (#2)
- **References:** author-year citations, alphabetical list, APA 7. Table notes may use asterisks for significance values. (#2)
- **AI:** LLMs cannot be authors; document LLM use in the Methods section; AI-assisted copy editing need not be declared. (#2)
- **Open access:** hybrid; APC GBP 2,290 / USD 3,190 / EUR 2,590, set at acceptance; no charge on the subscription route. (#6)
- **Metrics (home page, 2026-10-15):** 2025 Journal Impact Factor 2.2, 5-year 2.9, median submission to first decision 32 days. Print ISSN 0895-5646, electronic ISSN 1573-0476. (#1)

## Unverified / volatile items

- The full guidelines text dates from October 2025; only the length limit, fee and contact address were seen in the current rendering. Re-open the live page before submitting.
- Sibling boundary (Experimental Economics, Journal of Economic Behavior and Organization, Games and Economic Behavior, Management Science): inferred from journal scope and local repository taxonomy.
- Exemplar articles in `exemplars/library.md` were compared with the DOI records Springer deposits with Crossref (2026-12-28). Treat any new one the same way.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Risk and Uncertainty",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 40, "source": "https://link.springer.com/journal/11166/submission-guidelines", "note": "counts notes, references, tables and legends; manuscripts longer than 50 pages are rejected without review"},
    "page_limit_includes_references": {"value": true, "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "submission_fee": {"value": "none", "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "review_mode": {"value": "single-blind", "source": "https://link.springer.com/journal/11166/ethics-and-disclosures", "note": "'single-anonymous': referees see the authors; archive snapshot of 2025-10-07"},
    "abstract_words_max": {"value": 250, "source": "https://link.springer.com/journal/11166/submission-guidelines", "note": "range is 150 to 250 words"},
    "keywords_required": {"value": true, "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "keywords_min": {"value": 4, "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "keywords_max": {"value": 6, "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "jel_codes_required": {"value": true, "source": "https://link.springer.com/journal/11166/submission-guidelines", "note": "'an appropriate number of JEL codes should be provided'"},
    "required_statements": {"value": ["conflict_of_interest", "data_availability"], "source": "https://link.springer.com/journal/11166/submission-guidelines", "note": "Competing Interests under the heading 'Statements and Declarations' (submissions without it are returned) and a data availability statement"},
    "separate_upload_statements": {"value": ["author_contributions", "conflict_of_interest"], "source": "https://link.springer.com/journal/11166/submission-guidelines", "note": "entered in the submission interface; competing interests go in both places"},
    "conditional_statements": {"value": ["funding", "ethics_approval", "informed_consent", "ai_use_disclosure"], "source": "https://link.springer.com/journal/11166/submission-guidelines", "note": "funding information in the Declarations section (sample wording also covers 'no funding'); ethics approval and consent for human participants; LLM use documented in Methods, copy editing exempt"},
    "significance_stars": {"value": "allowed", "source": "https://link.springer.com/journal/11166/submission-guidelines", "note": "table notes may use asterisks for significance values"},
    "reference_style": {"value": "APA 7, author-year, alphabetical list", "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "file_format": {"value": "Word; LaTeX accepted for manuscripts with mathematical content; complete editable source files required or the paper is not reviewed", "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "template": {"value": "Springer Nature LaTeX template (recommended for LaTeX)", "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "data_code_policy": {"value": "data availability statement mandatory for original research; repository deposit strongly encouraged", "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "llm_policy": {"value": "LLMs cannot be authors; document use in Methods; AI-assisted copy editing exempt", "source": "https://link.springer.com/journal/11166/submission-guidelines"},
    "portal": {"value": "Springer Nature submission system (https://submission.springernature.com/new-submission/11166/3)", "source": "https://link.springer.com/journal/11166"},
    "apc": {"value": "optional open access: GBP 2,290 / USD 3,190 / EUR 2,590, set at acceptance; no charge on the subscription route", "source": "https://link.springer.com/journal/11166/how-to-publish-with-us", "note": "read through a search-engine rendering on 2026-12-27"}
  }
}
```
