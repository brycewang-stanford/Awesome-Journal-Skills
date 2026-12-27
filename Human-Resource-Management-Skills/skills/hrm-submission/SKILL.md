---
name: hrm-submission
description: Use when running the final pre-submission preflight for a Human Resource Management (Wiley "HRM") manuscript via Wiley Research Exchange — double-blind anonymization, the title-page split, APA style, the data-availability statement, ORCID, and the dual-contribution check the EIC screens on. Final checks; it does not draft content.
---

# Submission Preflight (hrm-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Wiley Research Exchange
- Unsure how to anonymize for double-blind review and what goes on the separate title page
- Confirming APA style, the data-availability statement, and ORCID are in order
- Making sure the manuscript will clear the EIC's fit-and-relevance screen, not just the rules

## Process facts (source map re-verified 2026-11-24; re-confirm on the official Wiley author page)

- *Human Resource Management* is a **Wiley** journal (Online ISSN 1099-050X; Print ISSN 0090-4848). Submission is via Wiley's **Research Exchange** portal (`authors.wiley.com/journal/HRM`), not ScholarOne (re-verified 2026-11-24；以官网为准).
- **Double-blind review:** the manuscript must be **anonymized** (no author names, affiliations, self-identifying citations, or acknowledgments in the main file); author details go on a **separate title page** uploaded as a distinct file (检索于 2026-06；以官网为准).
- **Editorial screen:** the **Editor-in-Chief determines whether a paper meets the quality and relevance bar before it is sent to review** — papers without a clear scholarly advance *and* a practical implication are desk-rejected.
- **References: APA style** (检索于 2026-06；以官网为准).
- **Data sharing:** Wiley's data-availability policy applies; include an appropriate **data-availability statement** (检索于 2026-06；以官网为准).
- **Editorial team:** Co-Editors-in-Chief **Fang Lee Cooke** (Monash) and **Shaun Pichler** (Cal State Fullerton; co-EiC from Jan 2025) (verified 2026-06-22 via Wiley; re-verify before submission as the board rotates).
- **Length:** Original Articles approximately **10,000–12,000 words, not including references, tables, figures, and appendices** (re-verified 2026-11-24；以官网为准).
- **Abstract:** **unstructured, ≤200 words** (re-verified 2026-11-24；以官网为准).
- **Required statements:** a **Data Availability Statement** and an **IRB statement** (ethical treatment and informed consent, as appropriate); a **data transparency table** as an additional file if the dataset appears in previous or under-review studies. **ORCID** is required. **AI** cannot be an author; describe any AI use in the Methods or Acknowledgements (re-verified 2026-11-24；以官网为准).
- **Article types and keywords:** Original Article is the only type in the author guidelines. Keywords are required, but no number is given (read 2026-12-28).
- **Open access** is optional: **USD 4,360 / GBP 2,860 / EUR 3,650** on Wiley's APC list of 23 December 2026. The journal's own open-access page still shows an older USD 4,150, so recheck before paying.

## Preflight checklist

### Anonymization & files (double-blind)
- [ ] Main manuscript fully anonymized: no names, affiliations, funding/acknowledgments, or revealing self-citations ("as we showed (Author, 2021)")
- [ ] Separate **title page** file with all authors, affiliations, ORCIDs, corresponding-author contact
- [ ] File names and document properties do not leak author identity
- [ ] Tables, figures, and any online supplement uploaded per Research Exchange file designations

### Style & structure
- [ ] **APA** references and in-text citations throughout; reference list complete and consistent
- [ ] Unstructured abstract **≤200 words** stating the dual contribution
- [ ] Theoretical-model figure matches the hypotheses; exhibits self-contained
- [ ] Level of analysis and constructs labeled consistently
- [ ] Text within ~10,000–12,000 words (references, tables, figures, appendices excluded); heavy material moved to an online supplement if needed

### Declarations & policy
- [ ] **Data-availability statement** prepared per Wiley policy
- [ ] Ethics / IRB approval and informed-consent statements where human-subjects data are used
- [ ] Conflict-of-interest and funding disclosures complete
- [ ] Confirmed the paper is not under review elsewhere; AI not listed as an author

### The screen check (do this last)
- [ ] A reader of the abstract + intro can see **both** the scholarly advance and the workforce-policy / HRM-practice implication — this is what the EIC gates on

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue human-resource-management-skills   # from a clone of the AJS repository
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

- Submitting a main file that still names the authors or affiliations (breaks double-blind)
- Treating the title page as part of the anonymized manuscript
- Non-APA references, or inconsistent in-text citation style
- Omitting the data-availability statement
- Submitting to HRM via the wrong portal/journal (confusing it with HRMJ, the UK journal)
- Ignoring the practice payoff and hoping the rigor alone clears the EIC screen

## Output format

```text
【Anonymization】main file clean + separate title page? [Y/N]
【Style】APA references + house style? [Y/N]
【Abstract/limits】abstract ≤200 words; text ~10–12k words + dual contribution stated? [Y/N]
【Data policy】availability statement prepared? [Y/N]
【Declarations】ethics / COI / funding complete? [Y/N]
【Screen check】scholarly advance AND practice payoff visible up front? [Y/N]
【Portal】Wiley Research Exchange, HRM (not HRMJ)? [Y/N]
【Next step】submit via Research Exchange → hrm-review-process for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Wiley URLs and volatile facts
