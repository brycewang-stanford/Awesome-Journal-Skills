---
name: jleo-submission
description: Use when running the final pre-submission preflight for a Journal of Law, Economics, and Organization (JLEO) manuscript via the Editorial Express portal — files, anonymization, format, disclosures, and data-policy readiness for the Oxford University Press journal. Final checks; it does not draft content.
---

# Submission Preflight (jleo-submission)

## When to trigger

- "Submitting tomorrow" — last check before uploading to the Editorial Express portal
- Unsure which files and declarations JLEO's submission system expects
- Confirming format, anonymization, and house style are JLEO-compliant
- Confirming the paper is data-policy- and COPE-ready should it advance

## Process facts (检索于 2026-12-27；以官网为准 — re-confirm on academic.oup.com/jleo/pages/Submission_Online, which holds the substantive instructions; General_Instructions is a near-empty stub)

- JLEO is published by **Oxford University Press**; founded **1985 by Oliver E. Williamson and Jerry L. Mashaw**; triannual; Print ISSN **8756-6222**, Online ISSN **1465-7341**. Editor-in-Chief: **Andrea Prat** (Columbia), confirmed current as of **2026-12-27** (re-verify before submission).
- **Submission portal:** manuscripts are submitted through **Editorial Express** (editorialexpress.com/jleo), not ScholarOne or Editorial Manager. Upload a **PDF**: the portal accepts PDF only, although the OUP page also mentions Word and RTF.
- **Submission fee: USD 100**, non-refundable, for new manuscripts, paid by PayPal inside Editorial Express; **no fee for invited revisions**. Papers whose authors are *all* from countries on OUP's developing-country lists A and B are exempt.
- **Publication ethics:** JLEO is a **COPE** member and follows OUP's conflict-of-interest policy; editors recuse on conflicts. Only **exclusive submissions** are considered (no simultaneous submission elsewhere); AI cannot be listed as an author (per OUP policy).
- **AI use:** the JLEO pages read state no author rule, but [OUP's policy for its journals](https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors) applies (read 2026-12-28): disclose generative-AI use at initial submission in the cover letter and the Acknowledgements (kept out of the anonymized file); spelling or grammar correction and reference formatting are exempt.
- **Review model: double-anonymized**, per the journal's "Why publish" page. The submission page gives no anonymization instructions, so remove author names, acknowledgments and identifying self-citations from the PDF yourself.
- **Abstract: not more than 150 words.** **JEL codes** should be provided on submission. **No manuscript length limit and no keyword rule** are stated.
- **Style:** a manuscript need not follow the style sheet at submission, but must include footnotes and a reference list; double-space everything, 1¼-inch margins. Accepted papers follow the sheet: *Chicago Manual of Style* (15th ed.), author-date citations in text, cases and statutes in **Bluebook** form, footnotes grouped after the text.
- **Alt text** for every figure, under its caption in the main file, preceded by "Alt text:".
- **Data:** release is a condition of publication; tell the editor at submission if data are proprietary or confidential (see `jleo-replication-package`). Experimental papers include the original instructions as an appendix at submission.
- **Disclosure:** funding sources are named (or stated as none) during submission; if the paper focuses on a court case, any author involvement in it is declared in a title-page footnote.
- **Colour figures in print** cost USD 600 each (May 2023 archive); online colour is not mentioned. **Open access** is optional and carries a charge after acceptance unless your institution has a Read and Publish agreement; the amount is 待核实 (OUP's "Charges, licences, and self-archiving" page gives it through a lookup form and a spreadsheet that could not be opened on 2026-12-28; use the form there).

## Preflight checklist

### Format & front matter
- [ ] Manuscript as **PDF**, double-spaced including footnotes and references, 1¼-inch margins; pages numbered
- [ ] Title, abstract (**≤150 words**), and JEL codes present
- [ ] Review is double-anonymized: author identifiers, acknowledgments, and identifying self-citations removed; a separate title page prepared
- [ ] Footnotes and a complete reference list included (house style is required only on acceptance)

### Exhibits & content
- [ ] Tables/figures legible; the institutional comparison readable from each exhibit; notes self-contained
- [ ] Standard errors / confidence intervals reported on every estimate; clustering stated
- [ ] Online appendix prepared for supplementary material, kept separate from the main paper

### Files, policy & declarations
- [ ] All required files staged for the Editorial Express upload (manuscript, title page, appendix, any cover letter)
- [ ] Replication package buildable (jleo-replication-package); proprietary or confidential data flagged to the editor; experimental instructions attached if applicable
- [ ] Disclosure / conflict-of-interest statement per OUP/COPE policy; funding sources listed
- [ ] USD 100 submission fee ready (PayPal), or all-author country exemption confirmed
- [ ] Confirmed not under review elsewhere; AI not listed as an author
- [ ] A short cover letter stating the institutional/organizational contribution and why JLEO

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jleo-skills   # from a clone of the AJS repository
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

- Assuming ScholarOne/Editorial Manager — JLEO uses **Editorial Express**; uploading to the wrong system stalls the paper
- Uploading a PDF that still names the authors — review is double-anonymized
- Quoting a fee, word limit, or citation style from memory rather than the live JLEO pages
- Treating the replication package as an afterthought, then scrambling at revision
- A cover letter that does not state the organization/PPE payoff distinguishing JLEO from JLE

## Output format

```text
【Portal】Editorial Express upload ready (correct files/types)? [Y/N]
【Format & front matter】title/abstract (≤150 words)/JEL + footnotes and reference list? [Y/N]
【Blinding】MS anonymized for double-anonymized review? [Y/N]
【Exhibits】SEs/CIs reported, notes self-contained, appendix separate? [Y/N]
【Data policy】replication package buildable + DAS drafted? [Y/N]
【Declarations】disclosure/COI done; not under review elsewhere; no AI author? [Y/N]
【Next step】submit via Editorial Express → jleo-rebuttal after the decision
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official OUP/JLEO URLs and volatile facts
