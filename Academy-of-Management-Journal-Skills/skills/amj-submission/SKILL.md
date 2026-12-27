---
name: amj-submission
description: Use when running the final pre-submission preflight for an Academy of Management Journal (AMJ) manuscript — ScholarOne portal, anonymization for double-blind review, AOM house-style formatting, files, and ethics declarations. Checks readiness to submit; it does not handle the post-decision response (amj-rebuttal).
---

# Pre-Submission Preflight (amj-submission)

## When to trigger

- "We're submitting this week" — the last check before hitting submit
- Unsure what ScholarOne requires (anonymized manuscript, author fields, cover letter)
- Need to confirm double-blind anonymization is complete
- Verifying the manuscript matches current AMJ/AOM formatting requirements

> Always re-verify current limits and required files on the official AMJ submission page and the AOM Style Guide before submitting — specifics change. As of 2026-11-23 (re-checked against the live AOM "Submitting to AMJ" page and the AOM Style Guide) the verified key specs are below.

## Verified AMJ/AOM specs (confirm current values)

- **Length:** papers typically should **not exceed 40 double-spaced pages** (Times New Roman 12-point, one-inch margins) **inclusive of all content** — text, references, tables, figures, and appendices all count. Longer manuscripts may be considered when warranted, and manuscripts are judged on their contribution-to-length ratio. (AOM uses a **page** guideline, not a word cap.)
- **Formatting:** Word file; body text double-spaced (section headings 1.5-spaced), **Times New Roman 12-point**, Letter page, **1-inch margins**; **no page numbers or running heads** (AOM Style Guide).
- **Abstract:** no more than **200 words**, placed with the title on page 2 (AOM Style Guide).
- **Keywords:** **three** keywords, selected from the ScholarOne drop-down list at submission (not a manuscript section).
- **Submission portal:** ScholarOne Manuscripts at **mc.manuscriptcentral.com/AMJ**.
- **Review:** blind review; the editor screens first (desk reject or desk edit), then assigns an action editor and **three reviewers**; AMJ strives to give developmental feedback within **60 days**. Authors who submit are expected to reciprocate by reviewing for AMJ when asked.
- **Style:** the AOM Style Guide for Authors sets its own author–date format for citations, references, headings and tables; it is not APA ("Shrivastava, P. 1995. ... *Academy of Management Review*, 20: 936–960.").
- **Integrity:** no simultaneous submission; prior drafts posted online must be **taken down before submission and stay down during review** (AOM open-access page). AOM checks **every** manuscript submission for plagiarism with CrossRef iThenticate (AOM author resources, 2026-12-28).
- **Fees:** AOM charges **no submission fee** and **no author-paid APC**. AMJ is subscription-published, and AOM **does not support Gold (author-funded) open access**; the only open-access route is **Green OA (self-archiving)**, where authors may post the accepted (pre-copyedited) manuscript and the Version of Record may be made open only after a **12-month embargo**, at no fee (verified on the AOM open-access page 2026-06-23). Re-verify on the AOM/AMJ open-access page before submission, as policy may change.
- **AI disclosure:** any use of AI tools must be disclosed in the **cover letter** and the **acknowledgements**, with confirmation that you have read the AOM AI policy; AI cannot be listed as an author.

## Pre-submission checklist

### Anonymization (double-blind)

- [ ] Manuscript file contains **no** author names, affiliations, or acknowledgments
- [ ] Self-citations are worded neutrally ("prior research (Author, 2020)"), not "our earlier work"
- [ ] Acknowledgments go in the **Cover Letter** section of ScholarOne, not in the manuscript; no title page is uploaded with a paper under review (AOM adds it only after acceptance)
- [ ] File metadata/properties scrubbed of author identity
- [ ] File names contain no author or institution identifiers

### Format (verify against the current AOM Style Guide)

- [ ] No author-identifying title page in the review files (title page is added only for the accepted version)
- [ ] Title + abstract ≤ 200 words on page 2; **three** keywords selected in ScholarOne
- [ ] AOM-style citations and reference list, alphabetized and complete
- [ ] Headings follow the AOM hierarchy; **double-spaced, Times New Roman 12-pt, 1-inch margins, no page numbers or running heads**
- [ ] Tables and figures placed/numbered as the portal requires; each self-contained
- [ ] Whole manuscript **≤ ~40 double-spaced pages**, inclusive of all content (text, references, tables, figures, appendices)

### Files for ScholarOne

- [ ] Anonymized main document (manuscript + tables + figures, or as the portal specifies)
- [ ] Identifying information entered in the ScholarOne author fields (not in an uploaded file)
- [ ] Cover letter to the editor (concise: fit, contribution, not under review elsewhere)
- [ ] Any required supplementary/online appendix files
- [ ] High-resolution figure files if requested separately

### Declarations & ethics

- [ ] Human-subjects/IRB approval stated where applicable (separate from anonymized text)
- [ ] Data-availability/transparency statement if current policy asks for one (the AMJ submission page states no mandate, 2026-11-23)
- [ ] No concurrent submission; prior conference/working-paper versions disclosed in the cover letter
- [ ] **AI use disclosed** in the cover letter and acknowledgements per the AOM AI policy (AI is never an author)
- [ ] Conflicts of interest and funding disclosed in the cover letter / submission questions
- [ ] Authorship and contribution roles agreed by all authors

### References & consistency

- [ ] Every in-text citation appears in the reference list and vice versa
- [ ] Canonical theory works for the focal domain are cited (a frequent reviewer check)
- [ ] Hypothesis labels, construct names, and table/figure numbers are consistent throughout

## ScholarOne operation notes

- AMJ submits through ScholarOne Manuscripts at **mc.manuscriptcentral.com/AMJ**; create/keep your author account and ORCID current.
- Select the correct manuscript type and the three best-fitting keywords from the drop-down list; the editor assigns the action editor.
- You may be asked to suggest qualified, non-conflicted reviewers — propose people in the focal conversation without recent co-authorship.
- Upload only anonymized files (no title page) and enter author details in the author fields; preview the built PDF before final submission.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue amj-skills   # from a clone of the AJS repository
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

- Submitting with self-identifying language ("in our 2019 study") intact.
- Acknowledgments/funding left inside the anonymized manuscript.
- Reference list in a non-AOM default style straight from the reference manager.
- Missing data-availability/ethics statement, or undisclosed AI use, where the policy requires one.
- Inconsistent hypothesis labels or table numbers between text and exhibits.
- Letting the manuscript exceed the ~40-page guideline by forgetting that references, tables, figures, and appendices all count toward it.

## Output format

```
【Anonymization】pass / fix: [...]
【Format vs. AOM guide】pass / fix: [...]
【Files ready】anonymized manuscript (no title page) / cover letter / supplements: yes/no
【Declarations】IRB / data availability / disclosures: complete? [...]
【References】citations↔list reconciled; canonical theory cited: yes/no
【Manuscript type & three keywords】selected ...
【Next step】await decision → amj-review-process; on R&R → amj-rebuttal
```

## Resources

- [`templates/manuscript_template.md`](templates/manuscript_template.md) — full AMJ manuscript skeleton (title page for the accepted version only, abstract ≤200 words, theory & hypotheses, methods, results, discussion, references) with verified AOM format specs
- The full pre-submission self-check (anonymization / format / files / declarations / references / portal) is inline above in this skill
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — management-research data sources and analysis software (Mplus / R lavaan / HLM / Stata / SPSS PROCESS)
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official AOM/AMJ URLs behind every verified fact in this pack (re-verified 2026-11-23)
