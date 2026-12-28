---
name: epsl-submission
description: Use when running the final pre-submission preflight for Earth and Planetary Science Letters (EPSL) via Editorial Manager — letters-format length check, title page and highlights, declarations (competing interests, authorship, AI use), data-availability statement with repository DOIs, and figure/table file compliance. Final checks; it does not draft content.
---

# Submission Preflight (epsl-submission)

The last pass before uploading to **Editorial Manager**, EPSL's Elsevier submission and peer-review
system. The avoidable failures at this stage are mechanical: a main text over the letters cap, a
missing data-availability statement, undeposited data, or incomplete declarations — each can bounce
the manuscript before any science is read. The limits below were read 2026-12-27 through search
renderings of the Guide for Authors; re-check them on the live guide the week you submit.

Templates in this skill: [`templates/checklist.md`](templates/checklist.md) and
[`templates/manuscript_template.md`](templates/manuscript_template.md).

## When to trigger

- Final pass before upload to Editorial Manager
- Unsure which files, statements, and metadata EPSL expects
- Verifying the letters-format constraints are actually met

## Process facts (re-check volatile items on the official page)

- **Publisher / system:** Elsevier; submission through **Editorial Manager** (the journal's entry link
  is on the ScienceDirect journal page).
- **Format:** a Letter — main text (introduction through conclusions) capped at **6,500 words**
  (abstract, figures, tables, captions, acknowledgments, references, appendices and supplement excluded;
  headings, in-text citations and equations included). **Figures + tables ≤ 10** together; **references
  ≤ 70**. Concise titles; companion papers discouraged.
- **Front matter:** abstract **≤ 250 words**; **1–7 keywords** in English; **Highlights required**, as a
  separate editable file with 3–5 bullets of at most 85 characters each, spaces included.
- **Article types:** Letters; invited **Frontiers Papers** (do not self-select without invitation);
  Comments/Replies (≤ 2,000 words, 1 figure, 10 references); Errata/Corrigenda; Special-Issue papers.
- **Review:** **single anonymized** — author names stay on the manuscript; typically at least two reviewers.
- **Data:** Elsevier research-data policy **Option C** — deposit the data in a relevant repository
  (EarthChem, PANGAEA, IRIS/EarthScope, MagIC, NASA PDS, Zenodo) and cite and link it, **or** state why it
  cannot be shared.
- **Declarations:** competing interests, authorship/CRediT contributions, funding, and generative-AI
  use per Elsevier policy; ORCID for the corresponding author. The AI declaration is a section at the end
  of the manuscript, **before the references**, needed only if AI tools were used beyond basic grammar,
  spelling and punctuation checks. The competing-interest form is a separate upload.
- **References:** no strict format at submission as long as it is consistent; Elsevier applies the
  journal's author–date style at proof. DOIs strongly encouraged. Preprints may be posted anywhere.
- **Supplement:** uploaded with the manuscript and reviewed with it.

## Preflight checklist

### Format & length
- [ ] Main text within the letters cap (≤ 6,500 words, introduction → conclusions); figures + tables ≤ 10; references ≤ 70
- [ ] Title concise and process-forward; abstract self-contained with the headline number
- [ ] Abstract ≤ 250 words; 1–7 keywords
- [ ] Highlights file prepared (required): 3–5 bullets, ≤ 85 characters each including spaces

### Files
- [ ] Manuscript source file per the guide; figures at required resolution/format, vector line art
- [ ] Supplementary material assembled and internally referenced (Fig. S1, Table S1…)
- [ ] Full data tables deposited; DOIs/accessions resolve

### Statements & metadata
- [ ] Data deposited, cited and linked (repository DOIs), or a statement why it cannot be shared
- [ ] Competing-interest, authorship-contribution, funding, and AI-use declarations written
- [ ] Corresponding-author ORCID linked; all coauthors approved this version
- [ ] Suggested (and any opposed) reviewers entered; cover letter final (see `epsl-cover-letter`)

## Bounce-at-upload gates

| Gate | Pass condition | Fixed in |
|------|----------------|----------|
| Letters length | main text ≤ 6,500 words; ≤ 10 exhibits; ≤ 70 references | `epsl-writing-style` |
| Data statement | present, identifiers resolve | `epsl-reporting-and-reproducibility` |
| Declarations | COI / CRediT / funding / AI complete | this skill |
| Figure files | format, resolution, colormaps compliant | `epsl-figures-and-tables` |
| Article type | Letter (Frontiers only if invited) | `epsl-workflow` |

## Worked micro-example (illustrative — the night-before pass on the slab-fluid Letter)

- **Length:** main text 6,140 words introduction→conclusions — under the cap with margin for
  revision growth. Pass.
- **Data:** EarthChem DOI for the boron dataset resolves; the tomography model archived with a Zenodo
  DOI; both cited in the statement. Pass.
- **Declarations:** CRediT roles drafted per author; no competing interests; AI-use statement covers
  the language-editing tool per Elsevier policy.
- **The near-miss:** the supplement still cited "Figure S6," deleted two drafts ago — a broken
  internal reference reviewers reliably notice. Caught by a final cross-reference sweep.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue epsl-skills   # from a clone of the AJS repository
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

- Counting only the abstract-to-references span and discovering the cap violation after format checks
- "Data available on request" in the statement field
- Declarations copied from another journal's template with the wrong policy names
- Self-selecting the Frontiers type to look invited
- Uploading supplement and manuscript versions that disagree on a number

## Output format

```
【Length】main-text words vs 6,500; exhibits vs 10; references vs 70 [counts]
【Front matter】abstract ≤ 250 words, 1–7 keywords, Highlights file? [Y/N]
【Files】manuscript + figures + supplement compliant? [Y/N]
【Data statement】DOIs resolve? [Y/N]
【Declarations】COI / CRediT / funding / AI / ORCID? [Y/N]
【Reviewers + cover letter】entered and final? [Y/N]
【Next】await decision → epsl-revision-and-rebuttal
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — the full itemized preflight
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — a letters-format manuscript skeleton
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — Guide for Authors and Editorial Manager entry links
