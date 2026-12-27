# INFORMS Journal on Computing Official Source Map

Primary source map for facts used in the IJOC skill pack. **Access date: 2026-12-27** (**re-verified 2026-12-27** from archived copies and search renderings of the official pages, as listed below). Re-check editor names, fees, exact length limits, portal forms, data policies, and style details before relying on them. Items not confirmed from an official page are marked **待核实** in the skills.

## How the pages were read

`pubsonline.informs.org` answers automated requests with a bot check (HTTP 403), so no live page was read directly on 2026-12-27. The rules below come from **Wayback Machine snapshots** of the official pages. Where no usable snapshot existed, a **search-engine rendering** of the official page was used, and that is stated. The GitHub sites were read directly. A change made after a snapshot date would not show here, so confirm the length policy on the live page before submitting.

| Official page | How read on 2026-12-27 |
|---|---|
| https://pubsonline.informs.org/page/ijoc/submission-guidelines | Wayback snapshot of 2026-02-26; the format, page limit and appendix rule also matched the 2026-12-27 search rendering |
| https://pubsonline.informs.org/page/ijoc/editorial-statement | Wayback snapshot of 2026-03-04 (areas and area editors) |
| https://pubsonline.informs.org/page/ijoc/softwarepolicy | Wayback snapshot of 2025-06-05 |
| https://pubsonline.informs.org/page/ijoc/datapolicy | Wayback snapshot of 2025-06-05 |
| https://pubsonline.informs.org/page/ijoc/editorial-board | Search rendering (Editor-in-Chief) |
| https://pubsonline.informs.org/doi/pdf/10.1287/ijoc.2026.eb.v3801 | Search rendering (January-February 2026 masthead) |
| https://connect.informs.org/discussion/announcement-of-new-eic-for-informs-journal-on-computing-effective-january-1-2026 | Search rendering (HTTP 503 on direct fetch) |
| https://pubsonline.informs.org/doi/10.1287/ijoc.2025.ed.v37.n1.2 | Search rendering (editor's note: desk-reject share, associate editor not named, planned move to double-blind review in 2026) |
| https://pubsonline.informs.org/page/ijoc/guidelines-for-ethical-behavior-in-publishing | Search rendering (double-anonymous review from 2026-01-01); the only archived copy found is from 2022 |
| https://pubsonline.informs.org/authorportal/peer-review | Search rendering (INFORMS double-anonymous policy and its dates); no archived copy found |
| https://pubsonline.informs.org/authorportal/publication-ethics | Search rendering (generative-AI rule for INFORMS authors) |
| https://informsjoc.github.io/ and https://github.com/INFORMSJoC/2019.0000 | Direct |

## Verified facts

