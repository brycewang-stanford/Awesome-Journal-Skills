---
name: jel-submission
description: Use when running the final pre-submission preflight for a Journal of Economic Literature (JEL) proposal or full survey via the AEA ScholarOne portal — proposal vs. full-paper route, disclosure statements, the abstract limit and no-title-page rule, AEA data/code policy, and style-guide compliance. Final checks; it does not draft content.
---

# Submission Preflight (jel-submission)

## When to trigger

- "Submitting tomorrow" — last check before uploading a proposal or full survey to the AEA portal
- Unsure which route (proposal vs. full paper) and which files the portal expects
- Confirming JEL codes, disclosure statements, and style-guide compliance
- Verifying the AEA data/code policy obligations for a survey that discusses empirical work

## Process facts (检索于 2026-12-27；以官网为准 — re-confirm on the AEA JEL pages)

- **Publisher / venue.** JEL is published by the **American Economic Association (AEA)**, founded **1969**; it is the AEA's survey-of-record journal, distinct from JEP and AER. Submission is via the AEA's **ScholarOne Manuscripts** portal. The editor is **David H. Romer (UC Berkeley)** and the associate editor is **Marcella Alsan (Stanford)** — re-confirm the masthead on the AEA JEL page before relying. Most articles are commissioned; unsolicited ones are sometimes published. Unsolicited review essays and book reviews are not.
- **Two intake routes.** (1) **Proposal** — a sketch of **~10 pages (excluding references)** stating the contents, why the topic interests readers, and the main references to be covered; this is the efficient route. (2) **Full paper** — the journal also considers a complete survey; mechanics are the same as for a proposal. A **pre-proposal email to the editor** to test interest is welcomed (editor contact volatile — see `jel-proposal-and-commissioning`).
- **Disclosure (required).** Each (co)author must prepare a separate PDF titled **"Disclosure Statement"** covering financial conflicts of interest and, where applicable, IRB approval. It is required even when there is nothing to disclose. **Submissions without these are incomplete and will not be reviewed.** AEA disclosure policy applies.
- **Data & code.** The **AEA Data and Code Availability Policy** applies; for empirical work, simulations, or experiments that the survey itself reports, data and code go into a trusted repository **before acceptance**, and any limit on sharing the data must be noted at submission. (A pure survey reports no new data of its own; the obligation bites mainly on any original quantitative synthesis you contribute — see `jel-tables-figures`.)
- **JEL codes & keywords.** The style guide and submission guidelines mention neither, so they are not a stated requirement. Have codes ready in case the ScholarOne form asks (it could not be read for this pack) and for EconLit indexing — see `jel-classification-system`.
- **Style / format.** Follow the **AEA / JEL Style Guide** for manuscript formatting and references. The points most often missed: **no title page** (title and byline at the top of page one, with funding, acknowledgments, and IRB details in a first-page note); **abstract at most 150 words, 100 for review articles**; Roman-numeral section headings; footnotes, not endnotes; author-date citations; tables of **no more than 9 columns** with **no significance asterisks**. No length limit is stated for a full article.
- **Fees.** The JEL author pages mention **no submission fee**. That is silence, not a promise that it is free; check in ScholarOne and do not assert an amount.
- **Anonymity.** The pages do not say whether refereeing is single- or double-blind. The style guide puts the byline on page one, so leave the names in unless the journal asks for a blinded file.

## Preflight checklist

### Route & files
- [ ] Route chosen: proposal (~10pp excl. references) **or** full survey
- [ ] Proposal (if used) states: contents + why readers care + main references to be covered
- [ ] Manuscript/proposal formatted per the AEA/JEL Style Guide
- [ ] Pre-proposal email considered (test interest; confirm editor contact on the AEA page)

### Front matter
- [ ] **No title page**; title and byline at the top of page one; first-page note has funding, acknowledgments, IRB details, any RCT registration
- [ ] Abstract written in survey style, **100 words or fewer** (150 is the ceiling for articles)
- [ ] JEL classification codes chosen and verified, in case the portal asks (`jel-classification-system`)
- [ ] Tables: 9 columns or fewer, standard errors in parentheses, **no asterisks**

### Declarations (incomplete without these)
- [ ] Separate **"Disclosure Statement"** PDF per (co)author (financial COI; IRB where applicable)
- [ ] AEA data/code obligations met for any original quantitative content the survey reports
- [ ] Confirmed not under review elsewhere; AI not listed as an author (JEL's own policy page is silent on AI; JEP's bars AI authorship and asks for disclosure of AI use, so follow that)

### Volatile re-confirms
- [ ] Submission fee (if any), editor/contact, portal specifics, anonymity policy — re-checked on the AEA JEL pages (last read 2026-12-27)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jel-skills   # from a clone of the AJS repository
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

- Uploading a full draft cold when a ~10-page proposal would have de-risked the project
- Omitting the per-author Disclosure Statement (renders the submission incomplete)
- Asserting a submission fee or editor name from memory rather than the live AEA page
- Adding a title page, significance asterisks, or a 200-word abstract, all of which the JEL Style Guide rules out
- Treating the AEA data/code policy as irrelevant to a survey that reports its own quantitative synthesis

## Output format

```
【Route】proposal (~10pp) / full survey
【Proposal content】contents + reader interest + main references? Y/N (if proposal)
【Front matter】no title page; abstract ≤100 words; first-page note complete? Y/N
【JEL codes】chosen and verified, in case the portal asks? Y/N
【Disclosure】separate PDF per (co)author prepared? Y/N
【Data/code】AEA policy obligations met for any original synthesis? Y/N
【Volatile re-confirms】fee / editor / portal / anonymity checked on AEA page? Y/N
【Next step】submit via AEA ScholarOne → jel-editor-strategy for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — 8-section pre-submission self-check
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official AEA/JEL URLs behind every fact
