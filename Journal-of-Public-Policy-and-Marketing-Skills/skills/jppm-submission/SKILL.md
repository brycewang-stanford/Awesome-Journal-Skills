---
name: jppm-submission
description: Use when running the final preflight for a Journal of Public Policy & Marketing (JPP&M) submission — the two-file split, double-anonymization, 50-page cap, Policy Contribution Statement, abstract/keywords, and the SageTrack portal. Final checks only; it does not draft content.
---

# Submission Preflight (jppm-submission)

## When to trigger

- Submitting to JPP&M this week and running the last-mile checks
- Unsure how the 50-page all-inclusive cap counts your appendices
- Assembling the title page, main document, and web appendix into the required files
- Verifying anonymization, statements, and declarations before SageTrack upload

## Process facts (checked 2026-12-27 on ama.org; the live SAGE page refuses automated reads and was seen via search rendering and an October 2024 archive capture; re-check volatile items on the official site)

- JPP&M is an **American Marketing Association journal published by SAGE** (pISSN 0743-9156, eISSN 1547-7207). Joint Editors in Chief **Melissa Bublitz and Stacey Finkelstein** began processing new submissions **April 1, 2026**, succeeding Jeremy Kees and Beth Vallen, who keep the papers sent out for review or invited for revision before that date — re-verify the masthead on the AMA editors page before submitting.
- **Portal**: SageTrack (ScholarOne) at **https://mc.manuscriptcentral.com/ama_jppm**.
- **Length**: maximum **50 pages, double-spaced, 1-inch margins, inclusive of title, abstract, keywords, text, footnotes, references, tables, figures, and print appendices** — enforced **at all stages of review**. Tables and references may be single-spaced per the AMA guidelines; web appendices sit outside the cap. A print appendix is published with the article; a web appendix is one separate, uncopyedited PDF posted online.
- **Shorter article types**: *Policy Notes* — findings-forward empirical papers, **4,000 words maximum at all review stages**, not counting title, abstract, keywords, footnotes, references, tables, figures, and appendices; *Bridging Theory and Practice* — short conceptual articles with a **4,000-word target**, not counting references, tables, figures, and appendices.
- **Required pieces**: an unstructured **abstract limited to 200 words**, in third person; **keywords** (up to 8 per the AMA guidelines, at least 3 per the SAGE page); a title of at most 25 words; a **Policy Contribution Statement** (≤300 words) on the first page of the main document, excluded from the page cap.
- **Review model**: **double-anonymized**. Submit at least two files — (1) a title page with authors, affiliations, acknowledgments, and the statements and declarations (ethical considerations, consent to participate, conflicting interest, funding, data availability); (2) an anonymized main document. Refer to data sites generically ("a large public university," "a Fortune 500 retailer").
- **Style**: AMA journals house style (shared with JM/JMR): author–date references with full first names; unnumbered headings, three levels at most; tables and figures within the text; **exact p-values, standard errors, and effect sizes, with no significance asterisks**. File type is Word, or PDF if written in LaTeX.
- **Data and transparency** (AMA Research Transparency Policy, in effect since August 1, 2025): answer the data availability question in ScholarOne at every submission; propose any alternative disclosure plan **at initial submission**; deposit data, code, and materials in the journal's Dataverse on conditional acceptance. Scraped or leaked data fall under the AMA data scraping policy — check it before submitting.
- **AI use**: identify AI-generated content in the main document and note it in the title-page acknowledgments; AI tools cannot be authors.
- **Fees**: the current AMA pages mention no submission fee, and the archived SAGE page (October 2024) says there are no fees payable to submit or publish; open access is optional and paid.
- **Preprints**: accepted per the archived SAGE page (October 2024), with the DOI in the cover letter and no updates to the preprint during review.
- **Rejected papers**: not eligible for resubmission to JPP&M, even revised.

Templates: [`templates/checklist.md`](templates/checklist.md) and [`templates/manuscript_template.md`](templates/manuscript_template.md).

## Preflight checklist

### Files & length
- [ ] Title page (identifying info, acknowledgments, statements and declarations) as a separate file
- [ ] Main document anonymized; opens with the Policy Contribution Statement
- [ ] Page count ≤50 double-spaced pages counting everything printed except the statement
- [ ] Web appendix assembled as one anonymized PDF, with the AMA disclosure sentence on page 1

### Required statements & metadata
- [ ] Policy Contribution Statement ≤300 words with all three elements (conversation / advance / stakeholders)
- [ ] Abstract ≤200 words; 3–8 specific keywords after it; title ≤25 words
- [ ] IRB/ethics approval stated for human-subjects work, with extra care documented for vulnerable populations
- [ ] Funding, conflicts of interest, and any AI-use disclosure prepared per current AMA policy
- [ ] Data availability statement ready for the ScholarOne question; alternative disclosure plan proposed now if data are restricted
- [ ] No asterisks in any table or figure; exact p-values, standard errors, and effect sizes reported

### Anonymization sweep
- [ ] No author names, affiliations, or thanks in the main document
- [ ] Self-citations phrased in third person; no "our prior work"
- [ ] File metadata (Author field, tracked changes, comments) scrubbed in every uploaded file
- [ ] Pre-registration links use anonymized view-only versions
- [ ] Institutions and field partners referred to generically

### Fit signals the desk screen checks
- [ ] The statement and abstract independently convey a policy-first paper
- [ ] Implications name actors with authority to act
- [ ] Evaluation designs show their counterfactual in the abstract/statement, not page 30

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jppm-skills   # from a clone of the AJS repository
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

- Counting on the web appendix to hide print-appendix material the guidelines count against the cap
- A Policy Contribution Statement that summarizes the abstract instead of answering its three questions
- Anonymizing the text but uploading files whose metadata names the authors
- Discovering at upload that the portal requires declarations you never drafted
- Submitting under the old editorial team's expectations without re-checking current policies

## Output format

```text
【Files】title page / anonymized main doc / web appendix — ready? [Y/N each]
【Length】≤50 pages all-inclusive at current stage? [Y/N + count]
【Statement】Policy Contribution Statement ≤300 words, 3 elements? [Y/N]
【Abstract & keywords】≤200 words + 3–8 keywords? [Y/N]
【Anonymization】text + metadata + links swept? [Y/N]
【Declarations】ethics, COI, funding, data availability? [Y/N]
【Portal】mc.manuscriptcentral.com/ama_jppm confirmed live? [Y / re-check]
【Next step】submit, then jppm-review-process
```
