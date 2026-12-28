---
name: imfer-submission
description: Use when running the final pre-submission preflight for an IMF Economic Review (IMFER) manuscript via Editorial Manager — double-blind anonymization, italicized abstract with JEL codes, Chicago style, separate author-bio file, and the data-availability statement. Final checks; it does not draft content (imfer-writing-style) or plan the rebuttal (imfer-rebuttal).
---

# Submission Preflight (imfer-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Editorial Manager
- Unsure which files IMFER expects (anonymized main file, separate title/bio file, supplementary appendix)
- Confirming house style: italicized abstract, JEL codes, Chicago citations, American spelling
- Confirming the double-blind requirements are met and no author traces remain in the main file

## Process facts (检索于 2026-12-27；以官网为准)

- IMFER is the **IMF's flagship scholarly journal**, published by **Palgrave Macmillan / Springer Nature** for the International Monetary Fund (Online via Springer Nature Link, journal 41308); successor to *IMF Staff Papers*. Submission is via **Editorial Manager** (editorialmanager.com/imfe). Questions go to IMF_ER@imf.org.
- **Editor-in-Chief (verified 2026-12-27): Jesús Fernández-Villaverde (Penn); Co-Editor: Emine Boz (IMF).** Earlier Gourinchas/Kose listings are stale. Re-verify on the live board page before naming an editor.
- **Double-blind review:** the main article file and all table/figure files **must not contain any author-identifying information**; anonymize self-citations. Files with author details are returned for correction.
- **Author information separate:** full contact details and author biographies go in a **separate file**; biographies **≤80 words per author**.
- **Abstract + JEL:** the paper opens with an **italicized abstract** followed by **JEL classification codes**.
- **Style:** essentially **The Chicago Manual of Style**; **American spelling**, punctuation, and syntax.
- **File route:** Word is preferred. LaTeX authors upload the compiled **PDF (figures included) plus a zipped folder of the LaTeX source**; a PDF without its source is returned before review. The journal has no LaTeX template.
- **Exhibits (Word route):** do not embed tables and figures in the text; give each its own file and mark the place with a call-out such as {{Table 2 here}}.
- **References:** the journal's own Chicago-based format, author-year, with "and others" instead of "et al." for works with four or more authors.
- **Data & code:** a **data-availability statement is due with the submission** (one sentence is enough, with a link if data or code already exist). After acceptance and before publication, authors of empirical, simulation or experimental papers publish data, code and a **Readme PDF** in a trusted open repository (preferred: Harvard Dataverse, Open ICPSR, Zenodo; the policy also names Open Science Framework, but OSF takes no new projects since 2026-11-16). Tell the Editor about proprietary data at submission; the code is still required (see `imfer-replication-package`).
- **Conflicts of interest:** authors are asked to state them **upon submission**; the guidelines give no format, so keep the statement out of the blinded main file.
- **Fees:** no submission fee. The journal page gives the publishing model as **Subscription** and lists no open-access charge; the accepted version may go in a repository after the embargo.
- **Limits:** the guidelines state **no page, word or abstract-length limit** and ask for no keywords; the only word count is the 80-word biography.

## Preflight checklist

### Double-blind & files
- [ ] Main article file and every table/figure file are **free of author names, affiliations, acknowledgments, and grant numbers**
- [ ] Self-citations anonymized in text and references
- [ ] **Separate file** with full contact details (corresponding author) and author bios **≤80 words each**
- [ ] Supplementary / online appendix prepared as a separate file if used
- [ ] Data-availability statement ready to submit with the paper; Editor told now if any data are proprietary
- [ ] Conflict-of-interest statement ready, outside the blinded main file
- [ ] Replication package prepared (needed before publication; restricted-data access instructions included)

### Format & house style
- [ ] Abstract is **italicized**, compact, self-contained, with a policy-unit magnitude
- [ ] **JEL codes** present immediately after the abstract
- [ ] **Chicago-based** author-year citations/references ("and others", not "et al."); **American spelling**
- [ ] Word route: tables and figures in separate files, call-outs in the text. LaTeX route: compiled PDF plus zipped source
- [ ] Figures/tables: transparent country coverage; SEs/CIs reported rather than bare significance asterisks (this pack's advice; the guidelines only bar asterisks from titles, table titles and subheads)
- [ ] Acronyms (CFM, DSA, GFC) defined on first use

### Substance gate (before the portal)
- [ ] Policy "so what" explicit in intro and abstract; implication bounded to the evidence
- [ ] Identification + country-composition checks visible in the main paper
- [ ] Not under review elsewhere; AI not listed as an author

### File-by-file upload map
Editorial Manager expects the manuscript split across files; have them ready and correctly typed before you start the session.

- **Main manuscript (anonymized):** abstract (italic) + JEL + body + references, no author traces. Word file preferred; on the LaTeX route, the compiled PDF with figures in it
- **Tables and figures (Word route):** one file each, also free of author traces
- **LaTeX source (LaTeX route):** zipped folder with article, figure, bibliography and library files
- **Title / author file (separate):** title, all authors, affiliations, corresponding-author contacts, ≤80-word bios, acknowledgments, grant numbers
- **Supplementary / online appendix (separate):** secondary proofs, reserve robustness, extended tables
- **Data-availability statement:** required with the submission; the package itself follows after acceptance (per `imfer-replication-package`)
- **Cover letter (optional; the guidelines do not mention one):** the contribution in two sentences and the policy relevance; suggested/excluded referees only if the system asks

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue imf-economic-review-skills   # from a clone of the AJS repository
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

- Submitting a main file that still names the authors or institution (breaks double-blind)
- Putting bios/contact details in the main file instead of a separate file
- A non-italicized abstract or missing JEL codes
- Significance shown only by asterisks/boldface; opaque country coverage
- A LaTeX-made PDF uploaded without the zipped source (returned before review)
- British spelling / non-Chicago references against house style
- Asserting a page, word or abstract limit — the guidelines state none
- Leaving acknowledgments, grant numbers, or a self-naming working-paper footnote that de-anonymizes the file

## The double-blind sweep (do this last)

The guidelines say main files containing author details "will be returned for correction", and anonymization is easy to half-do. Before upload, sweep the main file and every exhibit file for: author names and initials; institutional affiliations; acknowledgments and thanks; grant and IRB numbers; "as we showed in [our prior paper]" self-references; working-paper series footnotes that name the authors; and file metadata/properties that embed the author. Self-citations should read in the third person. The title page, full contacts, and ≤80-word bios live in the *separate* file the system asks for — never in the manuscript.

## Worked vignette (illustrative)

A paper is otherwise ready but the PDF's first-page footnote thanks a discussant "at our department seminar," the acknowledgments name the grant, and Table 1's note says "see Smith and Lee (2024), our companion paper." All three break double-blind. The fix: move acknowledgments and the grant to the separate title file, rewrite the companion-paper note in the third person, strip PDF metadata, and confirm the abstract is italicized with JEL codes beneath it. Now the main file is clean for Editorial Manager.

## Output format

```text
【Journal】IMF Economic Review
【Skill】imfer-submission
【Double-blind】main + exhibit files anonymized; self-cites blinded? [Y/N]
【Separate file】contacts + bios (≤80 words)? [Y/N]
【Abstract+JEL】italicized abstract + JEL codes? [Y/N]
【House style】Chicago-based references + American spelling; SEs/CIs shown? [Y/N]
【Data statement】included with the submission; proprietary data flagged to the Editor? [Y/N]
【Files】Word + separate exhibits, or PDF + zipped LaTeX source? [Y/N]
【Next step】submit via Editorial Manager → imfer-rebuttal after the decision
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
