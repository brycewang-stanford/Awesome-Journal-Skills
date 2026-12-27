# Governance Official Source Map

Primary and authoritative sources behind the *Governance*-specific facts injected into this skill pack.
**Re-verified 2026-12-27** except where an entry gives an older date. Re-check volatile items (editors,
length, portal, open-access charge, policy wording) on the official page before a submission.

## How the sources were read on 2026-12-27

- **Wiley pages** return HTTP 403 to automated reads. Two substitutes were used:
  - **Internet Archive captures**, read in full: the author guidelines of 2025-02-15
    (https://web.archive.org/web/20250215173033/https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html)
    and the journal home of 2025-06-24
    (https://web.archive.org/web/20250624144211/https://onlinelibrary.wiley.com/journal/14680491).
  - **Search-engine rendering restricted to onlinelibrary.wiley.com** of the current author guidelines,
    editorial board and open-access pages. These give extracts, not the full page.
- Items below marked **(2025 capture)** were seen only in the archive capture.
- **Submission portal**: opened directly.
- **Wikipedia and IPSA pages** were not re-read; those entries keep their older date.

## Official journal, submission & author pages

- **https://onlinelibrary.wiley.com/journal/14680491** — journal home (2025 capture): published by Wiley in
  association with the International Political Science Association's Research Committee on the **Structure &
  Organization of Government (SOG)**; ISSN **0952-1895** (print) / **1468-0491** (online); scope = executive
  politics, public policy, administration, and the organization of the state; papers should have wider
  theoretical, comparative, or practical significance.
- **https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html** — author guidelines:
  - **Portal: Wiley Authors.** The older address submission.wiley.com/journal/gove redirects to
    https://authors.wiley.com/journal/GOVE. Only submissions started before July 15, 2021 are handled in
    Manuscript Central (ScholarOne).
  - **Double-blind**: anonymize the manuscript and supply a **separate title page** file. **At least two
    referees** review anonymously; the **co-editors** make the final decision.
  - **Length:** "Submissions should be no more than **9,000 words**, excluding citations and bibliography."
    A second sentence, in the list of criteria to meet **before submitting a revision**, does not agree with
    this in the 2025 capture: "no longer than 9,000 words, including all text, notes, references,
    appendices, figures, and tables". Current renderings read "excluding all text, notes, references, appendices, figures, and tables",
    which cannot be meant literally. Use the first
    sentence for a first submission, and confirm the basis of the count before a revision.
  - **Practitioner's Perspective**: a separate, shorter article type for practitioners, **3,000 to 5,000
    words**; contact the editors before submission. This explains the 3,000–5,000 figure that earlier
    versions of this pack treated as a conflicting third-party listing.
  - **Title** usually not more than **12 words**; **abstract of about 150 words**, which should summarize,
    not introduce. Both belong to the criteria to meet before a revision.
  - **Scope:** typically no literature reviews or bibliometric analyses; corporate governance is out of
    scope. American English spelling. Book reviews 800–1,000 words, through the Book Review Editor.
  - **Free Format initial submission** (2025 capture; the reference, title-page and double-blind text also
    appears in current renderings): an editable file with abstract, introduction,
    methods, results and conclusions; **references in any style, if consistent**; supporting information in
    separate files; an **ORCID iD** is on the "you will need" list.
  - **Title page** carries co-author details (affiliation, email) and the ethics and integrity statements,
    which "may include" funding, conflict of interest, ethics approval, patient consent, and permission to
    reproduce material. The page does not ask for a word count there.
  - **AI Use Declaration Statement** at submission if generative AI was used on any part of the submission:
    tools (names and versions), dates of use, how they were applied, how outputs were validated, and how
    privacy and compliance were maintained. A manuscript with an incomplete declaration may be returned.
    (Current renderings; not in the 2025 capture.)
  - **Preprints:** the submitted version may be self-archived at any time (2025 capture).

## Research transparency & data policy

- Author guidelines (URL above): "Although it is not a pre-publication requirement of Governance, we do
  require that you complete a **data availability statement** informing readers whether replication materials
  (data, code, etc.) are available and how to access them." A repository with a citable DOI is recommended.
  The **statement** is required; the **deposit** is not. The page does not say whether the statement goes in
  the manuscript, on the title page or in a portal field.
- An **anonymized pre-analysis plan** may be supplied as supplementary material.
- No page read describes an editorial reproduction check.

## Editors, fees, history

- **https://onlinelibrary.wiley.com/page/journal/14680491/homepage/editorialboard.html** — **Co-Editors
  Paolo Graziano** (University of Padova) and **Adam Sheingate** (Johns Hopkins University); Book Review
  Editor Clay Wescott. No term dates seen.
- **https://onlinelibrary.wiley.com/page/journal/14680491/homepage/fundedaccess.html** — optional open access
  costs **USD 3,820 / GBP 2,490 / EUR 3,210** before tax.
- **Submission fee:** none is stated on any page read.
- **https://en.wikipedia.org/wiki/Governance_(journal)** and **https://www.ipsa.org/** — founded **1988**;
  quarterly; SOG is IPSA Research Committee 27 (read 2026-06-22).

## Not verified

- **Keywords:** no requirement appears in the 2025 capture or in the renderings.
- **Placement of the data availability statement:** see above; follow the portal.
- **Co-Editors' term dates.**

## Pack-level guardrails

- Do not confuse *Governance* with *Regulation & Governance* (Wiley) or with IPSA's separate new journal
  *Governance Review*.
- Do not apply the 3,000–5,000-word range to a research article.
- Do not encode fixed time-to-decision, desk-rejection, or acceptance-rate numbers as submission rules.

## Machine-readable submission rules

Compiled from the prose above for tools/preflight.py; the prose is authoritative and python3 tools/venue_rules.py --check fails if the two disagree. Values are for a research article.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "Governance: An International Journal of Policy, Administration, and Institutions",
  "verified": "2026-12-27",
  "rules": {
    "review_mode": {"value": "double-blind", "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html", "note": "anonymized manuscript plus separate title page file; at least two referees; read via archive capture 2025-02-15 and search-engine rendering (live page HTTP 403)"},
    "main_text_words_max": {"value": 9000, "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html", "note": "excludes citations and bibliography; a second sentence on the same page, about revisions, counted everything in the 2025 capture. Practitioner's Perspective: 3,000 to 5,000 words"},
    "abstract_words_max": {"value": 150, "soft": true, "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html", "note": "'about 150 words'; listed among the criteria to meet before a revision"},
    "title_words_max": {"value": 12, "soft": true, "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html", "note": "'usually not more than 12 words'; listed among the criteria to meet before a revision"},
    "separate_upload_statements": {"value": ["data_availability", "funding", "conflict_of_interest", "ethics_approval"], "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html", "note": "funding, conflict of interest and ethics approval go on the separate title page, as applicable; the data availability statement is required but the page does not say where it goes"},
    "conditional_statements": {"value": ["ai_use_disclosure"], "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html", "note": "AI Use Declaration Statement, only if generative AI was used on any part of the submission"},
    "reference_style": {"value": "any consistent style at initial submission (Free Format)", "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html", "note": "archive capture of 2025-02-15 and current search rendering"},
    "portal": {"value": "Wiley Authors (https://authors.wiley.com/journal/GOVE)", "source": "https://authors.wiley.com/journal/GOVE"},
    "apc": {"value": "optional open access: USD 3,820 / GBP 2,490 / EUR 3,210 before tax", "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/fundedaccess.html"},
    "data_code_policy": {"value": "data availability statement required; deposit in a DOI-citable repository recommended, not a pre-publication requirement; anonymized pre-analysis plan allowed as supplementary material", "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html"},
    "llm_policy": {"value": "AI Use Declaration Statement at submission if generative AI was used: tools and versions, dates, how applied, how outputs were validated, how privacy and compliance were maintained; an incomplete declaration may mean the manuscript is returned", "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html"},
    "preprint_policy": {"value": "submitted (preprint) version may be self-archived at any time", "source": "https://onlinelibrary.wiley.com/page/journal/14680491/homepage/forauthors.html", "note": "from the archive capture of 2025-02-15"},
    "submission_fee": {"value": null, "note": "looked for: no submission fee is stated on the author guidelines or open-access page text seen"},
    "keywords_required": {"value": null, "note": "looked for: no keyword requirement in the 2025 archive capture or in current search renderings"}
  }
}
```
