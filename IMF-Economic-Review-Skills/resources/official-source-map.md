# IMF Economic Review Official Source Map

Primary source map for facts used in the IMFER skill pack. **Re-verified 2026-12-27.** Re-check editor names, limits, portal forms and policies before relying on them. Facts the journal does not state are listed under "Looked for and not stated".

Live pages on link.springer.com answered every request on 2026-12-27 with a Springer Nature "HTTP 503 Service Unavailable" page (tried twice, not worked around), so the sources below are **Internet Archive snapshots**, read on 2026-12-27, plus a **search-engine rendering** of the current pages the same day where stated.

## Official pages

| # | URL | What it verifies | How it was read |
|---|---|---|---|
| 1 | https://link.springer.com/journal/41308 | Publishing model; overview; Editor-in-Chief; metrics; ISSNs; submission link | archive snapshot of 2026-03-13 |
| 2 | https://link.springer.com/journal/41308/submission-guidelines | Files, blinding, biographies, style, references, data policy, submission fee, self-archiving | archive snapshot of 2025-12-07; double-blind rule, data statement at submission and "does not charge" confirmed in search renderings on 2026-12-27 |
| 3 | https://link.springer.com/journal/41308/ethics-and-disclosures | Peer-review model | archive snapshot of 2025-12-04 |
| 4 | https://link.springer.com/journal/41308/editorial-board | Editor-in-Chief, co-editor, associate editors | archive snapshot of 2025-12-05; both names confirmed in a search rendering on 2026-12-27 |
| 5 | https://link.springer.com/journal/41308/aims-and-scope | Scope | archive snapshot of 2025-12-04 |

The journal's pages moved from palgrave.com to Springer Nature Link; older palgrave.com copies carry an earlier wording of the data policy.

## Verified facts (2026-12-27)