- **Publisher and editor:** published by INFORMS. **Editor-in-Chief: Andrea Lodi** (Cornell Tech / Technion), effective 2026-01-01, per the INFORMS announcement, the editorial-board page and the January-February 2026 masthead. He followed Alice E. Smith. David L. Woodruff chaired the search committee and was Editor-in-Chief in 2013-2018; this pack earlier named him as the current editor, which was wrong. Some pages still carry the old Smith heading.
- **Areas (snapshot 2026-03-04):** nine are listed: Artificial Intelligence & Optimization; Computational Modeling & Applications; Design & Analysis of Algorithms — Continuous; Design & Analysis of Algorithms — Discrete; Heuristic Search & Approximation Algorithms; Network Optimization: Algorithms & Applications; Quantum Computing; Simulation, Stochastic Models, & Stochastic Optimization; Software Tools. The submission guidelines still say "the ten offered". Use the list shown in ScholarOne.
- **Submission:** ScholarOne (`mc.manuscriptcentral.com/ijoc`), six steps. The submitting author must give an ORCID iD. Step 3 asks for three to five keywords.
- **Length policy (as of May 2025):** papers cannot exceed **25 pages**, including the abstract, all references, tables and graphs. Up to **10 pages** of appendices are allowed on top; package them as an online supplement if longer than 2 pages. Reviewers receive both. Data, extended results and code are outside the count. Exceptions must be agreed with the area editor and explained in the cover letter.
- **Format:** single column, 1.5-spaced, 12-point font, 1-inch margins, **no footnotes**. LaTeX with `JOC-template.tex` is strongly preferred; .doc and .docx are accepted. A separate PDF of the main document is encouraged.
- **Abstract:** at most **300 words**, non-technical language, no formulas or mathematical notation; recommended order is questions and challenges, methodology and results, importance and implications.
- **References:** alphabetical at the end, author-year citations in the text.
- **Cover letter: required** for new submissions. It says why IJOC is appropriate (ideally listing related IJOC papers) and why the chosen area fits. Reviewers do not see it. It must also disclose an earlier proceedings version.
- **Review mode: official pages conflict (待核实).** The submission guidelines (snapshot 2026-02-26) say reviews are single-blind and ask for all author names and institutions on the title page. The IJOC ethics page says the journal uses double-anonymous review **effective January 1, 2026**, and the INFORMS peer-review page gives the same date for IJOC, tied to the change of Editor-in-Chief; a 2025 editor's note also announced the move. The INFORMS page asks authors to take identifying material out of the anonymous manuscript, including acknowledgements, headers and footers, revealing self-citations and file metadata, and does not restrict preprints. Prepare an anonymized main document and a separate title page, and follow what the live page or ScholarOne asks for.
- **Review timing and editors:** referee reports come back within two months on average, per the guidelines. A 2025 editor's note says the area editor desk-rejects about 40% of papers and that authors are not told who the associate editor is.
- **After rejection:** a rejected paper may not be submitted again without express written permission from the area editor or the Editor-in-Chief. Appeals are limited to significant technical errors and must be sent one to eight weeks after the final decision.
- **Statements:** conflicts of interest, funding, sole submission and ethics certifications are entered in the ScholarOne form. The guidelines do not ask for a separate statement section in the manuscript.
- **Generative AI:** the IJOC policy (August 2023) covers reviewers and editors: do not upload manuscripts or reports, and do not use generative AI to assess a paper. For authors, the INFORMS Publication Ethics page requires disclosure of generative-AI use in the acknowledgements, with the tool and its role, and bars AI tools as authors.
- **Software and data:** for papers whose primary contribution is computational experiments, releasing the software with instructions to reproduce the results is a condition of final acceptance. Papers whose contribution is mainly theorems are probably outside the policy, and exceptions can be made. Proprietary data can be replaced by simulated data. Deposits live in the IJOC GitHub organization and are frozen once the paper is accepted. The template repository has `README.md`, `LICENSE` and `AUTHORS` plus `src/`, `data/`, `scripts/`, `results/` and `docs/`, and cites a separate code DOI ending in `.cd`.
- **Proceedings policy:** a paper extending a refereed proceedings version must extend it substantially, cite it, and upload the original, a 1-page summary of the new contributions, and a copy with identical text highlighted.
- **Open access:** the optional INFORMS Open Option costs **US$3,150**, assessed during production (search rendering of the live guidelines, 2026-12-27). The 2026-02-26 snapshot says US$3,000, so the fee went up after February 2026. Subscription publication does not require it. The absence of a submission fee was recorded on 2026-06-22 and was not re-read.
- **Final files:** requested within 14 days of the acceptance letter.

## Scope and sibling boundary

| Fact area | Source |
|-----------|--------|
| Journal scope: "expand the envelope of operations research and computing"; theory, methods, experiments, systems, applications, surveys, tutorials, software tools | Submission guidelines and editorial statement |
| Sibling boundary: Operations Research, Management Science, Manufacturing & Service Operations Management, and ACM/IEEE computing venues | Inferred from journal scope and local repository taxonomy |

## Unverified / volatile items

