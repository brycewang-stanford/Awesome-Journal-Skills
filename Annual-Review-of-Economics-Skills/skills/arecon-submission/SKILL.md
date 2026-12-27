---
name: arecon-submission
description: Use when running the final delivery preflight for a commissioned Annual Review of Economics (ARE) review via the Annual Reviews production system — the 150-word abstract, the assigned length, the generative-AI rule, name-and-year references, figure permissions, and the transparency/reproducibility of any meta-analysis the review itself contains. Final checks; it does not draft content.
---

# Delivery Preflight (arecon-submission)

## When to trigger

- "Delivering soon" — last check before handing the commissioned review to Annual Reviews
- Unsure which files, declarations, and permissions the production system expects
- Confirming reference style, format, and figure specs are Annual Reviews-compliant
- Verifying transparency obligations for any quantitative synthesis (meta-analysis) the review itself reports

## Process facts (检索于 2026-12-27；以官网为准 — re-confirm on the Annual Reviews author pages)

- **Publisher / venue.** ARE is published by **Annual Reviews** (nonprofit), founded **2009**, as an **annual volume**; it is a **review series**, distinct from JEL (AEA survey of record), JEP (non-technical), and Handbook chapters. Articles are **commissioned by the Editorial Committee**; there is **no cold-submission portal for unsolicited manuscripts** — the Production Editor sends you an upload link before the due date (email or FTP also works).
- **Open access and fees.** Annual Reviews charges **no author fees**. Under **Subscribe-to-Open (S2O)** each volume is opened (CC BY-NC-ND) only if enough institutions subscribe; otherwise it stays paywalled. The 2023–2025 volumes were opened, and the 2026 articles are labelled open access. If your funder requires open access, ask the Production Editor about your volume.
- **Generative AI (read before drafting).** AI should **not** generate the outline or the first draft, text or figures. It may be used to check completeness and improve readability. Acknowledge **any** use in an Acknowledgments section, and check that every cited reference exists and says what you claim. Annual Reviews runs **every** submission through an AI-text detector.
- **Disclosure (required).** Each author signs a **disclosure-of-bias form after acceptance**, covering affiliations, funding, holdings, and similar ties; potential conflicts are printed in the article. The author handbook also asks you to mention any financial interest when you submit. Funding goes in the Acknowledgments. The submitting author enters each author's contributions at submission.
- **Reproducibility of the review itself.** A pure review reports no new data. The transparency obligation bites on **your systematic coverage** (a documented, near-PRISMA-style account of how the literature was searched and selected, from `arecon-literature-synthesis`) and on **any meta-analysis you contribute** — its data and code should be reproducible and deposited, with a data-availability statement. Annual Reviews asks for that statement "when appropriate".
- **Reference & format style.** Economics uses the Annual Reviews **name-and-year (Harvard) style**: (Allen et al. 2009, Zhang 2010) with no comma before the year, an ampersand for two authors, an alphabetical list with abbreviated journal titles. The checklist asks authors to **format references to journal specifications**; EndNote and LaTeX style files are on the author page. The Production Editor sets the **maximum number of references**. Avoid citing work that is not peer reviewed where you can; when you must, say that it is unpublished.
- **Figures / permissions.** One editable or vector file per figure plus a PDF of all figures; maximum 6.33 × 7.66 in; lettering 7–9 pt; color is free. Obtain (and pay for) permission for any reproduced exhibit **before** submitting.
- **Length / abstract limits.** Abstract **150 words maximum**; **up to 6 keywords**. Article length is **assigned in your letter of invitation**, figures and tables included, so there is no public number. Recent Volume 18 (2026) articles ran 22–33 typeset pages; the online Article Length Estimator converts a Word draft.

## Preflight checklist

### Article & files
- [ ] This is a **commissioned/invited** article delivered in the invited-article workflow (not a cold submission)
- [ ] Manuscript within the length and reference count assigned by the editors
- [ ] References in name-and-year style, complete, and each one checked to exist; unpublished items labelled as such
- [ ] Title page: title, all authors' affiliations and e-mails, running title (≤40 characters), up to 6 keywords; abstract ≤150 words in review style
- [ ] Optional elements considered: Summary Points, Future Issues (up to 8 each), sidebar (50–200 words)
- [ ] Editable text, separate figure files, and a full PDF ready; figures meet current specs; reproduced exhibits have permission and attribution

### Transparency
- [ ] Systematic-coverage account documented (search strategy, inclusion/exclusion) — near-PRISMA where applicable
- [ ] Any meta-analysis the review reports: data + code reproducible and depositable

### Declarations
- [ ] Conflict-of-interest / potential-bias disclosure prepared per Annual Reviews policy
- [ ] Funding sources stated
- [ ] AI not listed as an author, not used to write the outline or first draft, and any other use noted in the Acknowledgments

### Volatile re-confirms
- [ ] Reference style, figure specs, disclosure and AI rules, S2O/OA status — re-checked on the Annual Reviews author pages (last read 2026-12-27)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue annual-review-of-economics-skills   # from a clone of the AJS repository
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

- Treating ARE like a journal with a cold-submission portal — it is invited; deliver through the commissioned workflow
- Treating S2O open access as a pay-to-publish APC (it is not author-funded under S2O)
- Letting an AI tool write the outline or first draft, or using one without acknowledging it
- Delivering numbered references, or references never checked to exist
- Omitting the conflict-of-interest / bias disclosure Annual Reviews requires
- Asserting a length limit, fee, or editor name from memory rather than the live author pages
- Delivering a meta-analysis with no reproducible data/code, or a systematic review with no documented search

## Output format

```text
【Article type】commissioned/invited review (not cold submission)? Y/N
【Length】within the length and reference count in the invitation? Y/N
【References】name-and-year style, complete, each verified to exist? Y/N
【Abstract + front matter】≤150-word review-style abstract, ≤6 keywords, affiliations? Y/N
【AI】not used for outline/first draft; other use acknowledged? Y/N
【Transparency】coverage account documented; meta-analysis (if any) reproducible? Y/N
【Disclosure】COI / bias disclosure + funding prepared? Y/N
【Figures】specs met; permissions secured? Y/N
【Volatile re-confirms】length / style / OA / disclosure checked on Annual Reviews pages? Y/N
【Next step】deliver to Annual Reviews → arecon-review-process for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Annual Reviews URLs and volatile facts
