# Experimental Economics Official Source Map

Primary source map for facts used in the Experimental Economics skill pack. **Re-verified 2026-12-27.** Re-check editor names, charges, portal forms and policies before relying on them. Items not confirmed from an official page are marked **待核实** in the skills.

**Publisher:** since January 2025 (Vol. 28) the journal is published by **Cambridge University Press** on behalf of its owner, the **Economic Science Association (ESA)**. The former Springer site (journal 10683) was found archived and closed to submissions on 2026-06-22 (not re-read since); do not use its guidelines.

## Official pages

All Cambridge pages below were opened directly on 2026-12-27 (plain HTTP request, full text returned).

| URL | What it verifies |
|---|---|
| https://www.cambridge.org/core/journals/experimental-economics | Journal home; aims; five editors; "Submit manuscript" link to Editorial Manager |
| https://www.cambridge.org/core/journals/experimental-economics/information/about-this-journal | Scope, no-deception and incentive conditions, instructions at submission, approval by two editors, ownership |
| https://www.cambridge.org/core/journals/experimental-economics/information/about-this-journal/editorial-board | Editors, Data Editor, advisory editors |
| https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions | Article types (opened directly 2026-12-28) |
| https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials | Abstract, keywords, title page, declarations, file formats, references, preprints, AI policy |
| https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/submitting-your-materials | Editorial Manager; ORCID requirement |
| https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/fees-and-pricing | Article processing charge |
| https://www.cambridge.org/core/journals/experimental-economics/information/journal-policies/open-access-options | Licences, waivers and funding routes |
| https://www.cambridge.org/core/journals/experimental-economics/information/peer-review-information/review-process | Review model |
| https://www.cambridge.org/core/journals/experimental-economics/information/journal-policies/research-transparency | Replication package |
| https://www.cambridge.org/core/journals/experimental-economics/information/journal-policies/publishing-ethics | Authorship, review model, competing interests, appeals |
| https://economicscience.github.io/replication/ | ESA page on its Data and Replication Policy (opened directly 2026-12-27; the main economicscience.org site refused an automated request with HTTP 406) |

## Verified facts (2026-12-27)

