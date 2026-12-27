---
name: pom-submission
description: Use when running the pre-submission preflight for a Production and Operations Management (POM) manuscript on ScholarOne — Department Editor routing, 32-page limit, double-blind files, e-companion designation, 350-word abstract, same-data disclosure, and the no-resubmission-after-rejection rule. Preflights the submission; it does not interpret decisions (pom-review-process).
---

# Submission Preflight (pom-submission)

## When to trigger

- You are ready to submit and need a final checklist
- You are unsure which Department to route to or how to designate the e-companion
- You need to confirm the manuscript clears double-blind and same-data requirements

> Reopen the current POMS author instructions and the SAGE journal page before giving submission-ready advice. POM moved from Wiley to SAGE in January 2024, so older Wiley templates/guidance are outdated; submission, however, remains on the POMS-run **ScholarOne / Manuscript Central** at mc.manuscriptcentral.com/poms — not a SAGE portal.

## Route to a Department Editor

POM's defining step: submit to **one named Department** (e.g., Behavioral Operations, Supply Chain Management, Healthcare Operations, Sustainable Operations, Operations Management Data Analytics, or an interface department). Naming the department and the fit in the cover letter helps routing; it is required only for "Topics Not Covered in Any Other Department", where the letter must say why the paper lies within that department's scope. The [departments page](https://www.poms.org/journal/review_board/) listed 21 departments on 2026-12-27; recheck it before selecting.

## Format and file checks

- **32-page limit** for the main manuscript (original *and* revised), **including** abstract, tables, figures, appendices, and references; **1.5 spacing, size 11 font, one-inch margins** on all four sides.
- Move proofs, lengthy derivations, large grids, and extended robustness to the **e-companion** (online-only, no page limit), submitted as a **separate file under the "Supplementary File" designation** in ScholarOne and titled **"E-Companion"** in both the file name and the document heading.
- **Abstract ≤ 350 words**, no formulas/references/abbreviations; **title ≤ 25 words**; **1–6 keywords**.
- Author-year citations with an alphabetical reference list.

## Double-blind anonymization

Review is **double-blind**: remove author names and acknowledgments before submission. Scrub identity from the main file, the e-companion, file names, document metadata, and self-citations ("as we showed in…" → neutral phrasing). POM also highly recommends removing copies of the manuscript, including prior drafts, from public websites.

## Cover letter: disclosures POM specifically requires

- **Same-data / related-work disclosure:** outline all closely related prior works by the author(s), including papers using the **same data, subsets of the data, or the same project**, with a clear explanation of what this manuscript adds.
- **Prior-rejection disclosure:** state whether any earlier version was rejected by any POM Department. When in doubt, disclose; the journal may withdraw a manuscript whose authors did not.
- **Department fit** statement; contribution to knowledge and practice (useful, but not a listed requirement).
- Conflict/related-submission information as applicable.
- **AI use:** the [POMS author instructions](https://www.poms.org/journal/author_instructions) link to a [shared AI policy](https://sites.google.com/view/policy-on-ai). Beyond grammar and copy-editing, disclose the tool, version, and use on the submission page and in the methods section, and justify it. AI may not write substantive content or make images and figures (checked 2026-12-27).

## New rules from 1 January 2027

- No author can be a co-author on more than **3 original submissions in a calendar year**.
- **All authors need institutional e-mail addresses.** Ask the Editor-in-Chief, with an explanation, for an exception.

Source: [POMS author instructions](https://www.poms.org/journal/author_instructions), read 2026-12-27.

## The one-shot rule

Confirm the manuscript has **not** been rejected by POM before. A paper rejected in one department may **not** be resubmitted to the same or a different department unless the decision letter explicitly invited resubmission; in that case the cover letter must say so and justify the resubmission. A paper rejected in a special issue may not go to a regular issue, or the reverse.

## Checklist

- [ ] Target Department chosen (cover letter states the fit; required for "Topics Not Covered in Any Other Department")
- [ ] Main document ≤ 32 pages; 1.5 spacing, 11-pt, one-inch margins
- [ ] E-companion in a separate file, "Supplementary File" designation, titled "E-Companion"
- [ ] Abstract ≤ 350 words (no formulas/refs/abbrev); title ≤ 25 words; 1–6 keywords
- [ ] Double-blind: identity removed from files, names, metadata, self-citations
- [ ] Same-data/related prior work and any prior POM rejection disclosed in the cover letter
- [ ] Not a barred resubmission of a previously rejected paper
- [ ] From 2027: no author above 3 original POM submissions this calendar year; every author has an institutional e-mail address
- [ ] AI use beyond copy-editing disclosed and justified; no AI-made images or figures


## Submission readiness pass for Production and Operations Management

Use this as a second-pass capability check. First lock the operational decision, the performance metric, and the implementable lever; then test whether the manuscript addresses POM reviewers who want operational insight tied to production, service, supply-chain, or platform decisions.

- **Primary move:** Verify portal, article type, anonymity, declarations, files, data/code, and current source-map facts; return blockers before formatting advice.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against Management Science for broader OR/MS theory, Operations Research for method-first optimization, MSOM for manufacturing/service operations depth; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue pom-skills   # from a clone of the AJS repository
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

## Output format

```
【Submission readiness】ready / needs fixes / not ready
【Department route】department + editor route
【Blocking issues】page / double-blind / e-companion / same-data / resubmission
【Cover-letter items】department fit / same-data / contribution / conflicts
【Fix order】<ordered list>
【Next step】pom-review-process
```
