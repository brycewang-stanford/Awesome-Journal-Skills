---
name: jbes-submission
description: Use when running the final pre-submission preflight for the Journal of Business & Economic Statistics (JBES) — files, the data-and-code supplement, declarations, and the cover letter for a multi-Co-Editor methods journal. Final checks; it does not draft content.
---

# Submission Preflight (jbes-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit
- Unsure which files JBES expects at initial submission
- Confirming the data/code supplement and declarations are ready
- Drafting the cover letter for a multi-Co-Editor journal

## Process facts (verified 2026-12-27)

- JBES is published by **Taylor & Francis on behalf of the American Statistical Association (ASA)**; it
  is offered as **Open Select** / hybrid open access.
- Current Joint Editors are **Yingying Fan**, **Michael Kolesár**, and **Dacheng Xiu** per the official
  T&F search snippet; target the cover letter accordingly (see jbes-review-process).
- **Submission fees start on January 6, 2027** (T&F journal page, search rendering 2026-12-27). The amount
  is not confirmed (待核实): the page it links to could not be read, and T&F and ASA searches on 2026-12-28 gave no amount. T&F fees are non-refundable and are not
  charged again for an invited revision.
- **Length:** a typical paper has no more than **35 pages**, including abstract, tables, references and
  figures. Accepted papers rarely exceed 30 double-spaced pages. (JBES instructions, archive snapshot 2022-10-08.)
- **Abstract:** at most **200 words**. **Key words:** three to five.
- **Review:** **double-anonymous**. Upload one anonymous PDF and one PDF with author details.
- **Format:** 12-point, fully double-spaced, letter-size pages, one-inch margins; ASA author-date references;
  tables and figures in the body. (ASA Style Guide, April 2025, and the 2022 instructions.)
- **Submission site:** the T&F Submission Portal, reached from the JBES home page (snapshot 2025-07-11).
- The live T&F instructions page refuses automated reads. Open it in a browser and confirm the fee amount and
  the page limit before filing.

## Preflight checklist

### Files & format
- [ ] At most 35 double-spaced pages, all included; abstract at most 200 words; three to five key words
- [ ] Theorems precise and self-contained; heavy proofs in an appendix
- [ ] Tables/figures numbered, called out in order, with self-contained notes (see jbes-tables-figures)
- [ ] References in ASA author-date style
- [ ] Two PDFs: an anonymous one (names, affiliations, acknowledgments, funding and PDF metadata removed; own work cited in the third person) and one with author details
- [ ] Fee amount read on the live page if submitting on or after January 6, 2027

### Supplement (ASA expectation)
- [ ] Data-and-code supplement assembled (see jbes-replication-and-data-policy)
- [ ] Data availability statement included
- [ ] Master script regenerates every Monte Carlo and empirical exhibit; seeds set

### Declarations
- [ ] Conflict-of-interest / funding disclosures prepared per ASA/T&F ethics policy
- [ ] Written declaration: not published or under review elsewhere, and approved by all co-authors
- [ ] Proprietary/restricted data flagged with access steps and any waiver request

### Cover letter
- [ ] Concise: the method, its novelty, the empirical relevance/application, and fit for JBES
- [ ] Targeted to a plausible handling Co-Editor's expertise
- [ ] Suggested/excluded referees prepared (expert, fair, conflict-free)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jbes-skills   # from a clone of the AJS repository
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

- Quoting a submission-fee amount that was not read on the live page
- Uploading only one PDF, or leaving acknowledgments and funding in the anonymous version
- Submitting strong theory with no clear empirical relevance (off-scope at a methods-with-empirics journal)
- Omitting the data/code supplement that ASA policy expects
- A generic cover letter that ignores the multi-Co-Editor model
- Budgeting an APC figure that was never officially confirmed


## Desk-reject and pre-submission patterns (venue-specific fixes)

| What gets a JBES submission bounced early | Fix this skill enforces |
|----|----|
| Strong theory, no empirical application | Add the substantive macro/finance/micro case; the scope asks for clear empirical relevance, and most articles show it in an application |
| An off-the-shelf method on new data, no methodological increment | Reframe around the novel adaptation, or re-route to an applied economics journal |
| Data/code supplement missing | Assemble it per ASA expectation before pressing submit (see jbes-replication-and-data-policy) |
| Generic cover letter to a single "Editor" | Target a plausible handling Co-Editor; there is no single Editor-in-Chief |
| APC budgeted from a non-official figure | Treat the charge as Open Select/optional and confirm; do not assume a number |

Calibration anchor (hedged): JBES is published by **Taylor & Francis on behalf of the ASA** as Open
Select (hybrid OA). Treat the submission-fee amount and the current page limit as live-page preflight
items; do not infer them from other T&F journals.

## Submission pass for Journal of Business & Economic Statistics

Run this as a concrete capability pass. First lock the statistical estimand, identification/simulation evidence, empirical illustration, and reproducibility path; then test whether the manuscript addresses econometrics/statistics reviewers who expect methodological credibility plus a business or economic use case.

- **Primary move:** Treat current official instructions as volatile; verify portal, file format, anonymity, length, data, ethics, and disclosure requirements before saying ready.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Sibling comparison:** compare against Journal of Econometrics for theory-heavy methods, Econometric Theory for proof-first work, Quantitative Economics for quantitative and computational economics; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, open the live T&F instructions and name the one
  submission-only fact that could change the recommendation.

## Output format

```
【Rules met】<=35 pp / abstract <=200 words / 3-5 key words / two PDFs / ASA style? [Y/N]
【Fee】amount read on the live page (fees start 2027-01-06)? [Y/N]
【Manuscript】theorems + exhibits + references ready? [Y/N]
【Supplement】code+data + data availability statement + seeds? [Y/N]
【Declarations】COI / funding / not-under-review / restricted-data? [Y/N]
【Cover letter】method + relevance + Co-Editor targeting + referees? [Y/N]
【Next step】await decision → jbes-rebuttal on R&R
```
