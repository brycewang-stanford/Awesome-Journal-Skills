---
name: ijoc-submission
description: Use when running the final pre-submission preflight for an INFORMS Journal on Computing (IJOC) submission via ScholarOne — page limit, LaTeX template, review-mode (blinding) check, technical-area choice, and the GitHub code/data deposit. Final checks; it does not draft content.
---

# Submission Preflight (ijoc-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ScholarOne
- Unsure which files, area, and declarations the IJOC submission expects
- Confirming the **25-page limit**, the LaTeX template, and the current blinding rule are met
- Preparing (or stubbing) the **IJOC GitHub Software and Data Repository** deposit

## Process facts (source map refreshed 2026-12-27 from archived official pages; re-confirm live)

- IJOC is the **INFORMS** journal at the **OR/MS ↔ computer-science** interface; content is hosted on **INFORMS PubsOnline**. Submission is through **ScholarOne Manuscripts** at `mc.manuscriptcentral.com/ijoc`, a six-step process.
- **Technical area:** you select one of the journal's areas (**nine** listed in March 2026, although the guidelines still say ten); the **Area Editor** judges suitability and **desk-rejects roughly 40%** (editor's note, 2025), then assigns an associate editor whose identity is **not disclosed** to authors.
- **Review model: official pages conflict (待核实).** The IJOC ethics page and the INFORMS peer-review page announce **double-anonymous** review from **2026-01-01**; the submission guidelines (snapshot 2026-02-26) still say single-blind with all authors and institutions on the title page. Check the live page and the ScholarOne prompts, and ask the editorial office if they disagree. Prepare both an anonymized main document and a separate title page.
- **Length policy (effective May 2025):** main manuscript **≤25 pages including abstract, all references, tables, and figures**, plus up to **10 pages of appendices**, packaged as an online supplement if longer than 2 pages. An exception needs the area editor's agreement and a note in the cover letter. Code/data are hosted on GitHub and excluded from the page count.
- **Abstract:** **≤300 words, non-technical language, no formulas or mathematical notation.**
- **Cover letter: required.** Say why IJOC fits (related IJOC papers help) and why you chose the area; disclose any earlier proceedings version.
- **Keywords:** three to five, entered in ScholarOne Step 3. The submitting author needs an ORCID iD.
- **Generative AI:** INFORMS requires disclosure in the acknowledgements (tool and role); AI tools cannot be authors.
- **Resubmission:** a paper IJOC rejected may not return without written permission from the area editor or the Editor-in-Chief.
- **Format:** single-column, **1.5-spaced, 12-point font, 1-inch margins, no footnotes**; **LaTeX strongly preferred** (`JOC-template.tex` in the Author Portal); MS Word accepted; PDF for the main document.
- **Editor-in-chief:** **Andrea Lodi** (Cornell Tech / Technion), effective 2026-01-01, succeeding Alice E. Smith; per the INFORMS announcement and 2026 masthead (检索于 2026-12-27；投稿前以官网为准).
- **Open access:** optional INFORMS Open Option, **US$3,150** (search rendering of the live guidelines, 2026-12-27; US$3,000 in the February 2026 snapshot), assessed at production (not a submission fee); standard publication has no APC.

## Preflight checklist

### Format & length
- [ ] Single-column, **1.5-spaced**, **12pt**, **1-inch margins**; no footnotes; pages numbered
- [ ] Main paper **≤25 pages** incl. abstract/references/tables/figures; appendices **≤10 pages** (over 2 pages → online supplement)
- [ ] **Abstract ≤300 words, no formulas**; covers questions/challenges → methodology/results → importance
- [ ] LaTeX `JOC-template.tex` used (or compliant Word); main document as PDF
- [ ] Algorithms as numbered pseudocode; equations numbered; notation defined once
- [ ] No significance asterisks (pack style advice, not a journal rule); statistical comparisons reported in text/profiles

### Area, files & ScholarOne
- [ ] One **area** from the ScholarOne list chosen to match the *method*; choice explained in the cover letter
- [ ] Current blinding rule confirmed on the live page or in ScholarOne; anonymized main document and separate title page both ready
- [ ] Cover letter (required); supplemental files (long proofs, extra tables) designated as supplements
- [ ] Conflict-of-interest disclosure and ethical certifications completed in the six-step form

### Reproducibility deposit (IJOC GitHub)
- [ ] Repo started from the template `github.com/INFORMSJoC/2019.0000`; placeholders → manuscript ID
- [ ] Root files present: **README.md** (with `## Cite` first subheading), **LICENSE**, **AUTHORS**
- [ ] `src/ data/ scripts/ results/ docs/` organized; dependencies pinned (`requirements.txt`/`Manifest.toml`)
- [ ] README replication path regenerates each table/figure; results match the manuscript
- [ ] Aware that acceptance snapshots a tag `vXXXX.YYYY` and mints a code DOI `…​.cd`

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue informs-journal-on-computing-skills   # from a clone of the AJS repository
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

- Submitting to a technical area that mismatches the method → fast Area-Editor desk reject
- Assuming either blinding rule without checking: official pages disagree on whether the 2026 move to double-anonymous review is in force
- Exceeding 25 main pages by leaving full proofs and raw result tables in the body
- A formula in the abstract, or significance asterisks in tables
- Treating the GitHub deposit as an after-acceptance chore; arriving with no reproducible artifact
- Mistaking the Open Option charge for a required submission fee

## Output format

```text
【Format】1.5-spaced / 12pt / 1-in margins / ≤25pp main (+≤10 appendix)? [Y/N]
【Abstract】≤300 words, no formulas? [Y/N]
【Area】from the current list, matched to method, explained in cover letter? [area]
【Blinding】current rule confirmed; matching main document and title page ready? [Y/N]
【Exhibits】no significance asterisks; tests in text/profiles? [Y/N]
【Deposit】template/README+Cite/LICENSE/AUTHORS/scripts ready? [Y/N]
【Next step】submit via ScholarOne → ijoc-review-process for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
