---
name: jpam-submission
description: Use when running the final pre-submission preflight for the Journal of Policy Analysis and Management (JPAM) via Wiley Authors — article-type selection, anonymized preparation, the APPAM membership-or-fee requirement, abstract/format, ORCID, data-availability statement, and declarations. Final checks; it does not draft content.
---

# Submission Preflight (jpam-submission)

The last check before pressing submit through **Wiley Authors**. JPAM is
**double-blind**, so the most common avoidable failure is an under-anonymized manuscript — and unlike most journals, JPAM
requires **APPAM membership or a paid submission fee** before a paper is considered. Verify volatile
specifics on the official author page before relying on them (检索于 2026-12-27；以官网为准). As of
**2026-12-27**, **Erdal Tekin** (American University) is the sitting Editor-in-Chief and the fee
schedule below (non-member USD 100 / USD 40 student) is current on the APPAM JPAM Authors page;
re-verify before submission.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Wiley Authors expects
- Confirming anonymization, the fee/membership requirement, and the data-availability statement

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** Association for Public Policy Analysis and Management (APPAM) / **Wiley**.
- **Portal:** **Wiley Authors** (`authors.wiley.com/journal/PAM`). Some older JPAM pages still point to
  ScholarOne or Editorial Express; do not start a submission there.
- **Review model:** **double-blind** — anonymize the manuscript and supply a **separate title page file**.
  The title page carries co-author details and the data availability, funding, conflict-of-interest and
  ethics statements that apply.
- **Article types:** Feature Research Articles, Methods for Policy Analysis, Policy Retrospectives (review
  and synthesis; review process not stated), Point/Counterpoint (**invited**, not peer-reviewed), Policy
  Insights (**open to submissions**, not peer-reviewed), Book Reviews.
- **Membership-or-fee:** APPAM members submit free with no submission cap; non-members pay a
  **submission fee** (**USD 100 professionals / USD 40 students**) per manuscript, with **no refunds** and **no fee for
  resubmission**. The student rate applies only if **all co-authors are current students**, with IDs for
  all of them. Upload the membership proof, fee receipt or approved waiver with the manuscript; **waivers** cover economically disadvantaged countries / financial hardship via
  info@appam.org.
- **Abstract / length:** no feature-article or abstract word limit was found on an official page. Policy
  Insights has a maximum of **3,000 words**, with no regression tables or equations in the main text.
- **Style:** author-date; **APA 7th edition** with the exceptions in the JPAM Style Guide (2022). The current
  author page names the **Chicago Manual of Style** as default for issues it does not cover, so check the live
  page before final formatting. Have an ORCID iD ready.
- **AI use:** disclose any AI-assisted technology, what was used and how, **in the initial submission**, in
  the Acknowledgements or notes (keep identifying details out of the anonymized file).
- **Data and code:** publication is **contingent on complete replication materials** in a public repository,
  with a read-me (see `jpam-transparency-and-data`).

## Preflight checklist

### Type & length
- [ ] Article type chosen; peer-review status understood (Feature vs. non-reviewed types)
- [ ] Abstract states question + policy + design + finding + implication
- [ ] Policy Insights only: ≤ 3,000 words, no regression tables or equations in the main text

### Anonymity (double-blind)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] Self-references neutralized ("as shown in…"), funding/IRB identifiers removed from the main file
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate (non-anonymous) title page prepared as a distinct file

### Fee / membership & metadata
- [ ] APPAM membership current **or** submission fee paid **or** approved waiver in hand
- [ ] Student rate used only if **all** co-authors are students (IDs for each)
- [ ] **ORCID iD** ready
- [ ] Figures/tables self-contained and accessible (see `jpam-tables-figures`)

### Compliance & files
- [ ] Ethics / IRB / human-subjects compliance stated as needed
- [ ] Original work; preprint status checked against Wiley policy
- [ ] AI-assisted technology disclosed, if used
- [ ] **Data-availability statement** on the title page; replication package staged (see `jpam-transparency-and-data`)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jpam-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks anonymity)
- Forgetting the **membership-or-fee** step and having the submission held or returned
- Sending a full research paper to the non-reviewed Point/Counterpoint (invited) or Policy Insights sections
- Leaving the replication package for later: publication is contingent on it
- Following older ScholarOne or Editorial Express instructions instead of Wiley Authors

## Output format

```
【Type】Feature / Methods / Retrospective / Policy Insights / (invited) Point/Counterpoint — peer-reviewed? [Y/N]
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Abstract】states finding + implication? [Y/N]
【Fee / membership】member / fee paid / waiver? [which]
【ORCID + data-availability statement】[Y/N]
【Repro package】staged (see jpam-transparency-and-data)? [Y/N]
【Next】await decision → jpam-rebuttal on R&R
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — the full pre-submission checklist as a worksheet
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official JPAM / APPAM / Wiley URLs behind every fact
