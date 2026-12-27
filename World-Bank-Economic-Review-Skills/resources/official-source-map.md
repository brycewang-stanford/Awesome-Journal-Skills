# The World Bank Economic Review Official Source Map

Primary source map for facts used in the WBER skill pack, **re-verified 2026-12-27**. Re-check editors, limits, portal forms and policies before relying on them.

**How the sources were read (2026-12-27).** academic.oup.com and the ScholarOne portal answer automated requests with HTTP 403 (a bot-check page). The Author Guidelines were read in full from an Internet Archive snapshot dated **2025-09-16**, then compared with **search-engine renderings of the current official page** (searches restricted to academic.oup.com). The current page has changed since the snapshot: it adds a Short Paper format, a reference style and an alt-text requirement. Facts seen only in one of the two are marked below.

## Official pages

| Page | Read as | Used for |
|------|---------|----------|
| https://academic.oup.com/wber/pages/Author_Guidelines | Archive snapshot 2025-09-16 (https://web.archive.org/web/20250916025518/https://academic.oup.com/wber/pages/author_guidelines) and search renderings 2026-12-27 | review, length, tracks, data, JEL, funding, working papers |
| https://academic.oup.com/wber/pages/Editorial_Board | Archive snapshot 2025-04-21 and search rendering 2026-12-27 (same roster) | editor and co-editors |
| https://academic.oup.com/wber | Archive snapshot 2026-12-01 | Editor; vol. 40, issue 4 (November 2026); quarterly |
| https://mc.manuscriptcentral.com/wber | not readable (HTTP 403); address confirmed from the guidelines | portal |

The pack previously cited `pages/General_Instructions`; the archive holds no such WBER page, and the journal menu links `pages/Author_Guidelines`.

## Facts used in the skills

| Fact area | What the official pages say |
|-----------|-----------------------------|
| Scope | Development economics: theoretical and empirical research on the forces that promote or impede development in low- and middle-income countries. World Bank policy "plays no role in the selection of articles" |
| Publisher | Oxford University Press for the World Bank; four issues a year |
| Editor | **Eric Edmonds** (Dartmouth College) |
| Co-editors | Manuela Angelucci, Susan Godlonton, Remi Jedwab, Leora Klapper, Gianmarco León-Ciliotta, Norman Loayza, David J. McKenzie, Bob Rijkers, Alessandro Tarozzi, Roy van der Weide |
| Portal | ScholarOne, https://mc.manuscriptcentral.com/wber; PDF |
| Review | **Single-anonymized**: only referees are anonymous; author names and affiliations go on the title page. At least two referees, from the World Bank and/or outside |
| Length, standard article | "should not exceed **40 pages** in total length", 12-point, double-spaced, one-inch margins, **including** tables, figures, references, footnotes and appendices. A supplementary online appendix is encouraged for additional material, as a separate file |
| Short Paper (rendering only) | main text under **7,000** words excluding abstract, references, tables and figures; abstract maximum **150** words; up to **5** exhibits; self-contained; article type "Short Paper"; first-round decision aimed for within 6 weeks |
| Revisionless review (snapshot only) | authors may choose a route where the decision is accept or reject with no revision; "only appropriate for senior, experienced researchers". Not returned by today's searches, so confirm it in the portal |
| Data | Public release of data and code, where ethically possible, is a **condition of publication**. If impossible, say so **in a cover letter on submission** |
| Data Availability Statement | Required for published articles, in the **endmatter under the heading "Data availability"**, linking to the data or giving an identifier where possible |
| JEL codes | "Authors should provide the relevant JEL codes upon submission" |
| Funding | Sources named, or stated as none, during submission; separate "Funding" section before the Acknowledgements beginning "This work was supported by" |
| Figures | Alt text for all figures in the main article, in the main manuscript file under the figure caption, preceded by "Alt text:" (rendering; the 2025 snapshot only recommends it); colour online free, 300 dpi |
| References | Chicago Manual of Style, author-date, 18th edition (search renderings of this page only, not in the 2025 snapshot; an independent second check on 2026-12-27 returned the same rule, and the sister World Bank Research Observer uses the same style) |
| Working papers | Allowed if posted before acceptance; the working-paper version should not be updated after acceptance |
| Timing | Decision to referee generally within one to two weeks; first round at most 3 months; revisions due within **six months** |

## Corrections made on 2026-12-27