- **Scope:** laboratory and field experiments in any area of economics and related fields (accounting, finance, political science, psychology of decision making); theory and econometrics motivated by experimental data; methodology papers; replications of controversial findings.
- **Article types** (author-instructions page, read 2026-12-28): Original Paper, Registered Report, Special Issue Submission, Experimental Tools.
- **Entry conditions:** "we only consider studies that do not employ deception of participants and in which participants are incentivized."
- **Instructions:** authors must submit the instructions participants received **at the time of submission**. Separate data appendices are expected and are attached to the article on publication.
- **Editors:** David Huffman (Cornell), Friederike Mengel (Essex), Andreas Ortmann (UNSW), **Victoria Prowse (Purdue)**, Arno Riedl (Maastricht). **Data Editor:** Steven Tucker (Waikato). Marta Serra-Garcia, listed on 2026-06-22, no longer appears; Jordi Brandts, Timothy Cason, David Cooper, Lata Gangadharan and Charles Noussair are advisory editors, not editors.
- **Review model:** **single-anonymized**: "The author does not know the identity of the reviewers, but the reviewers know the identity of the author." The publishing-ethics page says the same and adds that the journal usually requires at least two independent reviewers. Accepted manuscripts need the approval of two editors.
- **Portal:** Editorial Manager (https://www.editorialmanager.com/eec/default.aspx); the corresponding author must provide an ORCID iD. Enquiries: experimentaleconomics@cambridge.org.
- **Abstract:** 150 to 250 words, no undefined abbreviations or unspecified references. **Keywords:** 4 to 6.
- **Title page:** title, authors, affiliations, corresponding author's e-mail, ORCID iDs if available, acknowledgments with funder names in full.
- **Declarations:** a section headed "Statements and Declarations"; submissions without the relevant declarations are returned as incomplete. The page announces "the following statements" but lists none.
- **Files:** LaTeX, PDF or Word; all relevant editable source files at every submission and revision; appendices as a separate file; decimal headings, at most three levels; footnotes, not endnotes. Table notes may use asterisks for significance values.
- **References:** author-year in the text, APA 7 reference list, DOIs as full links.
- **Replication package:** if the paper reports an experiment, a package is requested **before acceptance** for evaluation by the Data Editor: original instructions (with English translation), subject eligibility and selection, programs, configuration files and scripts, raw data as ASCII or text, readme. Since 2021 the ESA Data and Replication Policy requires authors published in its journals to publish such material in a trusted online repository.
- **AI:** cannot be an author. Use that generates text or images (translation included) or analyses data must be declared, with tool, version, dates and a description; minimal non-generative use (spelling, brief phrases, formatting) is exempt.
- **Preprints:** posting on a personal website, institutional repository or preprint archive is not prior publication.
- **Open access:** fully open access; authors may choose any of the six Creative Commons licences (the earlier entry in this map said CC BY only).
- **APC: the fees page gives two sets of figures (read again 2026-12-28, unchanged).** Its rate table lists **USD 3,655 / GBP 2,610**, member rate **USD 2,925 / GBP 2,090** (additional taxes may apply); a sentence below the table says USD 3,450 for ESA non-members and USD 2,760 for ESA members. The page does not say which is current, so budget for the higher table figures and confirm with Cambridge. The APC is covered by institutional agreements, the Cambridge Open Equity Initiative or Research4Life where they apply, and waived in full for authors with no dedicated APC funding.

## Looked for and not stated

- No page, word or exhibit limit, no JEL-code requirement, no general cover-letter rule and no submission fee appears on the pages above. (The publishing-ethics page does ask authors to tell the editor in the cover letter if the manuscript draws on a thesis.) The fees page covers only the APC. If the submission form shows something else, the form governs.

## Unverified / volatile items

- Sibling boundary (JEBO, Games and Economic Behavior, Management Science, Journal of Risk and Uncertainty): inferred from journal scope and local repository taxonomy.
- Exemplar articles in `exemplars/library.md` were compared with the DOI records Cambridge deposits with Crossref (2026-12-28). Treat any new one the same way.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Experimental Economics",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "single-blind", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/peer-review-information/review-process", "note": "'single-anonymized': reviewers know the authors; keep names on the title page"},
    "abstract_words_max": {"value": 250, "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials", "note": "range is 150 to 250 words; no undefined abbreviations or unspecified references"},
    "keywords_required": {"value": true, "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials"},
    "keywords_min": {"value": 4, "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials"},
    "keywords_max": {"value": 6, "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials"},
    "required_statements": {"value": null, "note": "a 'Statements and Declarations' section is required and incomplete submissions are returned, but the page (read 2026-12-27) does not list which statements; cover competing interests, funding and ethics approval/consent"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials", "note": "if AI generated text or images (including translation) or analysed data: acknowledgments or footnote for text, methods for analysis, caption for images; basic language checks exempt"},
    "significance_stars": {"value": "allowed", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials", "note": "table notes may use asterisks for significance values"},
    "reference_style": {"value": "APA 7, author-year; DOIs as full links", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials"},
    "file_format": {"value": "LaTeX, PDF or Word, with all editable source files at every submission; appendices in a separate file; footnotes not endnotes", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials"},
    "supplement_policy": {"value": "participant instructions required at submission; appendices uploaded separately and published as supplementary material", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/about-this-journal"},
    "data_code_policy": {"value": "replication package (instructions, eligibility rules, programs, raw data as text, readme) before acceptance, evaluated by the Data Editor", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/journal-policies/research-transparency"},
    "portal": {"value": "Editorial Manager (https://www.editorialmanager.com/eec/default.aspx); ORCID iD required for the corresponding author", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/submitting-your-materials"},
    "apc": {"value": "fully open access; rate table: USD 3,655 / GBP 2,610, ESA member rate USD 2,925 / GBP 2,090, after acceptance; institutional agreements and waivers available", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/fees-and-pricing", "note": "the same page also has a sentence giving USD 3,450 (non-members) and USD 2,760 (members); confirm the current figure"},
    "preprint_policy": {"value": "allowed; not treated as prior publication", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials"},
    "llm_policy": {"value": "AI cannot be an author; declare generative use (text, images, translation) and use in data analysis with tool, version, dates and purpose", "source": "https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials"},
    "submission_fee": {"value": null, "note": "not stated on the official pages read 2026-12-27; the fees page lists only the APC"},
    "main_text_pages_max": {"value": null, "note": "no page limit stated on the official pages read 2026-12-27"},
    "total_words_max": {"value": null, "note": "no word limit stated on the official pages read 2026-12-27"},
    "jel_codes_required": {"value": null, "note": "the official pages read 2026-12-27 do not mention JEL codes"},
    "cover_letter": {"value": null, "note": "no general cover-letter rule stated on the official pages read 2026-12-27; a manuscript drawing on a thesis should say so in the cover letter"}
  }
}
```
