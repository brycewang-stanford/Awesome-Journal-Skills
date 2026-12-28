---
name: jru-submission
description: Use when running the final pre-submission preflight for the Journal of Risk and Uncertainty (JRU) via Springer's portal — page limit, file set, Data Availability Statement, ethics and AI disclosures, and house-style checks. Final checks; it does not draft content.
---

# Submission Preflight (jru-submission)

## When to trigger

- "Submitting this week" — last pass before uploading to Springer's submission system
- Unsure which files Springer Nature's submission system expects, or whether to anonymize (you do not: review is single-anonymous)
- Confirming the Data Availability Statement, ethics, funding, and AI-use disclosures are in place
- Verifying the abstract, length, and reference style conform before the editor sees the paper

## Process facts (检索于 2026-12-27；以官网为准)

- JRU is published by **Springer** (Springer Science+Business Media); content sits on **Springer Nature Link** (ISSN 0895-5646 print / 1573-0476 electronic). Editor-in-Chief and founder: **W. Kip Viscusi** (Vanderbilt), who has led the journal since 1988 (still listed on the journal home page as archived 2026-10-15; re-confirm before relying).
- Submission is through the "Submit your manuscript" link, which opens **Springer Nature's own submission system** (submission.springernature.com, journal 11166) — not Editorial Manager. Questions go to JRU@vanderbilt.edu. The Editor-in-Chief reserves the right to reject submissions that do not meet the author guidelines.
- **Length: at most 40 pages, counting notes, references, tables and legends. Anything longer than 50 pages is rejected without review.**
- **No submission fee.**
- Review model: **single-anonymous** (the journal's ethics page). Referees see the authors; do not strip names, and put full author details on the title page.
- **Abstract 150 to 250 words**, **4 to 6 keywords**, and an appropriate number of **JEL codes**.
- **Files:** submit in **Word**; LaTeX is accepted for manuscripts with mathematical content (Springer Nature template recommended). A complete set of editable source files is required at every submission, or the paper is not considered.
- **References:** author-year citations, alphabetical list, APA 7 style.
- **Data Availability Statement** is required on original research articles; Springer strongly encourages depositing underlying data in a recognized repository.
- **Declarations:** a "Statements and Declarations" section with competing interests (and funding, ethics approval and consent where they apply); submissions without it are returned as incomplete. Author contributions and competing interests are **also** entered in the submission interface.
- **AI use:** an LLM cannot be an author; document LLM use in the Methods section. AI-assisted copy editing need not be declared.
- **Open access is optional** (hybrid journal): APC GBP 2,290 / USD 3,190 / EUR 2,590, set at acceptance; no charge on the subscription route.
- ORCID iDs go on the title page if available.

## Preflight checklist

### Manuscript & style
- [ ] **Total length at most 40 pages** including notes, references, tables and legends (over 50 = rejected unread)
- [ ] Abstract 150-250 words; 4-6 keywords; JEL codes included
- [ ] Title page with full affiliations; corresponding author and ORCID set
- [ ] References in APA 7 author-year style, alphabetical; every in-text cite resolves
- [ ] Figures plot the key functions (w(p), value function) with the EU benchmark; tables report SE/CI, not bare asterisks
- [ ] Experiment instructions / decision screens included as supplementary material; estimand stated in the main text

### Files & disclosures for the Springer portal
- [ ] Main manuscript + supplementary appendix; experiment materials and code as supplementary files or repository link
- [ ] **Data Availability Statement** present and consistent with what is deposited
- [ ] **Ethics / IRB approval** stated for human-subjects experiments; consent noted
- [ ] **Competing-interests and funding** declarations complete
- [ ] **AI/LLM use** disclosed per Springer policy; AI not listed as an author
- [ ] Author names left in place (single-anonymous review)

### Sibling-fit last look
- [ ] The paper's object is a risk/uncertainty primitive — not a method demo (Experimental Economics) or a broad-behavioral result (JEBO); the cover letter says why JRU

### Final consistency sweep
- [ ] Every number in the abstract matches the corresponding table to the last digit
- [ ] Notation in the text matches the notation in the figures and table notes
- [ ] All in-text citations appear in the reference list and vice versa
- [ ] Supplementary files referenced in the text are actually uploaded
- [ ] Author list, affiliations, and ORCIDs are final (changes after submission are friction)
- [ ] The paper does not assert a fact about the journal (limit, fee, policy) that is not verified — anything uncertain is left out, not guessed

## Cover letter for a specialist desk

The Editor-in-Chief screens for fit, so the cover letter does real work at JRU:

- **One sentence on the primitive.** Name the risk/uncertainty object the paper moves (a representation, an elicited parameter, a VSL, an insurance elasticity).
- **One sentence on why JRU, not a sibling.** Pre-empt the desk question: this is a risk/uncertainty contribution, not a method demo (Experimental Economics) or a broad behavioral result (JEBO).
- **Suggested and excluded reviewers** if the system allows — useful in a small specialized pool where conflicts and rival camps are real.
- **Prior-submission note** if the paper was previously reviewed elsewhere and substantially revised.

## What to expect after submission

- Single-anonymous specialist review typically yields a few **deep** technical objections rather than many shallow ones; budget revision time for new analyses, not just edits.
- The binding decision usually turns on the decision-theoretic or measurement core, so an R&R will most often ask you to shore up the representation or the identification (`jru-theory-model` / `jru-identification`).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jru-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Anti-patterns

- Uploading without a Data Availability Statement (required even when data are restricted)
- Reporting significance with asterisks instead of standard errors / confidence intervals
- Omitting experiment instructions — for an elicitation paper the procedure is part of the method
- Submitting a working-paper-length draft: the 40-page limit counts references and tables, and an online appendix is the place for the rest
- Submitting finance or behavioral-finance work, game theory, a note, or a paper that treats Likert-type scales as cardinal — JRU says it does not publish these
- A cover letter that does not say why the paper is JRU and not a sibling venue

## Output format

```text
【Length】≤40 pages all-in (never >50)? [Y/N]
【Manuscript】abstract 150-250 words + 4-6 keywords + JEL? [Y/N]
【Exhibits】functions plotted vs. EU benchmark; SE/CI not stars? [Y/N]
【Data Availability Statement】present + consistent with deposit? [Y/N]
【Ethics/IRB + funding + AI disclosure】complete? [Y/N]
【Experiment materials】instructions/screens/code supplied? [Y/N]
【Fit】cover letter argues JRU over Experimental Economics / JEBO? [Y/N]
【Next step】submit via Springer portal → jru-rebuttal for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Springer URLs and volatile facts
