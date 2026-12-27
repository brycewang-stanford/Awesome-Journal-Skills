---
name: isr-submission
description: Use when running the final pre-submission preflight for an Information Systems Research (ISR) manuscript — INFORMS ScholarOne portal, double-anonymization, the 32/38-page cap and formatting, the mandatory cover-letter contribution statement (fewer than 500 words), and the editor/reviewer nominations entered in ScholarOne. Checks readiness to submit; it does not handle the post-decision response (isr-rebuttal).
---

# Pre-Submission Preflight (isr-submission)

## When to trigger

- "We're submitting this week" — the last check before hitting submit
- Unsure what the ISR cover letter must contain, or which nominations ScholarOne asks for
- Need to confirm double-anonymization and INFORMS formatting are complete

> Current ISR submission specs below were refreshed from official INFORMS pages on 2026-06-20. Re-verify on the official INFORMS ISR submission guidelines before submitting.

## Verified ISR/INFORMS specs (confirm current values)

- **Length:** manuscripts **not more than 32 pages of text** and **no more than 38 pages including all material** (references, appendixes, tables, figures). Overflow goes to the **electronic companion** (published if accepted).
- **Abstract:** **300 words maximum**, with the **keywords** (chosen from the ScholarOne Step 2 list) beneath it.
- **Formatting:** **double-spaced**; standard font **at least 11 points**; **one-inch margins** on all four sides. INFORMS **author-date** reference style.
- **Submission portal:** INFORMS ScholarOne / Manuscript Central.
- **Review:** **double-anonymized**; a Senior Editor manages review (Associate Editor solicits 2-3 reviewers); final decision by the Senior Editor.
- **Fees:** the source-backed ISR fee is the optional post-acceptance INFORMS **Open Option** open access fee of **US$3,450** (submission guidelines via search-engine rendering, 2026-12-27; it was US$3,000 in 2025).

## ISR-specific cover-letter and ScholarOne requirements (do not skip)

- [ ] **Contribution statement of fewer than 500 words** in the cover letter (required since **June 1, 2023**): (a) how the paper adds to the existing literature or can transform scholarship; (b) how it can influence practice, policy, or society. The editors weigh it during screening, and papers without one do not move forward.
- [ ] **Editor/reviewer nominations**, entered in ScholarOne (Steps 1 and 4): nominate **2 Senior Editors**, **2 Associate Editors**, and **5 preferred reviewers including at least 2 ERB members**. Choose non-conflicted experts in the focal IS conversation.
- [ ] Statement that the paper is not under review elsewhere; prior conference/working-paper versions disclosed; any earlier rejection by another journal disclosed with its main reasons and what you changed. A version already rejected by ISR cannot be resubmitted.

## Anonymization (double-anonymized)

- [ ] Manuscript contains **no** author names, affiliations, or identifying acknowledgments
- [ ] Self-citations worded neutrally ("prior research (Author, 2020)"), not "our earlier work"
- [ ] Acknowledgments/funding on a **separate title page**, not in the manuscript
- [ ] File metadata and file names scrubbed of author/institution identity

## Format & files

- [ ] Separate title page: title, authors, affiliations, contact, acknowledgments, funding
- [ ] Abstract ≤ 300 words; main text ≤ 32 pages; total ≤ 38 pages
- [ ] Double-spaced, ≥11-pt, 1-inch margins; INFORMS author-date references
- [ ] Electronic companion prepared (proofs, full measurement items, extra robustness)
- [ ] Each table/figure self-contained and within the page budget

## Declarations

- [ ] Human-subjects/IRB stated where applicable; conflicts and funding on the title page
- [ ] Submitting-author ORCID linked
- [ ] Funding, conflict-of-interest, ethics, copyright/plagiarism, and prior-submission statements ready
- [ ] Data provenance certification ready; data/code package staged where it supports the claims

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue isr-skills   # from a clone of the AJS repository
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

- Submitting with a boilerplate or missing **contribution statement**.
- Omitting the **editor/reviewer nominations** ScholarOne requires.
- Self-identifying language or acknowledgments left in the anonymized file.
- Main text over 32 pages because proofs/items were not moved to the companion.

## Output format

```
【Contribution statement】under 500 words, ISR-specific? [...]
【Nominations】SEs/AEs/ERB listed? [...]
【Anonymization】pass/fix
【Format vs INFORMS guide】pages/abstract/spacing/style: pass/fix
【Electronic companion】prepared? [...]
【Declarations】IRB/ethics/provenance/data: complete?
【Next step】await decision → isr-review-process; on R&R → isr-rebuttal
```

## Resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — IS data sources and analysis/modeling software
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official INFORMS/ISR URLs behind every encoded current fact (refreshed 2026-06-20)
