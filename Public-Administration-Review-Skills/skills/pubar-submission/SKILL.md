---
name: pubar-submission
description: Use when running the final pre-submission preflight for Public Administration Review (PAR) — article-type selection, double-blind preparation, the ≤ 8,000-word and ≤ 150-word-abstract caps, Evidence for Practice points, Chicago author-date formatting, and TOP transparency materials. Final checks; it does not draft content.
---

# Submission Preflight (pubar-submission)

The last check before pressing submit. PAR is **double-blind**, so the single most common avoidable
failure is an under-anonymized manuscript, followed by missing **Evidence for Practice** points. Verify
volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata the portal expects
- Confirming the chosen article type's expectations are met and the manuscript is anonymized

## Process facts (verify volatile items on the official page — 检索于 2026-12-27；以官网为准)

- **Owner / publisher:** American Society for Public Administration (ASPA) / **Wiley**.
- **Editors (term 2024–2026):** Co-Editors-in-Chief **Jos Raadschelders** (Ohio State) and
  **Katherine Willoughby** (University of Georgia); **Editor Hongtao Yi** (Florida State). The term ends
  with 2026 and no successor announcement was found on 2026-12-27: re-open the editorial-board page.
- **Portal:** **Wiley Authors** (`authors.wiley.com/journal/PUAR`). Only submissions started before
  **November 17, 2025** remain in Editorial Manager; PAR's WordPress page and older "Information for
  Contributors" notes still link there, but do not start a new submission in it.
- **Review model:** **double-blind** — the title page carries the title and abstract only, **no author
  names**. Give author details through the portal, not in the manuscript.
- **Per-author cap:** **two** pieces per author per calendar year, sole- and co-authored combined, across
  all article types; accepted articles beyond it wait for the next calendar year.
- **Article types:** Scholarly Take, Conceptualizing Public Administration (**invited**), Early Career
  Intel, Practically Speaking (at least one scholar **and** one practitioner as co-authors, plus an
  Executive Summary of ≤ 1,200 words), Public Administration in Print (book reviews).
- **Word count:** **≤ 8,000 words including abstract, endnotes, and references**; **tables, figures,
  charts, and appendices are excluded.**
- **Abstract:** **≤ 150 words**, on a page preceding the first page of the manuscript.
- **Evidence for Practice:** **3–5** sentence-length takeaway points for practitioners — encouraged at
  submission, **required at revision.** No in-text citations inside the points.
- **Style:** **Chicago Manual of Style, author-date** (16th edition on PAR's own site), authors' **full
  first names** in references, **endnotes** rather than footnotes. Title: aim for 8 words or fewer.
- **AI use:** if generative AI helped develop any part of the manuscript, describe it in detail in Methods,
  a disclosure or the Acknowledgements, and disclose it when submitting. Keep a record of each tool, its
  purpose, its effect on key arguments and how you verified the output (PAR journal home). The author
  guidelines exempt spelling and grammar tools; AI cannot be an author.
- **Transparency:** TOP-guideline materials (Dataverse / QDR; see `pubar-transparency-and-data`). Data
  sharing is encouraged; no page read makes a data-availability statement mandatory.
- **Fee:** no official page states a submission fee; open access is optional, with a post-acceptance APC
  of **USD 4,460** before tax (Wiley page, 2026-12-27).

## Preflight checklist

### Type & length
- [ ] Article type chosen and its expectations met
- [ ] Word count ≤ 8,000 (incl. abstract, endnotes, references; excl. tables/figures/appendices)
- [ ] Abstract ≤ 150 words, states question + approach + finding
- [ ] **Evidence for Practice**: 3–5 takeaway points present (required by revision)

### Anonymity (double-blind)
- [ ] No author names on the title page / in the manuscript
- [ ] Own prior work referred to in the **third person**; self-citations neutralized
- [ ] Acknowledgments, institution names, identifying URLs removed
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Title page carries title + abstract only; author details entered in the portal, not the manuscript

### Format & transparency
- [ ] Chicago author-date formatting; full first names in references; endnotes, not footnotes
- [ ] Generative-AI use, if any, described in the paper and disclosed at submission; usage record kept
- [ ] Figures/tables self-contained, accessible (see `pubar-tables-figures`)
- [ ] TOP materials staged (Dataverse/QDR); data-availability statement drafted (good practice)
- [ ] Ethics / IRB / human-subjects compliance documented

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue public-administration-review-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks double-blind)
- Forgetting that **references and endnotes count** toward the 8,000-word limit
- Submitting without Evidence for Practice (required by revision)
- Budgeting for a submission fee that is not charged (verify)
- Starting a new submission in Editorial Manager — PAR moved to Wiley Authors in November 2025
- Formatting references in APA — PAR uses Chicago author-date

## Output format

```
【Article type】Scholarly Take / Conceptualizing PA / Early Career Intel / Practically Speaking
【Word count】≤8,000 incl. abstract/endnotes/refs? [Y/N]
【Abstract】word count (≤150)
【Evidence for Practice】3-5 points present? [Y/N]
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Chicago author-date style】[Y/N]
【TOP materials】data-availability statement + repository staged? [Y/N]
【Portal】Wiley Authors (not Editorial Manager)? [Y/N]
【Next】await decision → pubar-rebuttal on R&R
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — copy-paste preflight checklist
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official PAR URLs behind every fact in this pack
