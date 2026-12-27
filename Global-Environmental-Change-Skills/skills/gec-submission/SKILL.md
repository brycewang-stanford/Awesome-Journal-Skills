---
name: gec-submission
description: Use when running the final pre-submission preflight for Global Environmental Change (GEC) via Elsevier's online submission system — format selection, double-anonymized files, word and abstract caps, Highlights, the Data Availability Statement, declarations, and ORCID. Final checks; it does not draft content.
---

# Submission Preflight (gec-submission)

The last check before pressing submit through Elsevier's online submission system. GEC is
**double-anonymized**, so a
common avoidable failure is an under-anonymized manuscript; the others are missing **Highlights** and a
missing **Data Availability Statement**. Facts below were re-checked against the official Guide for Authors
on 2026-12-27 (archive copy plus search rendering); re-check live pages before filing.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Elsevier's submission system expects
- Confirming caps are met and the manuscript is properly anonymized

## Process facts (verified 2026-12-27; re-confirm volatile items on the official page)

- **Publisher:** **Elsevier** (ISSN 0959-3780 print / 1872-9495 online).
- **Portal:** Elsevier's online submission system (Editorial Manager, https://www.editorialmanager.com/GEC/).
- **Review model:** **double-anonymized** — submit a title page and anonymized manuscript as separate
  files. Acknowledgments and the declaration of interest go on the title page only.
- **Article length:** Research Articles **up to 8,000 words** (including main text and table/figure
  captions, excluding references; longer only occasionally, if the topic demands it); Perspectives **up to 3,000 words** (excluding references).
- **Abstract:** **<=250 words**.
- **Keywords:** **1-7 English keywords** for indexing.
- **Highlights:** required, **3-5 bullets**, **<=85 characters each including spaces**, as a separate
  editable file.
- **References:** any internally consistent style at submission; the journal style is applied after
  acceptance at proof.
- **Data:** Elsevier **Option C** applies: deposit/cite/link research data, or explain why it cannot be
  shared; prepare a **Data Availability Statement**.
- **Competing interests:** complete Elsevier's declarations tool and upload the resulting Word file, even
  with nothing to declare. **Funding** sources and the sponsor's role are disclosed, and co-author
  contributions use **CRediT** roles; keep all of these out of the anonymized file.
- **Generative AI:** declare writing use in a new section before the references at first submission (grammar
  and spelling tools exempt). AI must not create or alter primary research images. AI-made explanatory
  diagrams, and data plots derived reproducibly from the data, are allowed if disclosed in the caption or Methods
  and in the AI statement. Do not use general-purpose AI image tools for the graphical abstract.
- **Cover letter:** strongly recommended; in one page or less, without repeating the abstract, say why the
  paper is conceptually and methodologically innovative, how it fits, and which GEC articles it builds on.
- **Sections:** numbered (1, 1.1, 1.1.1); figures as separate files; captions in a separate file.
- **Publishing fee:** subscription route has no author publication fee; gold OA APC is **USD 6,210**
  excluding taxes (ScienceDirect, read 2026-12-27 by search rendering and a 2026-10-17 archive copy; it was USD 6,120 in 2025).

## Preflight checklist

### Format & length
- [ ] Article type chosen and its word cap met (Research Article 8,000 words; Perspective 3,000 words)
- [ ] Abstract <=250 words; states problem + approach + finding + significance
- [ ] 1-7 English keywords chosen
- [ ] Highlights: 3-5 bullets, <=85 chars each, separate editable file

### Anonymity (double-anonymized)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] Self-citations neutralized; no obvious self-references
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate (non-anonymous) title page prepared as a distinct file

### Format & metadata
- [ ] One consistent reference style (journal style is applied at proof); sections numbered
- [ ] Corresponding-author **ORCID** ready (useful; the GEC Guide does not state it as a requirement)
- [ ] Figures/tables self-contained and accessible (see `gec-figures-and-tables`)

### Compliance & files
- [ ] **Declaration of competing interests** Word file generated and uploaded; funding and CRediT roles ready
- [ ] Generative-AI writing declaration placed before the references, if AI was used; no AI-made or AI-altered
      primary research images; any other AI-made image disclosed in its caption
- [ ] One-page cover letter written to GEC's own prompts
- [ ] Ethics / IRB / human-subjects compliance and consent where applicable
- [ ] **Option C data plan**: deposit/cite/link research data, or explain why sharing is restricted
- [ ] **Data Availability Statement** + clean replication materials staged where sharing is possible
- [ ] Suggested reviewers (if requested) span the relevant disciplines

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue gec-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks double-anonymized review)
- Abstract over the cap; missing or off-spec Highlights
- No Data Availability Statement; a results section the archive cannot reproduce
- Budgeting an APC when the subscription route is free to the author
- Sending a natural-science-only paper (see `gec-review-process` scope screen)

## Output format

```
【Article type】Research Article / Perspective / other (caps met? Y/N)
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Abstract / keywords】<=250 words + 1-7 English keywords? [Y/N]
【Highlights】3-5 bullets, <=85 chars each? [Y/N]
【Option C data plan + Data Availability Statement】[Y/N]
【Declarations + ORCID】[Y/N]
【Next】await decision → gec-revision-and-rebuttal on revision
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, and repository tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official GEC URLs behind every fact in this pack
