---
name: jde-submission
description: Use when running the final pre-submission preflight for the Journal of Development Economics (JDE) via Editorial Manager — route selection, single-anonymized review, USD 50 submission fee, replication readiness, language consistency, and route-specific length caps. Final checks; it does not draft content.
---

# Submission Preflight (jde-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Editorial Manager
- Unsure which files and metadata Editorial Manager expects
- Confirming the chosen route's limits (full-length / short-paper / pre-results) are met
- Checking the replication package, declarations, and language consistency

## Process facts (re-verified 2026-11-24; editors and data policy 2026-12-28; re-confirm volatile items on the official page)

- JDE is published by **Elsevier** and submitted through **Editorial Manager**. It is the **leading field
  journal in development economics**, edited by Co-Editors-in-Chief **Lorenzo Casaburi**
  (University of Zurich, from 1 November 2026) and **Karen Macours** (Paris School of Economics) — checked 2026-12-28 (A. Foster is no longer Editor-in-Chief); re-confirm on the ScienceDirect editorial-board page before naming them in a cover letter.
- Review is **single-anonymized** (referees know the author; the author does not know referees).
  **Do not anonymize** the manuscript as if it were double-blind unless the current guidance changes.
- A **USD 50 non-refundable submission fee** applies to original manuscripts (**USD 25** for full-time students;
  waived for corresponding authors in low- and middle-income economies per the AEA country designation, via a
  discount code from Elsevier support). Open access is optional and charged only after acceptance; the current
  APC is **USD 4,400** excluding taxes (as captured 2026-10-17).
- **Submission cap:** no more than **three papers per author within any 12-month period**.
- **Replication readiness:** data, programs, and computational details can be requested **at the review
  stage**, so the package must be ready at submission (see jde-replication-and-data-policy).
- **Abstract and metadata (regular articles):** abstract ≤ **250 words**, **1–7** English keywords, up to **6** JEL codes.
- **Highlights (required):** a separate editable file with "highlights" in its name, **3–5 bullets** of at most **85 characters** each including spaces.
- **Data availability statement (required):** given during the online submission. Elsevier **Option C** applies: deposit, cite and link the data, or explain why they cannot be shared.
- **Generative AI:** if it was used to prepare the manuscript, declare it at first submission in a section before the references; AI tools cannot be authors.
- **Source files:** editable Word or LaTeX files are required; a PDF is not an acceptable source file.
- **Language:** the manuscript must be in **either American or British English, not a combination**. References may be in **any consistent style** at submission (JDE applies its style at the proof stage), with author-date citations.

## Route-specific limits

- **Full-length:** no length limit seen in the current pages. The January 2024 Guide said a submission "should not exceed 60 pages (including figures/tables/schemes/references)"; confirm on the live Guide before going over. An extensive online appendix is common (practice, not a JDE rule).
- **Short-paper (limited-revision):** ≤ **6,000 words**, ≤ **5 exhibits**, online appendix ≤ **20 pages**, self-contained.
- **Pre-results review (Stage 1):** proposal ≤ **60 pages**, abstract ≤ **150 words**, cover page with JEL codes, hypotheses, statistical analysis plan, **power analysis**, and ethics/funding/conflict disclosures.

## Preflight checklist

### Route & format
- [ ] Route chosen (full-length / short-paper / pre-results) and its caps met
- [ ] References in a **consistent** author-date style (house style applied at proof stage)
- [ ] Tables/figures numbered, called out in order, with self-contained notes
- [ ] Online appendix attached (≤ 20 pp for short-paper)
- [ ] Abstract ≤ 250 words (Stage 1 proposal ≤ 150), 1–7 keywords, up to 6 JEL codes
- [ ] Highlights file: 3–5 bullets, ≤ 85 characters each
- [ ] Editable Word/LaTeX source files ready

### Language & declarations
- [ ] **One** consistent English variant (US or UK), not mixed
- [ ] Conflict-of-interest, funding, and ethics/IRB disclosures prepared
- [ ] Data availability statement ready for the submission form
- [ ] Generative-AI declaration placed before the references, if AI was used
- [ ] Confirmed the paper is not under review elsewhere
- [ ] Within the **three-per-12-months** submission cap
- [ ] **USD 50 submission fee** budgeted and payment screen re-checked

### Replication & files
- [ ] Replication package submission-ready (master script + README + pinned versions + seeds)
- [ ] If data cannot be shared: editors notified **at submission** (cover letter) and the access path documented
- [ ] Experimental papers: original instructions in full as an appendix, and any pilot described
- [ ] Cover letter (concise: development question, design, headline result, route)
- [ ] Mendeley Data / repository deposit staged for the accepted stage, or restriction explanation ready

### Content sanity
- [ ] Abstract states the finding with a magnitude in welfare units (see jde-writing-style)
- [ ] Identification diagnostics complete (see jde-identification-strategy, jde-data-analysis)
- [ ] No over-claiming beyond what the design supports

## Desk-screen risks to clear before submitting

JDE states that it pre-screens for fit, contribution and methodological rigor. The rows below are this pack's working list, not JDE's published desk-reject criteria.

| Failure at the desk                                       | Preflight catch                                                |
|-----------------------------------------------------------|----------------------------------------------------------------|
| No first-order development stake — generic micro on LMIC data | Confirm the development mechanism is the point (see jde-topic-selection) |
| Short-paper track over 6,000 words or 5 exhibits          | Hard-count words and exhibits before route selection           |
| Mixed US/UK English across the manuscript                  | One-pass spelling sweep for a single consistent variant        |
| Causal claim on OLS + controls, undefended                 | Identification diagnostics complete before submitting          |
| Replication package not staged (can be requested in review)| Master script + README + seeds ready at submission, not later  |
| Fourth submission inside a 12-month window                 | Track the three-per-12-months cap across co-authored papers    |

## Worked preflight vignette (illustrative)

Hypothetical: a cluster-randomized health-information experiment, sharp single result, draft at 5,400 words with 4 exhibits.

- **Route:** fits the **short-paper** track — under both the 6,000-word and 5-exhibit caps, self-contained, online appendix at ~14 pages (under the 20-page cap, *illustrative*).
- **Preflight hits:** the manuscript was anonymized as if double-blind — un-anonymize, since review is single-anonymized; nobody had budgeted the USD 50 submission fee — arrange it before filing.
- **Go/no-go:** replication package regenerates all 4 exhibits from `run_all`; COI/IRB disclosures attached; within the 3-per-12-months cap → cleared to submit.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jde-skills   # from a clone of the AJS repository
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

- Anonymizing as double-blind when JDE review is single-anonymized
- Sending a long paper to the short-paper track (it caps words and exhibits)
- Submitting without a review-ready replication package (it can be requested during review)
- Mixing US and UK English; forgetting the USD 50 submission fee
- Exceeding the three-submissions-per-12-months cap

## Output format

```
【Route】full-length / short-paper / pre-results (caps met? Y/N)
【Review model】single-anonymized — manuscript handled accordingly? [Y/N]
【Language】consistent US or UK English? [Y/N]
【Replication package】review-ready? [Y/N]
【Declarations】COI / funding / ethics prepared? [Y/N]
【Fee】USD 50 submission fee ready? [Y/N]
【Submission cap】within 3-per-12-months? [Y/N]
【Next step】await decision → jde-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — data sources and Stata/R/Python packages for development empirical work
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official JDE URLs behind every fact in this pack