- **Editors:** Eric Edmonds **and Nina Pavcnik** -> **Eric Edmonds** alone. The board page's introductory paragraph still mentions Pavcnik as continuing, but its "Editors" list and the December 2026 home page name only Edmonds. Emanuela Galasso is likewise in that old paragraph but not in the current co-editor list.
- **Data Availability Statement location:** "title page / author-affiliation footnote, with a persistent DOI link" -> endmatter, heading "Data availability", link or identifier where possible.
- **"No significance asterisks"** was presented as a WBER format rule; the guidelines have no such rule. It is now labelled as craft advice.
- The claim that WBER is the only development field journal that routinely releases data and code was removed: no official page supports it.

## Unverified / volatile items

- **Abstract limit for standard articles, keyword rule, submission fee, author AI-use disclosure rule:** none appears in the guidelines read. That is absence from the text, not a statement that none exists.
- **Open-access charge:** 待核实. Listed on a separate OUP page that could not be read.
- Sibling boundaries (Journal of Development Economics, World Development, EDCC, AEJ: Applied) are inferred from scope.
- Exemplar articles must be verified in the official archive or DOI page before being cited as real examples.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "The World Bank Economic Review",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 40, "source": "https://academic.oup.com/wber/pages/Author_Guidelines", "note": "standard full article: 40 pages TOTAL including tables, figures, references, footnotes and appendices (12-point, double-spaced, 1-inch margins); a separate online appendix is outside the cap. Short Papers instead: main text under 7,000 words, up to 5 exhibits"},
    "page_limit_includes_references": {"value": true, "source": "https://academic.oup.com/wber/pages/Author_Guidelines", "note": "references, footnotes, tables, figures and appendices all count"},
    "review_mode": {"value": "single-blind", "source": "https://academic.oup.com/wber/pages/Author_Guidelines", "note": "only referees are anonymous; author names and affiliations go on the title page - do not blind the manuscript"},
    "jel_codes_required": {"value": true, "source": "https://academic.oup.com/wber/pages/Author_Guidelines", "note": "'Authors should provide the relevant JEL codes upon submission'"},
    "separate_upload_statements": {"value": ["funding"], "source": "https://academic.oup.com/wber/pages/Author_Guidelines", "note": "funding sources named, or stated as none, during submission; the article also carries a 'Funding' section before the Acknowledgements"},
    "conditional_statements": {"value": ["data_availability"], "source": "https://academic.oup.com/wber/pages/Author_Guidelines", "note": "required for published articles, in the endmatter under 'Data availability'; the guidelines do not say it must be present at first submission. If data cannot be released, say so in the cover letter at submission"},
    "data_code_policy": {"value": "public release of data and code, where ethically possible, is a condition of publication; exceptions noted in the cover letter on submission", "source": "https://academic.oup.com/wber/pages/Author_Guidelines"},
    "portal": {"value": "ScholarOne (https://mc.manuscriptcentral.com/wber)", "source": "https://academic.oup.com/wber/pages/Author_Guidelines"},
    "file_format": {"value": "PDF, 12-point, double-spaced, 1-inch margins; alt text under each figure caption", "source": "https://academic.oup.com/wber/pages/Author_Guidelines"},
    "reference_style": {"value": "Chicago Manual of Style, author-date, 18th edition", "source": "https://academic.oup.com/wber/pages/Author_Guidelines", "note": "read only in a search-engine rendering of the current page on 2026-12-27; confirm before final formatting"},
    "supplement_policy": {"value": "supplementary online appendix encouraged, as a separate file; posted as submitted without copyediting", "source": "https://academic.oup.com/wber/pages/Author_Guidelines"},
    "preprint_policy": {"value": "working papers allowed if posted before acceptance; do not update the working-paper version after acceptance", "source": "https://academic.oup.com/wber/pages/Author_Guidelines"},
    "abstract_words_max": {"value": null, "note": "no limit stated for a standard article; Short Papers have a 150-word maximum"},
    "keywords_required": {"value": null, "note": "not stated in the guidelines read"},
    "submission_fee": {"value": null, "note": "not stated in the guidelines read; no fee is mentioned"},
    "llm_policy": {"value": null, "note": "no author AI-use rule found in the guidelines read"},
    "apc": {"value": null, "note": "not checked: the guidelines refer to a separate OUP charges page that could not be read on 2026-12-27 (blocked live and in the archive)"}
  }
}
```
