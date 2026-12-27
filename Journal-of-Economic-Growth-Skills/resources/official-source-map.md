# JEG Official Source Map

Primary source map for Journal of Economic Growth (JEG)-specific facts encoded
in this pack. **Re-verified 2026-12-27.**

Live pages on link.springer.com answered every request on 2026-12-27 with a Springer Nature "HTTP 503 Service Unavailable" page (tried twice, not worked around), so the sources below are **Internet Archive snapshots**, read on 2026-12-27, plus a **search-engine rendering** of the current pages the same day where stated.

## Official journal pages

| # | URL | What it verifies | How it was read |
|---|---|---|---|
| 1 | https://link.springer.com/journal/10887 | Hybrid model; overview; citation form; Editor-in-Chief; metrics; ISSNs; submission link | archive snapshot of 2026-08-09 |
| 2 | https://link.springer.com/journal/10887/submission-guidelines | Abstract, keywords, JEL codes, title page, files, declarations, references, data statement, LLM rule | archive snapshot of 2026-06-08 |
| 2b | https://www.springer.com/journal/10887/submission-guidelines | Same guidelines, plus the USD 100 submission-fee sentence | archive snapshot of 2025-12-19; search rendering on 2026-12-27 |
| 3 | https://link.springer.com/journal/10887/how-to-publish-with-us | Hybrid publishing model; APC; subscription route with no APC | search rendering on 2026-12-27 (two queries); no archive copy exists |
| 4 | https://link.springer.com/journal/10887/editorial-board | Editor-in-Chief and associate editors | archive snapshot of 2025-11-18 |
| 5 | https://link.springer.com/journal/10887/aims-and-scope | Topics; role of the editorial board in refereeing | archive snapshot of 2025-11-02 |
| 6 | https://link.springer.com/journal/10887/ethics-and-disclosures | Would state the peer-review model | **not readable**: live page HTTP 503, archive copy missing |
| 7 | https://www.springernature.com/gp/authors/research-data-policy | Springer Nature research data policy | not re-read; last read 2026-06-21 |

## Verified facts encoded in the pack