- **待核实:** current review mode: double-anonymous from 2026-01-01 (ethics and INFORMS peer-review pages) or single-blind (submission guidelines, snapshot 2026-02-26). On 2026-12-27 a search rendering of the live guidelines still carried the single-blind text, no later archive copy was found, and no 2026 editorial on the change turned up. If neither the live page nor ScholarOne settles it, ask the editorial office.
- The submission page was last archived in full on 2026-02-26; recheck the live page before submitting.
- Areas: the editorial statement lists nine and the guidelines say "ten offered"; both pages were read. Use the list ScholarOne shows.
- A journal-specific preprint policy: none is stated on the IJOC submission page. The INFORMS peer-review page, read from a search rendering, does not restrict preprints.
- The advice in this pack to avoid significance asterisks is a style choice; the guidelines read contain no such rule.
- Exemplar articles must be verified in the official archive or DOI page before being cited as real examples.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and
python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "INFORMS Journal on Computing",
  "verified": "2026-12-27",
  "rules": {
    "main_text_pages_max": {"value": 25, "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines", "note": "1.5-spaced, 12-point, 1-inch margins, single column; up to 10 further pages of appendices, as an online supplement if longer than 2 pages; exceptions via the area editor. Read from the 2026-02-26 snapshot"},
    "page_limit_includes_references": {"value": true, "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines", "note": "abstract, references, tables and graphs all count; appendices have their own allowance"},
    "abstract_words_max": {"value": 300, "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines", "note": "non-technical language, no formulas or mathematical notation"},
    "abstract_format": {"value": null, "note": "the guidelines recommend three aspects in order and neither require nor forbid headings"},
    "keywords_min": {"value": 3, "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines", "note": "entered in ScholarOne Step 3; three to five"},
    "keywords_max": {"value": 5, "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines"},
    "keywords_required": {"value": true, "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines", "note": "requested in ScholarOne Step 3"},
    "review_mode": {"value": null, "note": "official pages conflict: double-anonymous effective 2026-01-01 on the IJOC ethics and INFORMS peer-review pages, single-blind on the submission guidelines (snapshot 2026-02-26); confirm before uploading"},
    "cover_letter": {"value": "required", "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines", "note": "why IJOC, why the chosen area; proceedings version and length exceptions if any"},
    "template": {"value": "JOC-template.tex (LaTeX strongly preferred; Word accepted)", "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines"},
    "file_format": {"value": "separate PDF of the main document encouraged; LaTeX or .doc/.docx source", "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines"},
    "reference_style": {"value": "INFORMS author-year; list alphabetical by author", "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines"},
    "portal": {"value": "ScholarOne (mc.manuscriptcentral.com/ijoc)", "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines"},
    "separate_upload_statements": {"value": ["conflict_of_interest", "funding"], "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines", "note": "entered in the ScholarOne form with the ethics certifications"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://pubsonline.informs.org/authorportal/publication-ethics", "note": "INFORMS-wide author rule: disclose generative-AI use in the acknowledgements; read from a search rendering"},
    "llm_policy": {"value": "AI tools cannot be authors; generative-AI use disclosed in the acknowledgements with tool and role; reviewers may not use it on manuscripts", "source": "https://pubsonline.informs.org/authorportal/publication-ethics"},
    "data_code_policy": {"value": "software release via the IJOC GitHub organization is a condition of final acceptance when computational experiments are the primary contribution; exceptions possible", "source": "https://pubsonline.informs.org/page/ijoc/softwarepolicy"},
    "supplement_policy": {"value": "online supplements uploaded as separate files; appendices of up to 10 pages outside the page limit", "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines"},
    "apc": {"value": "none for subscription publication; optional INFORMS Open Option US$3,150", "source": "https://pubsonline.informs.org/page/ijoc/submission-guidelines", "note": "search rendering of the live page, 2026-12-27; the 2026-02-26 snapshot says US$3,000"},
    "required_statements": {"value": null, "note": "the submission guidelines ask for no statement section in the manuscript; disclosures go in the ScholarOne form"},
    "preprint_policy": {"value": null, "note": "not stated on the IJOC submission page (snapshot 2026-02-26); the INFORMS peer-review page does not restrict preprints"},
    "submission_fee": {"value": null, "note": "the submission page (snapshot 2026-02-26) mentions no fee; an earlier pass on 2026-06-22 recorded none"},
    "significance_stars": {"value": null, "note": "not stated in the submission guidelines"}
  }
}
```
