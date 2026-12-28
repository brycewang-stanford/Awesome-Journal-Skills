---
name: etp-submission
description: Use when running the final pre-submission preflight for Entrepreneurship Theory and Practice (ETP) via ScholarOne Manuscripts — page/format limits, the double-anonymization scrub, APA references, article type, and required statements. Final checks; it does not draft content.
---

# Submission Preflight (etp-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ScholarOne
- Unsure which files, statements, and format ETP's submission system expects
- Confirming the page limit, font/spacing, and APA style are met
- Deciding between Original Article and Research Brief
- Verifying the manuscript is properly anonymized for double-anonymized review

## Process facts (source map refreshed 2026-12-27; re-confirm on the SAGE author-instructions page)

- ETP is published by **SAGE**; its Dataset Guidelines carry the address "c/o Whitman School of Management" (Syracuse University), which may change with the editor, and **USASBE** lists it among its publications. SAGE's product page and author guidelines name no owner (read 2026-12-27), so do not name one in the cover letter.
  Submission is through **ScholarOne Manuscripts** at **mc.manuscriptcentral.com/ETP**.
  Manuscript file format: **Word preferred**; LaTeX accepted.
- **Editor-in-Chief:** **Johan Wiklund (Syracuse University)** is still listed on the SAGE editorial-board page (search rendering, 2026-12-27). His "ETP at 50" editorial in the July 2026 issue announces his departure after nine years; no successor was found in public sources, so confirm the current Editor-in-Chief on the SAGE ETP editorial-board page before addressing a cover letter to a named editor.
- **Peer review is double-anonymized** — the manuscript itself (not just the title page) must be scrubbed of author identity: remove author names/affiliations, anonymize self-citations ("Author, 2020"), strip acknowledgments and identifying file metadata, and avoid telltale dataset or institution references. ETP assigns the reviewers and **does not accept author recommendations**.
- **Length:** Original Articles are typically **≤40 pages, all inclusive** (tables and references count), double-spaced, **12-pt Times New Roman**, **1-inch margins** (no lower limit). For **Research Briefs** the same page gives two figures: no longer than **20 pages plus tables and references**, and typically no more than **25 pages**; staying within both is safe.
- **Research Brief types:** replication studies (preregistration recommended), registered reports, theoretical briefs, and methodological briefs. A short general paper belongs under Original Article.
- **References:** **APA** style throughout.
- **Abstract:** unstructured, **100 words**; the page says submissions that miss this requirement will not be considered. **Keywords:** 2–5, after the abstract.
- **Declarations:** put a "Statements and Declarations" section on the **title page** (after Acknowledgements) with every sub-heading: ethical considerations, consent to participate, consent for publication, declaration of conflicting interest, funding statement, data availability. Write "Not applicable" where one does not apply; do not drop the heading.
- **ORCID:** required for the submitting author.
- **Reused datasets:** ETP's Dataset Guidelines ask you to disclose in the cover letter all earlier or ongoing work from the same dataset, with a table comparing research questions, theory, variables, and sample.
- **Preprints:** accepted; enter the DOI at submission and do not update the preprint during review.
- **AI tools:** chatbots cannot be authors; SAGE's generative-AI policy applies.
- **Fees:** **no fees to submit or publish**; an open-access fee applies only if you choose Sage Choice, and the author page gives no amount.

## Preflight checklist

### Anonymization (double-anonymized)
- [ ] Author names/affiliations removed from the manuscript body and headers
- [ ] Self-citations anonymized in text and reference list
- [ ] Acknowledgments, funding, and thanks moved out of the anonymized file
- [ ] File metadata/properties scrubbed of author identity
- [ ] No identifying dataset/institution tells that reveal the team

### Format & style
- [ ] Word file; **double-spaced**, **12-pt Times New Roman**, **1-inch margins**
- [ ] Original Article ≤40 pages all-inclusive (or Research Brief ≤20 pages plus tables and references) — article type chosen deliberately
- [ ] **APA** references throughout; in-text citations match the reference list
- [ ] Abstract unstructured and within 100 words; 2–5 keywords
- [ ] Tables/figures formatted per SAGE/APA, called out near placement
- [ ] A theoretical/mechanism figure (and Gioia data structure for inductive work) included

### Files & declarations on ScholarOne
- [ ] Anonymized main manuscript + separate title page (with author details)
- [ ] "Statements and Declarations" complete on the title page, every sub-heading present
- [ ] Cover letter disclosing any other work from the same dataset, and naming the contribution to entrepreneurship theory AND practice and why ETP
- [ ] ORCID of the submitting author linked; preprint DOI entered if there is one
- [ ] Confirmed the paper is not under review elsewhere; AI not listed as an author

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue entrepreneurship-theory-and-practice-skills   # from a clone of the AJS repository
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

- Submitting a file that still names the authors or de-anonymizes via self-citation (breaks double-anonymized review)
- Exceeding the page limit and hoping the editor overlooks it
- Mixing citation styles or letting in-text cites diverge from the reference list (not APA-clean)
- A cover letter that pitches only theory and never says why the paper suits ETP
- Treating ETP like JBV/AMJ's submission system — the portal, limits, and house style differ

## Output format

```text
【Anonymization】names/self-cites/metadata scrubbed for double-anonymized review? [Y/N]
【Format】Word / double-spaced / 12pt Times / 1in margins? [Y/N]
【Length】Original ≤40pp all-inclusive or Brief ≤20pp plus tables and references; article type chosen? [Y/N]
【Style】APA references + matched in-text cites? [Y/N]
【Abstract】unstructured, within 100 words; 2–5 keywords? [Y/N]
【Exhibits】mechanism figure (+ Gioia if inductive) included? [Y/N]
【Declarations】ORCID + all "Statements and Declarations" sub-headings on the title page? [Y/N]
【Dataset overlap】other work from the same data disclosed in the cover letter? [Y/N/NA]
【Cover letter】names theory + practice contribution and why ETP? [Y/N]
【Next step】submit via ScholarOne (mc.manuscriptcentral.com/ETP) → etp-review-process
```

## Worked vignette: a self-citation that breaks anonymization (illustrative)

A team submits an otherwise clean manuscript.
In the theory section they write: "Building on our earlier finding (Smith & Jones, 2021) that nascent founders…" and the reference list shows Smith and Jones as the only two authors — who are also the submitting authors.
Under ETP's double-anonymized review this is a de-anonymization: any reviewer can infer the authorship.
The fix is not to delete the citation (which would orphan a needed reference) but to anonymize it in text — "prior work has found that nascent founders… ([Author], 2021)" — and place the full reference in a separate, non-anonymized title-page file along with names, affiliations, acknowledgments, and funding.
Then scrub the Word document's properties (author metadata) and check headers/footers.
The substance is unchanged; the team's identity is no longer leaked into the file the reviewers see.

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official SAGE URLs and volatile facts