- **Publisher / identity:** Springer Science+Business Media, LLC, part of Springer Nature; officially cited as *J Econ Growth*; print ISSN 1381-4338 and electronic ISSN 1573-7020. (#1)
- **Editor-in-Chief:** Oded Galor (Brown University and Hebrew University). (#1, #4)
- **Scope:** economic growth and comparative economic development across the contemporary period and human history; income distribution, demographic transition, human capital formation, technological change, structural transformation, and deeply rooted geographic, cultural, institutional and human characteristics. The aims page adds theory and empirics of dynamic macroeconomics. (#1, #5)
- **Transfer boundary:** population-economics submissions judged not suitable for JEG may be transferred, with referee reports, to *Journal of Population Economics*. (#1)
- **Submission system:** Springer Nature's own system (https://submission.nature.com/new-submission/10887/3), linked from the journal home. (#1)
- **Submission fee: unresolved.** The guidelines archived on 2025-12-19 say: "Journal of Economic Growth requires a non-refundable submission fee of $100, regardless of whether the paper was reviewed internally, by the editorial board, or by external referees." The version archived on 2026-06-08 is otherwise the same text without that sentence. A search rendering of #2b still shows a USD 100 fee. No page says the fee was abolished. **Correction:** earlier versions of this pack told authors there was no submission fee; no official page says that. (#2, #2b)
- **Abstract:** 150 to 250 words, no undefined abbreviations or unspecified references. **Keywords:** 4 to 6. **JEL codes:** an appropriate number should be provided. (#2)
- **File formats:** LaTeX preferred, with the Springer Nature template recommended; submit the source (style files and figures included) and a compiled PDF. Word accepted. Without a complete set of editable source files the article is not considered for review. (#2)
- **Title page:** title, author names and affiliations, corresponding author's e-mail, ORCID if available, acknowledgments. (#2)
- **Declarations:** a "Statements and Declarations" section with Competing Interests; submissions without the relevant declarations are returned as incomplete. Funding, ethics approval and consent are added there where they apply. Author contributions and competing interests must **also** be entered in the submission interface, and only that version is published. (#2)
- **Data availability:** all original research must include a data availability statement; deposit in a public repository is strongly encouraged, not required. (#2)
- **References:** author-year citations, alphabetical list, APA 7. Table notes may use asterisks for significance values. (#2)
- **AI:** LLMs cannot be authors; document LLM use in the Methods section (or a suitable alternative); AI-assisted copy editing need not be declared. (#2)
- **Open access:** hybrid; APC **GBP 3,090 / USD 4,590 / EUR 3,590**, set at acceptance; no charge on the subscription route. **Correction:** this map carried GBP 2,890 / USD 4,290 / EUR 3,390 from two third-party indexes; the rendering of the official page gives the higher figures. (#3)
- **Refereeing:** members of the editorial board are actively involved in the refereeing of each paper. (#5)
- **Metrics (home page, 2026-08-09):** 2025 Journal Impact Factor 3.5, 5-year 3.6, median submission to first decision 13 days, 320.1k downloads in 2025. (#1)

## Bounded live-check rules

- Do not encode a peer-review blinding model for JEG: the guidelines do not state one, and the ethics page that would could not be read on 2026-12-27.
- Do not encode a dedicated JEG replication archive or data editor: the guidelines state only the Springer Nature data policy.
- Do not encode a manuscript word or page ceiling: the guidelines publish none.
- Treat the submission fee, APC, metrics and roster as volatile; re-open the official pages before quoting them.
- Founding year and publication frequency are general background unless confirmed from an official source.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Journal of Economic Growth",
  "verified": "2026-12-27",
  "rules": {
    "abstract_words_max": {"value": 250, "source": "https://link.springer.com/journal/10887/submission-guidelines", "note": "range is 150 to 250 words"},
    "keywords_required": {"value": true, "source": "https://link.springer.com/journal/10887/submission-guidelines"},
    "keywords_min": {"value": 4, "source": "https://link.springer.com/journal/10887/submission-guidelines"},
    "keywords_max": {"value": 6, "source": "https://link.springer.com/journal/10887/submission-guidelines"},
    "jel_codes_required": {"value": true, "source": "https://link.springer.com/journal/10887/submission-guidelines", "note": "'an appropriate number of JEL codes should be provided'"},
    "required_statements": {"value": ["conflict_of_interest", "data_availability"], "source": "https://link.springer.com/journal/10887/submission-guidelines", "note": "Competing Interests under the heading 'Statements and Declarations' (submissions without it are returned) and a data availability statement"},
    "separate_upload_statements": {"value": ["author_contributions", "conflict_of_interest"], "source": "https://link.springer.com/journal/10887/submission-guidelines", "note": "entered in the submission interface; competing interests go in both places"},
    "conditional_statements": {"value": ["funding", "ethics_approval", "informed_consent", "ai_use_disclosure"], "source": "https://link.springer.com/journal/10887/submission-guidelines", "note": "funding information in the Declarations section (sample wording also covers 'no funding'); ethics approval and consent for human participants; LLM use documented in Methods, copy editing exempt"},
    "significance_stars": {"value": "allowed", "source": "https://link.springer.com/journal/10887/submission-guidelines", "note": "table notes may use asterisks for significance values"},
    "reference_style": {"value": "APA 7, author-year, alphabetical list", "source": "https://link.springer.com/journal/10887/submission-guidelines"},
    "file_format": {"value": "LaTeX preferred (source plus compiled PDF), Word accepted; complete editable source files required or the paper is not reviewed", "source": "https://link.springer.com/journal/10887/submission-guidelines"},
    "template": {"value": "Springer Nature LaTeX template (recommended)", "source": "https://link.springer.com/journal/10887/submission-guidelines"},
    "data_code_policy": {"value": "data availability statement mandatory for original research; repository deposit strongly encouraged", "source": "https://link.springer.com/journal/10887/submission-guidelines"},
    "llm_policy": {"value": "LLMs cannot be authors; document use in Methods; AI-assisted copy editing exempt", "source": "https://link.springer.com/journal/10887/submission-guidelines"},
    "portal": {"value": "Springer Nature submission system (https://submission.nature.com/new-submission/10887/3)", "source": "https://link.springer.com/journal/10887"},
    "apc": {"value": "optional open access: GBP 3,090 / USD 4,590 / EUR 3,590, set at acceptance; no charge on the subscription route", "source": "https://link.springer.com/journal/10887/how-to-publish-with-us", "note": "read through a search-engine rendering on 2026-12-27"},
    "submission_fee": {"value": null, "note": "sources conflict: a non-refundable USD 100 fee is stated in the guidelines archived 2025-12-19 and missing from the version archived 2026-06-08; check the submission form"},
    "review_mode": {"value": null, "note": "could not be checked: the journal's ethics page, where Springer states the model, was unreadable on 2026-12-27; the guidelines do not state it"},
    "main_text_pages_max": {"value": null, "note": "no page limit stated in the guidelines (snapshot 2026-06-08)"},
    "total_words_max": {"value": null, "note": "no word limit stated in the guidelines (snapshot 2026-06-08)"}
  }
}
```
