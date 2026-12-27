---
name: revedres-submission
description: Use when running the final pre-submission preflight for a Review of Educational Research (RER) manuscript via Manuscript Central — masking, APA 7, the 150-word abstract, file set, and reporting-standard checks. Checks readiness to submit; it does not negotiate scope (revedres-editor-strategy) or handle the decision letter (revedres-revision).
---

# Submission Preflight (revedres-submission)

## When to trigger

- The review is complete and you are about to upload to Manuscript Central
- You need a last pass on masking, APA 7, the abstract limit, and the file set
- You are unsure which files RER expects (blinded vs. unblinded title page, bios)
- You want to confirm the reporting-standard checks are done (RER says to consult PRISMA and the APA standards; it does not list a checklist upload)

## RER intake at a glance (检索于 2026-12-27；以官网为准)

| Item | What RER expects |
|------|------------------|
| Portal | **Manuscript Central / ScholarOne**: `mc.manuscriptcentral.com/rer` |
| Artefact | A **comprehensive, critical, integrative review of literature related to education** — RER **does not publish original empirical research** unless it is incorporated in a broader integrative review. **Interdisciplinary** submissions (psychology, sociology, history, economics) are welcome **provided they address educational issues**. RER also occasionally runs **solicited but refereed** analytic reviews of special topics |
| Review process | **Masked (anonymized) review** — manuscript anonymized so reviewers do not see author identity |
| Style | **APA 7th edition** throughout |
| Length | Manuscripts should **not exceed 65 pages (or 15,000 words)**, including tables, figures, appendices, notes, and references; the anonymized title page, abstract, and supplementary files do not count. Over 65 pages may be **returned without review** |
| Layout | 8½" x 11", 1-inch margins, 12-pt Times New Roman, everything double-spaced |
| Abstract | **≤ 150 words**, with **3 to 5 keywords** (separately and on page 2 after the blinded title page) |
| File format | **Microsoft Word** (not PDF) — the system converts it |
| Files | (a) separate **unblinded title page** with APA-7 Author Note; (b) **main manuscript** with a **BLINDED title page**, abstract + keywords, and the body incl. tables/figures; (c) **Author Bios**; (d) a **cover letter** — RER's 2020 formatting checklist requires one (all authors agree with content and order; own work; not under review elsewhere), and the current guidelines use it to explain any prior publication or overlap |
| Masking | Manuscript anonymized for masked review; anonymize **only limited-circulation** self-citations (forthcoming/in press/unpublished), not ordinary published self-cites |
| Reporting standards | Systematic reviews/meta-analyses: consult **PRISMA** and the APA **Reporting Standards for Research in Psychology** (MARS/JARS); authors should also consult RER's **Guidelines for Reviewers** |
| Publication | RER is an **AERA** journal published by **SAGE**, **established 1931**, issued **bimonthly (six issues/year)**; DOI stem `10.3102/` |
| Fee | **None** to submit or publish, per the SAGE guidelines page |
| Datasets | Reference each publicly available dataset with title, author, date, and a persistent identifier; studies analyzed but not cited in the text can go in a separate supplementary reference list |
| AI use | Not mentioned in the RER guidelines text read (December 2024 print); Sage's publisher-wide policy requires material AI use (e.g., literature selection or synthesis, coding, analysis, translation, figures) to be disclosed on the title page **and** in the manuscript |
| Editors | The 2022–2025 team's term ends with 2026; for **2027–2029** the co-editors are **Odis Johnson Jr., Norma L. Day-Vines, Rebecca A. Cruz, Amanda Neitzel, and Meagan Call-Cummings** (Johns Hopkins). New editors can revise the guidelines, so re-read them before upload |
| Contact | REReditors@aera.net for questions, not for manuscripts (December 2024 guidelines; may change with the new team) |
| Volatile | **decision timelines / reviewer counts** — not verified (待核实) |

## Preflight (work top to bottom)

1. **Venue fit.** It is a comprehensive, critical, integrative review (systematic / meta-analytic / critical-integrative) of literature bearing on education — **not** original empirical research (unless folded into a broader integrative review), else route per `revedres-editor-strategy`. Interdisciplinary angles are fine if they address educational issues. Review is **masked/anonymized**, so masking must hold.
2. **Masking is correct.** Body de-identified; blinded title page in the main file; **only** limited-circulation self-citations anonymized; a separate unblinded title page + Author Note + Author Bios prepared.
3. **APA 7 conformance.** Citations, references, headings, tables, figures, and bias-free language all APA 7th.
4. **Abstract ≤ 150 words**, review-style, with 3 to 5 keywords, in both required locations; manuscript **≤ 65 pages (or 15,000 words)**.
5. **Exhibits attached and reconciling.** PRISMA flow (counts reconcile), study table with risk-of-bias, forest/funnel for meta-analyses — in the Word file, tables after the reference list and figures after the tables (RER's formatting checklist asks for neither in the body text nor "Place Table 5 here" notes).
6. **Reporting-standard checklists** completed (PRISMA, MARS) and registration (PROSPERO/OSF) cited; open-materials links ready; **Guidelines for Reviewers** consulted.
7. **File set + format.** Word (not PDF); unblinded title page / blinded main manuscript / Author Bios / cover letter assembled; author name removed from the Word document properties.
8. **Volatile re-confirms.** Length, current editors/contact, and any policy specifics checked on the official RER pages today.

See `templates/checklist.md` for the full last-pass list.

## Checklist

- [ ] Artefact is a review, not original empirical research
- [ ] Body masked; blinded title page in main file; only limited-circulation self-cites anonymized
- [ ] Separate unblinded title page + APA-7 Author Note + Author Bios prepared
- [ ] APA 7 throughout (citations, references, headings, bias-free language)
- [ ] ≤ 65 pages (or 15,000 words) incl. tables, figures, appendices, notes, references
- [ ] Abstract ≤ 150 words, review-style, with 3 to 5 keywords, in both locations
- [ ] PRISMA flow / study table / forest / funnel in the Word file (after the references) and reconciling
- [ ] PRISMA + MARS checklists done; PROSPERO/OSF registration cited; open materials ready
- [ ] Files in **Word** (not PDF); three-file set plus cover letter assembled for Manuscript Central
- [ ] Volatile facts (length, editors/contact) re-confirmed on the RER pages today

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue review-of-educational-research-skills   # from a clone of the AJS repository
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

- Uploading a **PDF** when RER asks for Word
- Leaving author names in the body or blinding ordinary *published* self-citations (over-anonymizing)
- A 200+-word abstract, or one written like a single-study report
- Missing the unblinded title page or Author Bios → an **incomplete** submission
- PRISMA/MARS checklist not worked through for a systematic review/meta-analysis
- Submitting past 65 pages when large tables could go in a "Supplementary File for Review"
- Asserting length/editor facts from memory instead of re-checking the official pages

## Output format

```
【Venue fit】review (not original empirical)? Y/N
【Masking】body blinded; blinded title page in main file; only ltd-circ self-cites anonymized? Y/N
【Length】≤65 pages (or 15,000 words), references included? Y/N
【File set】unblinded title page + blinded manuscript + Author Bios + cover letter, all Word? Y/N
【APA 7】citations/refs/headings/bias-free language conform? Y/N
【Abstract】≤150 words, review-style, keywords, both locations? Y/N
【Exhibits】PRISMA + study table + forest/funnel after the references and reconciling? Y/N
【Reporting standards】PRISMA + MARS done; PROSPERO/OSF cited; open materials ready? Y/N
【Volatile re-confirmed】length / editors / portal checked today? Y/N
【Next step】→ revedres-revision (after the decision letter)
```