- **Identity:** official research journal of the International Monetary Fund, published by Palgrave Macmillan / Springer Nature. Open-economy macroeconomics, "rigorous analysis with an empirical orientation"; work drawing on finance, trade, political economy, labor, economic history or development is welcome. Open to outside submissions. (#1, #2, #5)
- **Editor-in-Chief:** Jesús Fernández-Villaverde (University of Pennsylvania). **Co-Editor:** Emine Boz (International Monetary Fund). Listings naming Gourinchas and Kose, or Linda Tesar, are out of date. (#1, #4)
- **Review model:** double-anonymous. The main file and any table or figure files must not contain anything that identifies the authors; main files with author details are returned for correction. (#2, #3)
- **Portal:** Editorial Manager (https://www.editorialmanager.com/imfe/Default.aspx). Enquiries: IMF_ER@imf.org. (#1, #2)
- **Submission fee:** "This journal does not charge for the submission of manuscripts to the journal." (#2)
- **Open access:** the home page gives the publishing model as "Subscription" and lists no open-access charge. Authors are encouraged to deposit the accepted version in a repository after the embargo. (#1, #2)
- **Author file:** full contact details and biographies in a separate file; a biography for each author of at most 80 words. (#2)
- **File route:** Word preferred. For LaTeX, upload the compiled PDF with figures included, plus a zipped folder of the source; a PDF without its LaTeX source is returned before review. The journal has no LaTeX template. (#2)
- **Exhibits:** not embedded in the text; separate files, with a call-out such as {{Table 2 here}} in the text. (On the LaTeX route the figures stay in the PDF.) (#2)
- **Style:** essentially *The Chicago Manual of Style*; American spelling; italicized abstract followed by the JEL classification numbers; author-year citations in the journal's own format, with "and others" for works with four or more authors. No disclaimers in the opening footnote. (#2)
- **Asterisks:** never in a chapter title or subtitle, table title or subhead. The guidelines do **not** ban significance asterisks in table cells; the skills recommend standard errors or confidence intervals as craft advice. (#2)
- **Data statement at submission:** "a data availability statement should be provided with the article submission; if a link to existing data or code is available, please include the link." One sentence is enough. (#2)
- **Replication package:** after acceptance and before publication, data, code and programs go into a trusted open repository (the preferred list is Harvard Dataverse, Open ICPSR, Open Science Framework and Zenodo; IMFER has no dedicated space on any of them), with a Readme in PDF; the article cites and links the deposit. The page carries two versions of the policy; one asks authors to notify the Editor of proprietary data at submission, the other at acceptance, so notify at submission. Programs are required even when the data are proprietary. (#2)
- **OSF note (2026-12-28):** the policy above still names Open Science Framework, but no new OSF projects can be created since 2026-11-16 and existing ones become read-only after 2027-02-19 (https://www.cos.io/osf-changes); use one of the other listed repositories for a new deposit.
- **Conflicts of interest:** "Upon submission, authors are asked to state any conflicts of interest around their research." The page gives no format or place; keep the statement out of the blinded main file. (#2)
- **Blinding versus house style:** the style section also says the opening footnote "must include the title and institution of each author". That cannot go in the blinded main file, so keep author details in the separate file at submission. (#2)
- **Metrics (home page, 2026-03-13):** 2024 Journal Impact Factor 2.2, 5-year 3.7, median submission to first decision 21 days. Print ISSN 2041-4161, electronic ISSN 2041-417X. (#1)

## Looked for and not stated

- The guidelines give no page, word or abstract-length limit, no keyword requirement, no cover-letter rule, no set format for the conflict-of-interest statement and no journal-specific AI rule. Springer Nature's general editorial policies apply but were not re-read for this map.

## Unverified / volatile items

- The full guidelines text dates from December 2025. The 26th Jacques Polak conference and Bogotá conference calls printed in it have expired; look for current calls on the journal's updates page.
- Sibling boundary (Journal of International Economics, JIMF, JMCB, Economic Policy): inferred from journal scope and local repository taxonomy.
- Exemplar articles: the five papers in `resources/exemplars/library.md` were looked up on 2026-12-28 in the DOI metadata Springer Nature deposits with Crossref (https://api.crossref.org/journals/2041-417X/works). Check any further paper the same way before citing it.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "IMF Economic Review",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "double-blind", "source": "https://link.springer.com/journal/41308/submission-guidelines", "note": "main file and every table or figure file free of author details; files with author details are returned"},
    "submission_fee": {"value": "none", "source": "https://link.springer.com/journal/41308/submission-guidelines"},
    "jel_codes_required": {"value": true, "source": "https://link.springer.com/journal/41308/submission-guidelines", "note": "JEL classification numbers directly after the italicized abstract"},
    "separate_upload_statements": {"value": ["data_availability", "conflict_of_interest"], "source": "https://link.springer.com/journal/41308/submission-guidelines", "note": "data statement provided with the submission, one sentence is enough; conflicts of interest are to be stated upon submission (place not specified, keep out of the blinded main file). Author contact details and biographies (at most 80 words each) also go in a separate file"},
    "reference_style": {"value": "Chicago-based author-year, IMFER's own format; 'and others' for four or more authors", "source": "https://link.springer.com/journal/41308/submission-guidelines"},
    "language": {"value": "American spelling, punctuation and syntax", "source": "https://link.springer.com/journal/41308/submission-guidelines"},
    "file_format": {"value": "Word preferred, with tables and figures as separate files; LaTeX as compiled PDF plus zipped source folder (PDF alone is returned)", "source": "https://link.springer.com/journal/41308/submission-guidelines"},
    "template": {"value": "none: the journal has no LaTeX template", "source": "https://link.springer.com/journal/41308/submission-guidelines"},
    "data_code_policy": {"value": "data availability statement at submission; data, code and PDF readme in a trusted open repository after acceptance and before publication (preferred: Harvard Dataverse, Open ICPSR, OSF, Zenodo)", "source": "https://link.springer.com/journal/41308/submission-guidelines", "note": "OSF has taken no new projects since 2026-11-16; use one of the others for a new deposit"},
    "portal": {"value": "Editorial Manager (https://www.editorialmanager.com/imfe/Default.aspx)", "source": "https://link.springer.com/journal/41308"},
    "apc": {"value": "none listed: publishing model is 'Subscription'; accepted version may be self-archived after an embargo", "source": "https://link.springer.com/journal/41308", "note": "home page snapshot of 2026-03-13"},
    "main_text_pages_max": {"value": null, "note": "no page limit stated in the guidelines (snapshot 2025-12-07)"},
    "total_words_max": {"value": null, "note": "no word limit stated in the guidelines (snapshot 2025-12-07)"},
    "abstract_words_max": {"value": null, "note": "no abstract limit stated in the guidelines (snapshot 2025-12-07)"},
    "keywords_required": {"value": null, "note": "the guidelines (snapshot 2025-12-07) do not ask for keywords"},
    "significance_stars": {"value": null, "note": "the guidelines (snapshot 2025-12-07) bar asterisks only from titles, table titles and subheads; nothing is said about significance stars in tables"},
    "llm_policy": {"value": null, "note": "no AI rule in the journal's guidelines (snapshot 2025-12-07); Springer Nature's general AI policy was not re-read"}
  }
}
```
