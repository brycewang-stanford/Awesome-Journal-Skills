---
name: humrel-submission
description: Use when running the final pre-submission preflight for Human Relations (HR) via ScholarOne — anonymization, the 13k word cap, SAGE Harvard style, abstract/keywords, AI and data-transparency declarations. Final checks; it does not draft content.
---

# Submission Preflight (humrel-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ScholarOne
- Unsure which files, declarations, and format the HR submission expects
- Confirming the manuscript is fully anonymized for double-anonymous review
- Checking length, abstract, keywords, and SAGE Harvard compliance

## Process facts (source map re-verified 2026-11-24; re-confirm on the official pages)

- HR is published by **SAGE for the Tavistock Institute of Human Relations** (founded 1947, monthly). Submission is through **ScholarOne / ManuscriptCentral** (mc.manuscriptcentral.com/hr; linked from SAGE's author instructions, 2025-07-15 archive capture).
- **Fees:** no submission fee is stated on the journal's pages (read 2026-12-28), and the journal makes no page charges. Open access is optional (Sage Choice) and costs **USD 4,170 / GBP 3,058** on the 2026 price list; recheck each year.
- **Review model: double-anonymous.** The manuscript must contain no author names or identifying details and no links to external websites that could reveal authorship.
- **Length: 13,000 words total**, including the abstract, text, endnotes, references and appendices but **excluding tables and figures**; over-length or mis-formatted manuscripts are sent back (re-verified 2026-11-24 against the Jan 2026 "How to prepare your submission" PDF；以官网为准).
- **Abstract: 100–200 words**, jargon-free, stating the topic/question, approach, and theoretical contribution; **keywords**: your main 3 or 4 key phrases plus at least 3 or 4 additional key words.
- **Referencing: SAGE Harvard** (author-date) (检索于 2026-06；以官网为准).
- **Editorial scoping screen before full review:** "suitable data are a necessary but not sufficient feature to get to full peer review" — the theoretical contribution and HR fit must be legible up front. Article types: original empirical, theory-development, and intervention pieces; **critical/analytical reviews are accepted only through the annual special-issue call**.
- **AI policy:** any AI use must be **declared at submission and detailed in the cover letter** — the manuscript itself must **not** contain the AI declaration (an AI statement is requested only at acceptance); AI is permitted only for copy-editing/proofing — using it otherwise, or undisclosed, is grounds for rejection/retraction.
- **Data transparency matrix:** if multiple papers draw on the same dataset, declare them and supply a matrix of which variables/quotations each uses; violation is grounds for rejection.
- Manuscripts are checked with **iThenticate/CrossCheck** for prior publication; HR follows **COPE** standards.
- Co-Editors-in-Chief: **Smriti Anand and Penny Dick** (re-verified 2026-11-24 via the journal editorial-team page; re-verify before submission) — address the cover letter to the editors, not a named individual unless verified.

## Preflight checklist

### Anonymization (double-anonymous)
- [ ] No author names, affiliations, or acknowledgements anywhere in the manuscript (acknowledgements are added only after acceptance)
- [ ] Self-citations in the third person (no "in our earlier work", no "Author, 2006" or similar placeholders)
- [ ] No live URLs, no identifying field-site/organization names, no grant numbers that reveal authorship
- [ ] Author details entered in ScholarOne, never in the manuscript; a separate title page only if the portal asks for one (待核实: the January 2026 PDF does not mention one)

### Format & style
- [ ] Total length **≤13,000 words** including abstract, endnotes, references and appendices (tables and figures excluded)
- [ ] **Abstract 100–200 words**, jargon-free, naming the theoretical contribution; key-phrase keywords supplied
- [ ] References in **SAGE Harvard** (author-date), consistent in-text and in the list
- [ ] Exhibits legible and anonymized; Word-made tables/figures placed after the references, one per page

### Declarations & files (ScholarOne)
- [ ] Cover letter to the editors: the contribution, HR fit, **which recent Human Relations works the paper connects to** (required by the January 2026 PDF), and **AI-use declaration** (if any)
- [ ] Data transparency matrix attached if the dataset spans multiple papers
- [ ] Article type selected correctly (do not submit a stand-alone review outside the special-issue call)
- [ ] Ethics/COPE compliance confirmed; not under review elsewhere; AI not listed as an author

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue human-relations-skills   # from a clone of the AJS repository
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

- Leaving author-identifying traces in a double-anonymous submission (the most common desk return)
- Exceeding 13k words and assuming an appendix is "free"
- A cover letter that describes the topic but not the *theoretical contribution* — a scoping-screen risk
- Submitting a stand-alone critical review outside the annual special-issue call
- Undisclosed AI use, or AI use beyond copy-editing
- Inconsistent or non-SAGE-Harvard references

## Output format

```text
【Journal】Human Relations
【Skill】humrel-submission
【Anonymization】no author/site/grant tells in the manuscript? [Y/N]
【Length】≤13,000 words incl. refs + appendices? [Y/N]
【Abstract】100–200 words + key-phrase keywords? [Y/N]
【Style】SAGE Harvard references consistent? [Y/N]
【Declarations】AI use declared; data matrix if needed; correct article type? [Y/N]
【Next step】submit via ScholarOne → humrel-review-process for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
