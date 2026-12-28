---
name: ngeo-submission
description: Use when running the final pre-submission preflight for a Nature Geoscience manuscript — word/display-item limits, format, files, online Methods, Supplementary Information, Reporting Summary, data/code availability, and submission-system metadata. Verifies submission readiness; does not write content.
---

# Nature Geoscience Submission Preflight (ngeo-submission)

## When to trigger

- "Submitting tonight" — the last check before uploading to the Nature Portfolio manuscript tracking system
- You are unsure which files the Nature Portfolio system expects
- You need to confirm the data- and code-availability statements are complete
- You want a single gate before handing off to the in-house editor

## Pre-submission checklist

### Scope and length

- [ ] The manuscript clears the broad-interest Earth-system gate (see `ngeo-scope-fit`)
- [ ] Main text within the 3,000-word Article limit (excluding abstract/Methods/refs/legends)
- [ ] Abstract ≤ 200 words, unreferenced, and uses "Here we show" or an equivalent
- [ ] Title ≤ 90 characters including spaces
- [ ] Display items within the 4–6 ceiling; references near/under 50 (a recommendation, not a hard cap)
- [ ] At most 10 Extended Data figures/tables

### Format and structure

- [ ] Correct content type selected (Article or Brief Communication)
- [ ] Online **Methods** section present, divided by topical subheadings
- [ ] Results/Discussion organised with 3–4 topical subheadings (Article)
- [ ] SI units, consistent significant figures, every quantity with uncertainty
- [ ] Every acronym/symbol defined on first use; notation consistent throughout
- [ ] Nature reference style applied (final formatting; the first submission needs no special formatting)

### Compliance statements

- [ ] **Data availability** statement: repository + accession/DOI (community repo where available, e.g. PANGAEA)
- [ ] **Code availability** statement if custom code is central to the findings
- [ ] **Nature Portfolio Reporting Summary** completed (required for papers in the life, behavioural/social, and ecological/environmental sciences, otherwise if the editor asks), and consistent with Methods
- [ ] Any required ethics / sample-provenance / permit statements (fieldwork, cores, meteorites)
- [ ] Competing-interests statement entered in the submission system (with double-anonymized review: a minimal statement there, full disclosure in the cover letter)
- [ ] Author-contributions statement
- [ ] Generative-AI use disclosed where it goes beyond assistive language polishing; no AI authorship, fabricated data, or photorealistic AI images

### Files to upload

- [ ] Main manuscript as PDF, Word, or compiled LaTeX PDF (main text, online Methods, reference list, figures, optional Extended Data)
- [ ] All figures at production resolution (vector for line art; high-res raster for imagery)
- [ ] Supplementary Information (optional), items labeled "Supplementary Fig. 1", "Supplementary Table 1"
- [ ] Reporting Summary, if required or requested
- [ ] Cover letter (part of a complete submission; justifies broad interest; not seen by reviewers — see `ngeo-cover-letter`)
- [ ] Source data for main figures if required

### Submission-system metadata

- [ ] Corresponding author and all affiliations complete
- [ ] Title / abstract / author list entered consistently with the manuscript
- [ ] Suggested and excluded referees entered (see `ngeo-referee-strategy`)
- [ ] Double-anonymized review selected if chosen: manuscript anonymised, author names and contact details in the cover letter
- [ ] Transparent peer review decision made (opt-in for Articles, Analyses, and Brief Communications)
- [ ] ORCID linked by the corresponding author (requested before final acceptance)
- [ ] Related manuscripts under consideration disclosed
- [ ] Prior preprint (ESS Open Archive / EarthArXiv) disclosed, with DOI and licence

### Self-consistency

- [ ] Every "see Supplementary" / "see Methods" pointer resolves
- [ ] Figure/table/reference numbering continuous and matching in-text callouts
- [ ] SI items carry the word "Supplementary" and are each cited from the main text or Methods
- [ ] The main text stands alone without the SI (cross-check `ngeo-supplementary`)

## Submission-system notes

- Submit through the **Nature Portfolio manuscript tracking system** (https://mts-ngs.nature.com/), the target of the "Submit manuscript" button on the submission-guidelines page. It is not Editorial Manager.
- **No presubmission enquiries** are accepted — the cover letter carries the full case (see `ngeo-cover-letter`).
- The in-house editor triages on interest **before** review; most submissions are declined without review, so scope and cover letter are decisive.
- Keep the availability statements, and any Reporting Summary, accurate.
- Open access: primary research can take the subscription route or gold open access; the listed APC is £9,390 / $12,850 / €10,850 (read 2026-12-27; confirm the live figure). Reviews, Perspectives, Comments, and other non-primary types are subscription-only.

## Night-before dry run

Run this sequence the evening before, not at the upload screen:

1. **Limit audit.** Word count (main text only), abstract words, title characters, display-item count — all under their ceilings; reference count near the recommended 50.
2. **Compliance sweep.** Data DOI live; code repository accessible; ethics/permit statements present.
3. **Pointer audit.** Every "Methods"/"Supplementary" mention maps to real content; no Supplementary or Extended Data item uncited.
4. **Metadata dry-fill.** Draft the submission-system fields (referees, contributions, disclosures) in a text file so the live session is transcription, not composition.
5. **Freeze.** No content edits after the dry run; any change reopens the limit and pointer audits.

## Desk-return / hold triggers to eliminate

| Trigger                                       | Why it stalls or bounces               |
|-----------------------------------------------|----------------------------------------|
| Broad-interest case absent in the cover letter | Editorial reject before review         |
| Over the word / display-item limit            | Returned for shortening                |
| Requested Reporting Summary missing or inconsistent | Can delay the process             |
| "Data available on request" only               | Non-compliant data statement           |
| Central custom code with no availability statement | Held before acceptance            |
| Main text depends on the SI                    | Referee friction / editorial return    |

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue ngeo-skills   # from a clone of the AJS repository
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

- Treating the data/code statements as afterthoughts
- Submitting a regional study with no broad-interest argument (editorial reject)
- Over-length discovered only at the upload screen
- Deposit-on-request data instead of a repository DOI
- SI items uncited or the main text silently depending on them
- Forgetting to disclose a preprint the editor will find

## Output format

```
【Scope + length】gate cleared; main text ≤3,000 / abstract ≤200 / title ≤90?  yes / fix
【Content type】Article / Brief Communication correct?  yes / fix
【Methods】online Methods with subheadings present?  yes / fix
【Compliance】data DOI / code / AI disclosure / ethics — all present?
【Files】manuscript / figures / Extended Data / SI / cover letter — present?
【System metadata】referees / disclosures / review-model choices?
【Stands alone】yes / fix
【Next】await reports → ngeo-revision; plan referees → ngeo-referee-strategy
```

## Attached resources

- [`templates/checklist.md`](templates/checklist.md) — full pre-submission self-check across scope / length / format / compliance / files / metadata / self-consistency
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — Article skeleton (title, "Here we show" abstract, main text, online Methods, availability statements, SI outline, cover letter)
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reanalysis/satellite/proxy data sources, repositories, and the geospatial software stack

> Portal, content types, word/display-item limits, Reporting Summary, and required statements are volatile — verify all on the official Nature Geoscience author pages before submitting (re-verified 2026-12-27).
