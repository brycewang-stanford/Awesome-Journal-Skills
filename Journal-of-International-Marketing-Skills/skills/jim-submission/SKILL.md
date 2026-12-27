---
name: jim-submission
description: Use when running the final preflight for a Journal of International Marketing (JIM) submission — the ScholarOne portal, the two-file anonymized package, formatting caps, and declarations. It clears the runway; post-decision strategy belongs to jim-rebuttal.
---

# Submission Preflight (jim-submission)

## When to trigger

- Submission is planned within days and the package needs a final audit
- Nobody is sure what ScholarOne will ask for or how the files must be split
- Anonymization, formatting caps, or declarations have not been verified against current rules
- An Insight paper or special-issue submission has extra constraints to confirm

> Facts below were checked **2026-12-27** against the AMA submission guidelines and policy pages (ama.org, read directly); the SAGE author instructions (journals.sagepub.com/author-instructions/jig) refuse automated reads and were seen only through a search rendering. Limits, fees, and mastheads move — re-check the official pages the week you submit.

## Verified JIM specifications

- **Journal:** *Journal of International Marketing*, an American Marketing Association journal published by **SAGE**; quarterly; ISSN 1069-031X (print) / 1547-7215 (online); Editor-in-Chief **Ayşegül Özsomer** (Koç University), since 2024.
- **Portal:** ScholarOne at **mc.manuscriptcentral.com/ama_jim** (linked from the AMA JIM page). Online submission only.
- **Review model:** **double-anonymized.** The submission is split into at least two files: (1) a **title page** with authors, affiliations, contact details, acknowledgments, and the statements and declarations (ethical considerations, consent to participate, conflicting interest, funding, data availability); (2) a **main document** with no identifying information anywhere — including the Web Appendix files.
- **Format:** 12-pt Times New Roman (or 12-pt LaTeX font), double-spaced text (tables/references may be single-spaced), 1-inch margins, **no page numbers, line numbers, headers, or footers** — ScholarOne stamps page/line numbers onto its PDF.
- **Length:** maximum **50 pages**, properly formatted, inclusive of title, abstract, keywords, text, footnotes, references, tables, figures, and print appendices, at every review stage. The Web Appendix does not count.
- **File type:** Word; PDF only if the paper was written in LaTeX. Word templates and LaTeX style files are linked from the AMA guidelines page.
- **Title and layout:** title at most **25 words**; page 1 holds title, abstract, keywords; tables and figures sit **within the text**, not at the end; headings are **not numbered**, three levels at most.
- **Statistics:** exact p-values, standard errors, and effect sizes; **no significance asterisks** in tables or figures (AMA Policy for Reporting Results).
- **Abstract:** **200 words**, unstructured, third person, placed between title and body.
- **Keywords:** up to 8 (AMA guidelines); the SAGE author page asks for a minimum of 3.
- **Insight papers:** expedited, final decision within two rounds. The AMA guidelines page caps them at **under 4,000 words including all components**; the dedicated Insight Papers page says **under 5,000 words excluding the web appendix**. Stay under 4,000 or ask jim@ama.org. The cover letter must argue the ground for expedited review (time-sensitivity, or correction/confirmation of the record).
- **Data and transparency (AMA Research Transparency Policy, in effect since August 1, 2025):** answer the data availability question in ScholarOne at every submission; propose any alternative disclosure plan (NDA, sensitive data) **at initial submission**; on conditional acceptance, deposit data, code, stimuli and a README in the journal's Dataverse.
- **AI use:** identify any AI-generated content in the main document (e.g., the methods section) and note it in the title-page acknowledgments; AI tools cannot be authors.
- **Rejected papers:** a manuscript JIM has rejected cannot be resubmitted, even revised.
- **Fees / OA:** the current AMA pages mention no submission fee, and the last archived SAGE page (May 2023) says no fees are payable to submit or publish; open-access options and any APC follow SAGE's current terms — re-check on the official site rather than assuming.

## Anonymization audit

- [ ] Main document and Web Appendix free of names, affiliations, acknowledgments, grant numbers
- [ ] Self-citations neutralized ("prior research shows (Author 2021)") — no "our earlier study"
- [ ] File metadata scrubbed (PDF/DOCX author properties, tracked-changes identities)
- [ ] Data/preregistration links routed through anonymized views (e.g., anonymized view-only link for an OSF registration; for data a private [ResearchBox](https://researchbox.org/), the AMA policy's own example, which hides author names; no named accounts)
- [ ] Country-partner details that identify the team (a named university's panel in one country) generalized

## Package assembly

- [ ] Title page file: full author block, ORCIDs, correspondence, acknowledgments, ethical considerations, consent, conflicting interest, funding, data availability
- [ ] Main document: title, 200-word abstract, keywords, body, references, exhibits — inside 50 pages
- [ ] Web Appendix: **one** PDF at most, first page carrying the AMA disclosure sentence ("These materials have been supplied by the authors…"); translations/items, extra analyses; anonymized; cited in text
- [ ] Cover letter: the JIM fit claim (international dimension as theoretical core), the sibling-boundary sentence, confirmation of no concurrent submission, special-issue name if applicable
- [ ] Keyword set chosen to route to the right associate editor (e.g., "export performance," "measurement invariance," "global branding")
- [ ] Declarations ready: conflicts of interest, funding, human-subjects approval and consent, data availability, AI-use disclosure per current AMA/SAGE policy
- [ ] No asterisks in any table or figure; exact p-values, standard errors, effect sizes reported

## Portal walk-through notes

Create/verify the ScholarOne account with ORCID linked before submission day; the form asks for manuscript type (regular vs. Insight vs. special issue), keywords, and suggested/opposed reviewers. Paste the abstract as plain text and check that symbols survived. Build the proof PDF and read it once fully — exhibit rendering, no orphaned identity strings, reference list intact. Only then approve. Save the manuscript ID; `jim-review-process` tracks it from here.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jim-skills   # from a clone of the AJS repository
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

- One merged file with the author block on page 1 — instant administrative bounce
- "Fitting" 52 pages by shrinking margins or line spacing; the format spec is checked
- An abstract of 240 words because "it's close enough"
- Identity leakage through the Web Appendix, file properties, or a personal repository link
- A cover letter that summarizes the paper but never argues JIM fit
- Submitting the medical-AMA numeric reference style unconverted
- Trusting these specs next year without re-checking the official pages

## Output format

```text
【Files】title page / main doc / web appendix / cover letter: ready?
【Anonymization】text + metadata + links audit: pass/fix
【Caps】pages __ / 50; abstract __ / 200; keywords __ (3–8)
【Format】12-pt TNR, double-spaced, 1-inch margins, no page numbers: pass/fix
【Type】regular / Insight (<4,000 words) / special issue: [which]
【Declarations】COI / funding / ethics / consent / data availability / AI use: complete?
【Fact status】portal + limits re-checked on ama.org & SAGE (date)
【Next step】submit at mc.manuscriptcentral.com/ama_jim → jim-review-process
```

## Templates

- [`templates/checklist.md`](templates/checklist.md) — printable preflight list
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — JIM-shaped skeleton
