---
name: curranthro-submission
description: Use when running the final pre-submission preflight for Current Anthropology (CA) via Editorial Manager — article-type selection, word/abstract caps, file formats (.doc/.rtf text + separate TIFF/EPS figures), CA Style Guide references, AI-tool citation, ethics account, figure permissions, and the Wenner-Gren copyright assignment. Final checks; it does not draft content.
---

# Submission Preflight (curranthro-submission)

The last check before submitting on **Editorial Manager** (CA's submission system). CA is published by
the **University of Chicago Press for the Wenner-Gren Foundation**; a Major Article
can, on acceptance, receive the **CA✩ Treatment** — simultaneous publication of multiple peer commentaries
with your Reply — and you choose **with or without commentaries at submission** (Major Articles only). The most common avoidable
failures are wrong **article-type/word-count** fit, **figures embedded in the PDF** instead of supplied as
separate files, and an **unresolved ethics or permissions** issue. Verify volatile specifics on the
official Instructions for Authors before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Editorial Manager expects
- Confirming the chosen article type's caps are met and files are in the right formats
- Finalizing the ethics account, figure permissions, and the Wenner-Gren copyright assignment

## Process facts (checked 2026-12-27; verify live portal prompts)

- **Publisher / sponsor:** **University of Chicago Press** for the **Wenner-Gren Foundation for
  Anthropological Research**. Founded **1959** (Sol Tax). ISSN **0011-3204** (print) / **1537-5382** (web).
- **Editors:** co-editors **Caroline Schuster** and **Catherine J. Frieman** (Australian National
  University), effective **1 January 2025**, succeeding **Laurence Ralph** (Princeton) — the first
  cross-disciplinary, first Australia-based editorial team (verified 2026-12-27; re-confirm on the live
  masthead, as editors rotate).
- **Portal:** **Editorial Manager** (https://www.editorialmanager.com/ca/). One submission at a time per author.
- **Selectivity & review filter:** operating figures from the 2023 editor search are **~230 manuscripts/year**,
  **about 50% receiving full peer review** (the other half screened/desk-handled before full review), and
  **about 10% accepted** — *(year-dependent operating figures, not a standing promise; 需复核)*.
- **Issues:** **six core issues/year plus one open-access supplementary issue**; each core issue runs
  **five–six major articles** plus reports/other content.
- **Open access:** CA is a **subscription journal** with **green open access for all articles**; **gold open
  access** (**USD 1,500**, CC BY-NC; CC BY costs more) is meant for authors whose **funder mandates it**, requested
  at submission and no later than acceptance; the editor may select **one
  article per core issue** for open-access availability — *(the one-article-per-issue practice is from the 2023 editor search)*.
- **Article types & caps:** **Major Article 6,000–10,000 words** (incl. references and endnotes; **abstract
  ≤ 200 words**; up to 12 figures/tables), **with or without commentaries** at the author's choice; **Report 3,000–5,000 words**
  (incl. refs/notes; abstract ≤ 200; up to 4 figures/tables); **literary ethnographic manuscript** and **short
  manuscript with translation**, each **under 5,000**; **visual essay** 2,000–3,000 words plus 1–5 images;
  **discussion item ≤ 800 words** including references (reply to research from the previous 8 months). Major
  Articles over 10,000 words and Reports over 5,000 are **returned without review**. Forums and "Current
  Applications" are not in the current format list. CA's older checklist page still says 12,000 words for
  major papers; the Instructions take precedence here.
- **File formats:** submit text + tables as a **single `.doc` or `.rtf` file (not PDF)**; submit figures
  (graphs and images) as **separate TIFF (`.tif`) or EPS (`.eps`) files**; GIF and JPEG
  are refused. The **cover letter** is a separate file in the same format as the manuscript.
- **Style:** format rules apply **at submission**: double-spaced, 12-point, numbered pages; references
  **alphabetized** per the **CA Style Guide** (author-date); numbered endnotes at the end; acknowledgments as a
  separate paragraph at the end of the text.
- **AI tools:** permitted for text, translation, transcription, literature review and coding **if cited** in the
  methods section and in an "AI Tools" subsection of the references; **no AI-generated images**; AI is never
  an author.
- **Copyright:** assignment of copyright to the **Wenner-Gren Foundation** for major articles, reports,
  forums, discussion items, and commentaries.
- **Review/anonymity:** the Instructions state no anonymity model; ask the editorial office before deciding
  how to anonymize.

## Preflight checklist

### Article type & length
- [ ] Article type chosen and its word cap met (Major 6,000–10,000 / Report 3,000–5,000 / discussion item ≤ 800)
- [ ] Major Article: decision made on **with or without commentaries**
- [ ] Abstract ≤ 200 words (Major Article & Report), states question + approach + intervention
- [ ] Figure/table count within the type's cap (12 Major / 4 Report)

### Files & formats (Editorial Manager)
- [ ] Text + tables in a **single `.doc`/`.rtf`** file (not PDF)
- [ ] Figures supplied as **separate TIFF/EPS** files (not embedded)
- [ ] **Cover letter** as a separate `.doc`/`.rtf` file; suggested and opposed reviewers listed
- [ ] Title-page information ready (title, short title, authors/affiliations, corresponding-author contact)

### Format & references
- [ ] Double-spaced, 12-point, pages numbered; citations and references in CA Style Guide format
- [ ] References **alphabetized**, **not embedded in endnotes**
- [ ] Any AI-tool use cited in methods and in an "AI Tools" reference subsection; no AI images
- [ ] Every in-text citation in the list and vice versa; all references real and accurate

### Ethics, rights & copyright
- [ ] Ethics visible in the text: informed consent, IRB/ethics approval where applicable, anonymization (the Instructions ask for no separate ethics statement; follow any portal prompt)
- [ ] Heritage/repatriation and vulnerable-community obligations addressed (see `curranthro-transparency-and-data`)
- [ ] Image/media consent and permissions secured; sensitive material withheld appropriately
- [ ] **Wenner-Gren copyright** assignment understood; you hold the rights you will assign
- [ ] Original work, not under review elsewhere; preprint status checked against CA/UChicago policy

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue current-anthropology-skills   # from a clone of the AJS repository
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

- Submitting a Major Article-length manuscript as a Report, or vice versa
- Uploading a single PDF with figures embedded instead of `.doc`/`.rtf` text + separate TIFF/EPS
- Abstract over 200 words; references embedded in endnotes or not alphabetized
- Missing figure permissions; publishing images without consent
- No account of research ethics; assigning Wenner-Gren copyright over materials you don't control

## Output format

```
【Article type】Major Article (with / without commentaries) / Report / shorter format / discussion item (cap met? Y/N)
【Word count + abstract】within cap / ≤ 200? [Y/N]
【Files】single .doc/.rtf text + separate TIFF/EPS figures? [Y/N]
【References】CA Style Guide author-date + alphabetized? [Y/N]
【Ethics account】consent / IRB / heritage / anonymization present? [Y/N]
【Copyright】Wenner-Gren assignment rights confirmed? [Y/N]
【Next】await decision → curranthro-rebuttal on R&R or to write the CA✩ Reply
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — full pre-submission checklist for CA
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official CA / Wenner-Gren / UChicago Press URLs behind every fact in this pack
