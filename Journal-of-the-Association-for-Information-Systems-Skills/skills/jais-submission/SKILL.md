---
name: jais-submission
description: Use when running the final pre-submission preflight of a Journal of the Association for Information Systems (JAIS) manuscript — ManuscriptCentral portal, double-blind anonymization, the correct manuscript category and its length budget, the required SEM correlation/covariance matrix, the cover-letter elements (2-3 Senior Editor nominations, conflicts, word count, GenAI transparency page — no reviewer suggestions), and APA-7 formatting. Verifies readiness to submit; it does not polish prose (jais-writing-style) or interpret decisions (jais-review-process).
---

# Submission Preflight (jais-submission)

## When to trigger

- "Submitting this week" — the last compliance pass before pressing submit
- Unsure which JAIS category to declare or whether you are within its length budget
- Need to confirm double-blind anonymization and APA-7 formatting are complete
- You want to avoid an administrative return before review

## Submission channel and format facts (re-verified 2026-11-24；以官网为准)

- **Portal:** submit online via **ManuscriptCentral** at `http://mc.manuscriptcentral.com/jais`. JAIS is the **flagship journal of the Association for Information Systems (AIS)**; ISSN 1536-9323.
- **Review:** **double blind** — authors are anonymous to reviewers and vice versa; avoid self-identifying language in the text and references.
- **Reference style:** **APA 7th edition** (Information for Authors page and JAIS Style Guide, re-verified 2026-11-24; the older Format page still says 6th — follow the 7th). JAIS exceptions: DOIs not routinely used.
- **Membership:** at least one author must be an **AIS member** (re-verified 2026-11-24).
- **Review-copy formatting:** for the review version, **double-space** the document and use **Times New Roman 12 pt**.
- **Body:** "text, tables, and figures only"; the body "should represent a stand-alone document"; links/multimedia go in appendices; complex materials in separate files.
- **Fees / OA:** JAIS follows AIS **Green Open Access** (authors may self-archive with no embargo; articles free to AIS members); **no article processing charge** is stated. Copyright is transferred to AIS prior to publication.

## Declare the right category and check the length budget

Self-select among JAIS's seven categories and confirm the budget (检索于 2026-06；以官网为准):
- **Research Articles / Theory / Literature Reviews / Foundational Research** — over **~15,000 words** "are very likely to receive extra scrutiny… and may be returned to be shortened."
- **Research Perspectives** — approximately **10,000 words.**
- **Editorials** — **6,000–8,000 words** (typically invited).
- **Policy and Impact** — **5,000–7,000 words**; consult the section's Senior Editor before submitting.
- **Absolute ceiling:** "Manuscripts that exceed **65 pages including everything** will not be sent out for review."

> No abstract word limit or keyword count is stated on the Information for Authors, Format or Policies pages or in the Style Guide (read 2026-12-27). Keep the abstract concise and follow what the ScholarOne form asks for.

## Confirm the category one last time

The category is declared in the cover letter, not in the review system, which has no field for it. It is the most consequential choice you make, because it shapes the Senior Editor, the reviewer pool, and the bar. Re-confirm at submission that the declared category still matches the paper after all revisions: a paper that drifted from an empirical test toward a construct-development contribution should move from Research Article to Theory; a synthesis that grew a forward-looking theoretical payoff may now be a Literature Review. A category mismatch is the most avoidable cause of a fit-screen return — fix it here, not after a rejection.

## Double-blind anonymization

- [ ] No author names, affiliations, or identifying acknowledgments anywhere in the manuscript body
- [ ] Self-citations worded neutrally ("prior research (Author, 2020)"), never "our earlier work"
- [ ] Acknowledgments, funding, and grant numbers kept off the body (cover letter / separate page)
- [ ] Identifying site/dataset names masked; file metadata scrubbed of author identity

## Cover letter and data materials JAIS expects

- [ ] **Cover letter** (required) giving the manuscript **category**, the **word count including references and appendices**, **2-3 nominated Senior Editors** from the board (including the section's own Senior Editor for a category that has one) plus **every Senior Editor with whom any author has a conflict of interest**, closely related research / dataset reuse, and any prior JAIS submission history
- [ ] Cover letter does **not** suggest reviewers — letters that do are returned for removal (re-verified 2026-11-24)
- [ ] **Generative AI transparency document** completed and appended to the cover letter on a separate page (every new and revised submission)
- [ ] **SEM studies:** full **correlation or covariance matrix plus descriptives** included as an appendix
- [ ] Dataset prepared to be **made available on request** to SEs/reviewers, anonymized; dataset reuse justified if applicable
- [ ] AIS **Code of Research Conduct** adhered to; copyright-transfer expectation acknowledged

## Format & files check

- [ ] Category declared and within its length budget; ≤65pp absolute
- [ ] Body is self-contained (text/tables/figures); appendices/multimedia in separate files
- [ ] Double-spaced, Times New Roman 12 pt for the review copy; APA 7th references
- [ ] First page elements (title, abstract, keywords) prepared (the author pages state no word or keyword count)
- [ ] Statement that the paper is not under review elsewhere; prior versions disclosed

## Open-access and rights expectations to confirm before you submit

JAIS follows the AIS **Green Open Access** model: authors of accepted papers may self-archive the accepted version with no embargo, and articles are free to AIS members. There is no stated article processing charge, but **copyright is transferred to AIS prior to publication** via the Copyright Release form, with certain author rights retained. Confirm the current rights and OA terms on the policies page before submitting, and make sure your coauthors and any funder mandates are compatible with green self-archiving rather than gold OA. These terms were re-read on 2026-12-27; policy facts shift, so check the page again at submission time.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jais-skills   # from a clone of the AJS repository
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

- Submitting through the wrong portal — JAIS uses ManuscriptCentral, not an INFORMS or Wiley system.
- Declaring "Research Article" for a construct-development paper (route to the Theory category).
- Omitting the required SEM correlation/covariance matrix and descriptives.
- Leaving self-identifying citations or acknowledgments in a double-blind file.
- Exceeding 65 pages or sitting well past ~15,000 words without a category justification.

## Output format

```text
【Portal/format】ManuscriptCentral; double-spaced TNR 12pt; APA 7th: ready
【Category/length】declared category within budget; ≤65pp: yes/trim
【Anonymity】no identifying info; neutral self-cites: yes/fix
【Cover letter】category + word count + 2-3 SE nominations + conflicted SEs + related research + GenAI transparency page; no reviewer suggestions: ready
【SEM matrix + data】correlation/covariance + descriptives; anonymized data on request: ready/gaps
【Body standalone】text/tables/figures only; appendices separate: yes/fix
【Source status】verified URL / 待核实 / not stated officially (abstract limit)
【Next skill】jais-review-process
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
