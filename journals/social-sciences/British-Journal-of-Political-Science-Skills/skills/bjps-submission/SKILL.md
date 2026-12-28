---
name: bjps-submission
description: Use when running the final pre-submission preflight for the British Journal of Political Science (BJPS) — format selection, double-blind anonymization, word/abstract caps, Cambridge (Harvard author-date) house style, ORCID, and declarations. Final checks; it does not draft content.
---

# Submission Preflight (bjps-submission)

The last check before pressing submit. BJPS is **double-blind**, so the single most common avoidable
failure is an under-anonymized manuscript. Verify volatile specifics on the official Cambridge/BJPS
page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata the portal expects
- Confirming the chosen format's caps are met and the manuscript is properly anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** **Cambridge University Press** (BJPS / BJPolS). Associated with the British
  Academy; awards the Brian Barry Prize.
- **Portal:** Editorial Manager (`editorialmanager.com/bjpols`; confirmed on the Cambridge
  "Submitting your materials" page 2026-12-27).
- **Review model:** **double-blind** — anonymize the manuscript. A separate title page is
  Cambridge's general advice; the journal's own pages do not mention one (see Declarations).
- **Formats:** **Research Articles** (generally 4,000–10,000 words; longer only "in exceptional
  circumstances"), **Letters** (up to 4,000 words), **Comments** (occasional replies to BJPS pieces).
  Everything counts — notes, tables, captions, abstract — **except the appendix and the bibliography**.
- **Abstract:** **≤ 150 words** (required for all article types), plus **5–7 keywords**.
- **Style:** in-text **author-date** citations with a **"Cambridge A"** reference list (the journal's name
  for its Harvard-type format).
- **Manuscript prep:** double spacing, ≥ 12-point type, margins per the style guide; accepted in
  **MS Word or LaTeX**.
- **ORCID:** **required** for the corresponding author at submission.
- **Declarations:** the journal asks for **competing-interests** ("The author(s) declare none" if none) and
  **funding** declarations under their own headings at the back of the manuscript; data-availability and
  ethics statements are listed as optional. Cambridge's linked anonymising guide says to keep funding,
  acknowledgements and disclosures out of the file reviewers see, so put any identifying wording on the
  title page and ask the editorial office (`bjpols@cambridge.org`) if unsure.
- **AI use:** declare any AI use that generated text or images (translation included) or analysed data —
  tool, version, dates, how used — in the acknowledgements or a footnote, the methods, or the figure
  caption. AI help with drafting must also be noted in the **cover letter** and the
  Acknowledgements (omitting it "may lead to disqualification"); basic spelling/language
  checks are exempt. AI cannot be an author.
- **Preregistration:** encouraged. If you mention preregistered hypotheses you must link proof that
  registration preceded analysis (OSF or EGAP preferred); an anonymized PDF plus the non-anonymized link
  for the editor is accepted.
- **Preprints:** allowed anywhere at any time, including before submission.
- **Fee:** the fees page lists no submission fee. BJPS is **wholly Gold Open Access** (re-verified
  2026-12-27): accepted Articles and Letters carry an APC of **£2,610 / US $3,655** (plus tax), commonly
  covered by institutional agreements or the Cambridge Open Equity Initiative; any other corresponding
  author can request a discount or full waiver after acceptance. **Comments carry no APC.**

## Preflight checklist

### Format & length
- [ ] Format chosen and its word range met (Article 4,000–10,000 / Letter ≤ 4,000), counting everything
      but the appendix and bibliography
- [ ] Abstract ≤ 150 words, states question + approach + finding; **5–7 keywords**

### Anonymity (double-blind)
- [ ] No author names, affiliations, acknowledgments, or **funding notes** in the manuscript
- [ ] No links to personal/university websites; no obvious self-references ("as we showed in…")
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Anonymized pre-analysis plan / OSF link if preregistration is referenced
- [ ] Separate (non-anonymous) title page prepared as a distinct file (Cambridge's general advice; the journal's own pages do not mention one)

### Format & metadata
- [ ] In-text author-date citations; **Cambridge A** reference list, consistent and complete
- [ ] MS Word or LaTeX file; double-spaced, ≥ 12-point, correct margins
- [ ] Corresponding-author **ORCID** ready (required)
- [ ] Figures/tables self-contained, sized to Cambridge's box at ≥ 300 dpi (see `bjps-tables-figures`)

### Compliance & files
- [ ] Ethics / consent / human-subjects compliance addressed
- [ ] Competing-interests and funding declarations written; nothing identifying left in the reviewer file
- [ ] AI use declared (and noted in the cover letter) if it went beyond basic language checks
- [ ] Original work; preprint status checked against Cambridge preprint policy
- [ ] Replication data + code staged for the **BJPolS Dataverse** at acceptance
      (see `bjps-transparency-and-data`)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue british-journal-of-political-science-skills   # from a clone of the AJS repository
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

- Leaving author identifiers, funding notes, or website links that break anonymity
- Abstract over 150 words, or missing the 5–7 keywords
- Sending a long paper to the Letter format (or vice versa)
- Using a non-author-date citation style or mixing styles
- Budgeting for a submission fee that is not charged (none listed as of 2026-12-27); note BJPS is now wholly Gold OA, so accepted Articles/Letters carry an APC unless covered by an agreement or waiver

## Output format

```
【Format】Research Article / Letter / Comment (caps met? Y/N)
【Anonymized】text + self-refs + funding + file metadata clean? [Y/N]
【Abstract】word count (≤150) + 5–7 keywords
【Declarations】competing interests + funding + AI use handled? [Y/N]
【Author-date (Cambridge A) + MS Word/LaTeX + ORCID】[Y/N]
【Repro package】staged for BJPolS Dataverse? [Y/N]
【Next】await decision → bjps-rebuttal on R&R
```

## Supplementary resources

- [`./templates/checklist.md`](./templates/checklist.md) — copy-paste submission preflight checklist
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official BJPS URLs behind every fact in this pack
