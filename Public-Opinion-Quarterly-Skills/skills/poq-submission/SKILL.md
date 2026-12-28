---
name: poq-submission
description: Use when running the final pre-submission preflight for Public Opinion Quarterly (POQ) via ScholarOne Manuscripts — submission-type selection, double-blind preparation, word caps, AAPOR-standard Appendix A disclosure, the Data Availability Statement, and the replication package. Final checks; it does not draft content.
---

# Submission Preflight (poq-submission)

The last check before pressing submit on **ScholarOne Manuscripts**. POQ is **double-blind**, so the
single most common avoidable failure is an under-anonymized manuscript — and the second is a missing or
incomplete **Appendix A: Disclosure Elements**. Verify volatile specifics on the official page before
relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects
- Confirming the type's word cap is met and the manuscript is properly anonymized and disclosed

## Process facts (verify volatile items on the official page)

- **Publisher / affiliate:** Oxford University Press / American Association for Public Opinion Research (AAPOR).
- **Portal:** **ScholarOne Manuscripts** (`mc.manuscriptcentral.com/poq`).
- **Review model:** **double-blind** — anonymize the manuscript (body, references, appendices and any
  intended online supplement); upload a separate title page file.
- **Submission types & caps (text + notes; exclude figures, tables, references, appendices):**
  Original Article **≤ 6,500**; Research Note **< 3,000**; Polls in Context **≤ 2,500**; Research
  Synthesis **≤ 6,500** (incl. notes; title begins RESEARCH SYNTHESIS); Book Review **~1,200**, usually
  solicited. Polls in Context is usually not reviewed unsolicited: contact the section editor first.
- **AAPOR disclosure:** **Appendix A: Disclosure Elements** for all data reported (funding, exact
  wording, population, sample design, mode + dates, response rate per AAPOR definitions, sample sizes +
  precision, clustering/weighting design effects).
- **Format:** PDF or Word; 12-point, double spaced, one-inch margins; any conventional citation format at
  first submission; **exact p-values in all tables**; **alt text** under each figure legend.
- **Data policy:** you pledge to follow the replication policy when you submit. On acceptance: package to
  **POQ's Harvard Dataverse** before **typesetting**, plus a **Data Availability Statement** in the
  endmatter. Ask for an exemption or embargo at submission if you can.
- **Conflicts of interest:** disclosed, or declared absent, when submitting.
- **Prior POQ rejection:** a revised version of a declined paper is not considered.
- **Fee:** the guidelines mention no submission fee (they do not say "free"); an open-access charge
  applies only if you choose an open-access licence after acceptance (amount 需复核).

## Preflight checklist

### Type & length
- [ ] Type chosen and its word cap met (Article ≤ 6,500 / Note < 3,000 / Polls ≤ 2,500 — text + notes)
- [ ] Abstract present and short (no length stated in the current guidelines)
- [ ] Exact p-values in every table; "Alt text:" under every figure legend
- [ ] Footnotes/endnotes counted toward the cap; long methods moved to appendices (excluded)

### AAPOR disclosure (the POQ-specific gate)
- [ ] **Appendix A: Disclosure Elements** present and complete for every dataset
- [ ] Response rate stated **with AAPOR Standard Definition + calculation**
- [ ] Sample design, mode, dates, sample sizes, precision, weighting/clustering documented

### Anonymity (double-blind)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] Self-citations in the **third person** (not "AUTHOR 2018"); no identifying grant numbers, data links
      or non-anonymized preregistration links
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate (non-anonymous) title page prepared as a distinct file

### Data & files
- [ ] Replication package staged for **POQ's Dataverse** (reproduces every table/figure)
- [ ] **Data Availability Statement** drafted for the endmatter (required on acceptance)
- [ ] Ethics / IRB / human-subjects compliance addressed
- [ ] Generative-AI use, if any, disclosed in the cover letter and the Acknowledgements (on the title page, not
      in the blinded file): [OUP's policy for its journals](https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors),
      read 2026-12-28; the POQ instructions state no AI rule. Spelling, grammar, and reference formatting are exempt
- [ ] Figures/tables self-contained and accessible (see `poq-tables-figures`)

## How the editorial office reads your upload

Think of the ScholarOne package as being screened in this order, and stage files so each check
passes on the first look:

1. **Anonymity sweep** — the anonymized main document is opened first. A name in the running
   header, an "as we showed (Author 2023)" self-citation, or author initials in tracked-changes
   metadata can send the package back: POQ returns poorly blinded manuscripts before review. Export a fresh PDF/DOCX
   and check File → Properties, not just the visible text.
2. **Type-and-cap check** — the declared submission type is compared against the word count you
   enter. Count text + notes yourself before upload.
3. **Disclosure scan** — the office looks for Appendix A by name. Label it exactly "Appendix A:
   Disclosure Elements," one block per dataset, response-rate formula named (e.g., AAPOR RR3), so a
   screener can verify completeness without reading the methods section.
4. **Human subjects** — consent, protection against re-identification, and debriefing after any
   deception are reported, so reviewers can assess how participants were protected.

This order is a working aid, not a published POQ procedure.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue poq-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks double-blind)
- A missing or incomplete Appendix A; a response rate with no AAPOR definition
- Sending a long paper to the Research Note or Polls in Context track
- Counting figures/tables against the cap (they are excluded) while ignoring footnotes (they count)

## Output format

```
【Type】Article / Note / Polls in Context / Synthesis / Book Review (cap met? Y/N)
【Appendix A】complete + AAPOR response rate calculation? [Y/N]
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Word count】within cap (text + notes)?
【Repro package + DAS】staged for POQ Dataverse + DAS drafted? [Y/N]
【Next】await decision → poq-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official POQ URLs behind every fact in this pack
