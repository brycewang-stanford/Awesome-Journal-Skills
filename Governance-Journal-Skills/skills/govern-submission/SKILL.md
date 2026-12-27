---
name: govern-submission
description: "Use when running the final pre-submission preflight for a Governance: An International Journal of Policy, Administration, and Institutions manuscript on Wiley Authors — double-blind anonymization plus separate title page, the ≤ 9,000-word cap, ~150-word abstract, the Data Availability Statement, ORCID, and scope self-check. Final checks; it does not draft content."
---

# Submission Preflight (govern-submission)

The last check before pressing submit on **Wiley Authors**. *Governance* is **double-blind**,
so the single most common avoidable failure is an under-anonymized manuscript — followed closely by a
scope miss (corporate governance or a literature review) that the desk rejects on sight. Verify the
volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata the Wiley portal expects
- Confirming the cap is met, the manuscript is anonymized, and the scope is in remit

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** **Wiley(-Blackwell)**, in association with **IPSA Research Committee 27 —
  Structure & Organization of Government (SOG)**. Founded 1988; quarterly. ISSN 0952-1895 (print) /
  1468-0491 (online).
- **Co-Editors:** **Paolo Graziano (University of Padova) and Adam Sheingate (Johns Hopkins University)** (verified 2026-12-27; re-verify the masthead before submission).
- **Portal:** **Wiley Authors** (`authors.wiley.com/journal/GOVE`). Only submissions started before July 15,
  2021 are still in ScholarOne (检索于 2026-12-27；以官网为准).
- **Review model:** **double-blind** — at least two referees review anonymously; anonymize the
  manuscript and provide a **separate title page**.
- **Length:** **≤ 9,000 words excluding citations/bibliography**. A second sentence on the author page, about
  revisions, has counted everything (notes, references, appendices, tables); confirm the basis before a
  revision. **Practitioner's Perspective** pieces are a separate type: 3,000–5,000 words, contact the editors
  first.
- **Title / abstract:** title usually **≤ 12 words**; abstract **~150 words** that summarizes, not introduces.
- **Data Availability Statement:** **required** (states whether replication materials are
  available and how to access them; DOI-citable repository recommended). It is mandatory as a statement
  but not a verified pre-publication reproduction gate (see `govern-transparency-and-data`).
- **Title page statements:** funding, conflict of interest, ethics approval and permissions, as applicable.
- **AI use:** an **AI Use Declaration Statement** is required at submission if generative AI was used on any
  part: tools and versions, dates, how applied, how outputs were validated, how privacy and compliance were
  maintained. An incomplete declaration may mean the manuscript is returned.
- **Citation style:** Free Format initial submission — **any style, if consistent**.
- **ORCID:** an ORCID iD is on the author page's list of what you need before submitting.
- **Fee:** no submission fee is stated. Open access is optional: USD 3,820 / GBP 2,490 / EUR 3,210 before tax
  (checked 2026-12-27).

## Preflight checklist

### Scope & length
- [ ] In scope: executive politics / public policy / PA / organization of the state — **not corporate
      governance**, **not a literature review or bibliometric study**
- [ ] Clear, original comparative/institutional intervention stated by the end of the introduction
- [ ] ≤ 9,000 words excluding citations/bibliography; robustness grids in supplementary material
- [ ] Abstract ~150 words, stating question + comparative approach + finding

### Anonymity (double-blind)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] No obvious self-references ("as we showed in…"); self-citations neutralized
- [ ] Identifying **file metadata stripped** (document properties, comments, tracked changes)
- [ ] Anonymized pre-analysis plan / OSF link if preregistration is referenced
- [ ] Separate (non-anonymous) **title page** prepared as a distinct file

### Transparency & format
- [ ] **Data Availability Statement** included and matched to real materials
- [ ] DOI-citable repository (Dataverse/OSF/Zenodo) identified where data/code are shared
- [ ] **AI Use Declaration Statement** complete, if generative AI was used
- [ ] Citations in one consistent style
- [ ] **ORCID iD** ready
- [ ] Figures/tables self-contained, accessible, grayscale-legible (see `govern-tables-figures`)

### Files & compliance
- [ ] Anonymized manuscript + separate title page + supplementary material staged for the Wiley portal
- [ ] Ethics / IRB / human-subjects compliance addressed where applicable
- [ ] Original work, not under review elsewhere (the submitted version may be posted as a preprint)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue governance-journal-skills   # from a clone of the AJS repository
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
- Submitting a corporate-governance paper or a bare literature review (desk-rejected on scope)
- Abstract well past ~150 words; manuscript over 9,000 words with material that belongs in the supplement
- Omitting the Data Availability Statement (it is required)
- Starting a new submission in ScholarOne instead of Wiley Authors

## Output format

```
【Scope】in remit (exec politics / policy / PA / state)? not corporate gov / lit-review? [Y/N]
【Length】≤ 9,000 words excl. citations/bibliography? abstract ~150? [Y/N]
【Anonymized】text + self-refs + file metadata clean; separate title page? [Y/N]
【Data Availability Statement】included + matched to materials? [Y/N]
【Style + ORCID】one consistent citation style; ORCID ready? [Y/N]
【AI declaration】complete, or not applicable? [Y/N/NA]
【Portal】Wiley Authors? [Y/N]
【Next】await decision → govern-rebuttal on R&R
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — the concrete pre-submission checklist for the Wiley portal
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repository tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official *Governance*/Wiley URLs behind every fact in this pack
