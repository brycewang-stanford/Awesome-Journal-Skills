---
name: advmat-submission
description: Use when running the final pre-submission preflight for an Advanced Materials manuscript — article type, format, files, Supporting Information, TOC graphic, ORCID, and metadata for the Wiley submission system. Verifies submission readiness; does not write content.
---

# Advanced Materials Submission Preflight (advmat-submission)

## When to trigger

- "Submitting tonight" — the last check before the upload button
- You are unsure which files the Wiley submission system expects
- You need to confirm the manuscript fits its article-type format
- You want a single gate before handing off to peer review

## Pre-submission checklist

### Article type and format

- [ ] Correct article type selected (Research Article, Review, Perspective, or Correspondence) and content matches (see `advmat-length-management`)
- [ ] Length justified by the science (typical Research Article: ~3000–8000 words in total, 3–8 display items; no page limit stated)
- [ ] Accepted format: free-format submission (editable file, or a single PDF generated from LaTeX); templates are available and encouraged
- [ ] Abstract of at most 200 words (present tense, impersonal, no references) + 3–7 keywords
- [ ] SI units, consistent significant figures, all abbreviations and formulae defined; American English
- [ ] "Statistical Analysis" sub-section at the end of the Experimental Section (original research)
- [ ] Structure and composition of every central material disclosed, including commercial and proprietary ones

### Files

- [ ] Main manuscript (with Experimental Section) + figures
- [ ] All figure files at Wiley's required resolution/format (vector for line art; high-DPI raster for micrographs)
- [ ] **Supporting Information** as a separate file, clearly labeled (see `advmat-supplementary`)
- [ ] **Table-of-Contents (TOC) entry** prepared to spec: 50–60 words of third-person text plus an image 55 mm × 50 mm or 110 mm × 20 mm
- [ ] Cover letter (see `advmat-cover-letter`); it must report any previous rejection by the journal and what has changed
- [ ] References in one consistent style, with full article titles; numbered citations in square brackets preferred (typesetters apply the journal style after acceptance)
- [ ] Data Reporting Checklist completed where one applies (batteries, solar cells, supercapacitors, machine learning, biological/biomedical)

### Metadata and identifiers

- [ ] Title, abstract, author list entered consistently with the manuscript
- [ ] **ORCID** provided for authors as required (corresponding author at minimum)
- [ ] Affiliations and corresponding-author contact correct
- [ ] Funding recorded per Wiley instructions
- [ ] Data-availability, funding, and conflict-of-interest statements present (all listed as required at submission); ethics, consent, and trial-registration statements as applicable

### Authors and integrity

- [ ] All authors meet authorship criteria and approved submission
- [ ] Author contributions (CRediT) recorded if required
- [ ] Originality / not-under-consideration-elsewhere confirmed
- [ ] Prior preprint (ChemRxiv / arXiv) disclosed
- [ ] Competing-interest statement provided
- [ ] Generative-AI use, if any, described transparently and in detail (Methods, or a disclosure/Acknowledgements); no AI-generated images or covers
- [ ] Ethics / biosafety statements included if biomaterials or animal/human-derived samples are involved

### Referees

- [ ] Suggested referees entered (see `advmat-referee-strategy`)
- [ ] Opposed referees entered with a brief, professional rationale

### Self-consistency

- [ ] Every "see Supporting Information" / "Figure Sx" pointer resolves
- [ ] Figure/scheme/table numbering continuous and matching in-text callouts
- [ ] SI items use the S-prefix and are each cited from the main text
- [ ] The main text stands alone without the SI (cross-check `advmat-supplementary`)

## Submission-system notes

- Submit through **Wiley Authors**, reached from "Submit an article" on the journal's author-guidelines page. Editorial Manager is only for submissions started before 25 November 2025; its login page is still online, so do not start a new paper there. An ORCID iD is needed.
- Do not assume color printing is free: no color-charge statement was found in the guidelines read, so ask the editorial office if print color matters.
- Keep the SI as a distinct upload, not appended to the main manuscript PDF.
- Open access is optional: the OnlineOpen APC is listed at US$6,470 / £4,890 / €5,640 (read 2026-12-27; confirm the live figure) and may be covered by a Wiley transformative/DEAL agreement for eligible institutions.
- If transferred from another Wiley journal, check that the transfer carried the correct files and that the article type is right for Adv. Mater.

## Night-before dry run

1. **Clean build.** Rebuild the manuscript from scratch to catch broken references and missing symbols.
2. **Length check.** Compare the word and display-item counts with the typical ranges for the article type (see `advmat-length-management`).
3. **Pointer audit.** Confirm every "Supporting Information" and "Figure Sx" callout resolves, and no S-item is uncited.
4. **Asset check.** TOC graphic + blurb ready; figures at required resolution; SI a separate file.
5. **Metadata dry-fill.** Draft the portal fields (title, abstract, keywords, ORCID, funders, declarations) in a text file so the live session is transcription, not composition.
6. **Freeze.** No content edits after the dry run; any change reopens the length and pointer audits.

## Desk-return triggers to eliminate

| Trigger                                       | Why editors bounce it                 |
|-----------------------------------------------|---------------------------------------|
| Wrong article type for the content            | Routed off the intended track         |
| Missing / off-spec TOC graphic                | Incomplete submission                 |
| SI appended inside the main PDF               | Breaks separate-SI production         |
| No benchmarking / incremental framing         | Reads as specialist → desk reject     |
| Missing ORCID / declarations                  | Held in editorial screening           |

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue advmat-skills   # from a clone of the AJS repository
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

- Padding a paper beyond what the scientific content justifies
- Uploading the SI glued onto the main manuscript PDF
- Selecting "Communication" from an old guide: it is no longer a listed article type
- Broken "see SI" cross-references after last-minute trimming
- Forgetting the TOC graphic, ORCID, or a required declaration
- Not disclosing a prior preprint

## Output format

```
【Article type】Research Article / Review / Perspective / Correspondence — matches content?  yes / fix
【Format】abstract ≤200 words, 3–7 keywords, length justified?  yes / fix
【Files】manuscript / figures / SI / TOC graphic / cover letter / bib — all present?
【Metadata】ORCID + keywords + declarations?  yes / fix
【Integrity】originality, preprint disclosure, competing interests, ethics
【Referees】suggested + opposed entered?  yes / fix
【Stands alone】yes / fix
【Next】await reports → advmat-revision; plan referees → advmat-referee-strategy
```

## Attached resources

- [`templates/checklist.md`](templates/checklist.md) — full pre-submission self-check across article type / format / files / metadata / authors / referees / self-consistency
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — Adv. Mater. skeleton (title, abstract/opening, body, Experimental Section, figure/TOC budgeting, SI outline)
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — characterization-analysis software, the DFT/simulation stack, figure tools, and data repositories

> Portal, file specs, TOC-graphic format, APC, and required statements are volatile — verify all on the official Wiley Advanced Materials author page before submitting.
