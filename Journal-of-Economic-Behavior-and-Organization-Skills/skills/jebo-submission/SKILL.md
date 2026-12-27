---
name: jebo-submission
description: Use when running the final pre-submission preflight for the Journal of Economic Behavior & Organization (JEBO) via Elsevier Editorial Manager — the US$ 175 submission fee, abstract/keyword limits, Highlights, single-anonymized formatting, declarations, Option C data, and the experimental-instructions file. Final checks; it does not draft content.
---

# Submission Preflight (jebo-submission)

## When to trigger

- "Submitting tomorrow" — last check before uploading to Editorial Manager
- Unsure which files, declarations, and limits JEBO/Elsevier expects
- Confirming the abstract, keywords, JEL, and reference style are compliant
- Packaging the experimental-instructions file and experiment code

## Process facts (核对于 2026-12-27；以官网为准)

- JEBO is published by **Elsevier** on ScienceDirect (ISSN 0167-2681); submission is through **Elsevier Editorial Manager** (https://www.editorialmanager.com/jebo/).
- **Submission fee: US$ 175**, non-refundable, for new and unsolicited manuscripts. The submission is considered **only after payment**, and a paper outside the Aims and Scope or the style requirements can be rejected without review after you have paid. Papers moved in by Elsevier's article transfer service do not pay again.
- Review is **single-anonymized** (referees anonymous, authors named) — so there is **no need to anonymize the manuscript**; include author names and affiliations.
- **Abstract ≤250 words**; **1–7 English keywords**. **JEL codes**: the February 2024 Guide asks for up to 6; the current wording was not readable (待核实), so supply them.
- **Highlights** are **required at submission**: separate editable file with "highlights" in its name, 3–5 bullets, each at most 85 characters including spaces.
- **References**: any consistent style is accepted at submission; the journal style is applied at proof stage. That style (February 2024 Guide) is **author-year**, with journal names **not abbreviated**.
- **Competing interests**: always complete Elsevier's declarations tool and upload the Word file it produces. **Generative-AI use** is declared in a new section before the reference list when the paper is first submitted (nothing to add if no such tool was used); AI may not be listed as an author.
- **Research data: Elsevier Option C.** Deposit the data in a relevant repository (Mendeley Data is one route) and cite and link it, or state during submission why it cannot be shared; that statement is published with the article.
- **Experimental papers**: the February 2024 Guide requires detailed instructions, **in the original language and in English**, with **screenshots** (computerized) or record sheets (otherwise), as **one file separate from the manuscript**, and says submissions without them are **returned without an editorial evaluation**. Current wording not readable (待核实); treat it as in force.
- **Open-access APC** (separate from the submission fee): USD 3,640 excluding taxes, only if you choose gold OA after acceptance.
- **Files**: editable Word or LaTeX source; a PDF is not an acceptable source file.
- Article types: research articles; special issues have their own calls and deadlines (check the journal's calls page).

## Preflight checklist

### Format & front matter
- [ ] Manuscript is **not** anonymized (single-anonymized review): author names + affiliations present
- [ ] **Abstract ≤250 words**, no undefined abbreviations, no references in the abstract
- [ ] **1–7 keywords** included; JEL codes supplied (up to 6)
- [ ] Required **Highlights** file ready (3–5 bullets, ≤85 characters each)
- [ ] References complete and in one consistent style (author-year matches the published form); every in-text cite has a list entry and vice versa
- [ ] Tables/figures numbered, near first mention, legible in grayscale, self-contained captions
- [ ] Confidence intervals shown (asterisks not the sole evidence)

### Files for Editorial Manager
- [ ] **US$ 175 submission fee** ready to pay at submission
- [ ] Main manuscript (with embedded or separately-uploaded exhibits per the Elsevier flow)
- [ ] **Cover letter** stating the behavioral contribution and why JEBO (not a sibling)
- [ ] Experiments: **one separate instructions file** (original language + English, screenshots or record sheets), plus z-Tree/oTree code and protocol
- [ ] Research data deposited, cited and linked, or the reason for not sharing stated (Option C)
- [ ] Suggested/opposed reviewers entered (conflicts considered)

### Declarations
- [ ] Declarations-tool Word file (competing interests) uploaded
- [ ] Declaration of generative-AI use (if any); AI not an author
- [ ] Funding sources stated
- [ ] Ethics/IRB approval and consent referenced for human-subjects work
- [ ] Pre-registration link + deviations (if applicable)
- [ ] Confirmed not under review elsewhere

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jebo-skills   # from a clone of the AJS repository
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

- Anonymizing the manuscript (unnecessary — review is single-anonymized) or, conversely, forgetting names
- Abstract over 250 words or stuffed with abbreviations/references
- More than 7 keywords, or none
- Paying the fee before checking scope fit: it is not refunded after a desk rejection
- Mixed or incomplete reference formatting
- Submitting an experiment paper without the separate instructions file (the February 2024 Guide returns such papers unevaluated)
- Confusing the US$ 175 submission fee (everyone, up front) with the optional gold-OA APC (after acceptance)
- Omitting the competing-interest or generative-AI declaration

## Output format

```text
【Portal】Elsevier Editorial Manager; single-anonymized (names included)
【Fee】US$ 175 submission fee ready? [Y/N]
【Front matter】abstract ≤250w / 1–7 keywords / JEL / Highlights file / consistent refs? [Y/N each]
【Exhibits】numbered, grayscale-safe, CIs shown? [Y/N]
【Experiment materials】separate instructions file (original + English, screenshots) + z-Tree/oTree code + protocol? [Y/N]
【Declarations】COI + generative-AI + funding + ethics? [Y/N]
【Data】deposited and linked, or reason stated (Option C)? [Y/N]
【Cover letter】states behavioral contribution + why-JEBO? [Y/N]
【Next step】submit → jebo-rebuttal when the decision arrives
```
