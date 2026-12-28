---
name: eer-submission
description: Use when running the final pre-submission preflight for the European Economic Review (EER) via Editorial Manager — submission fee, single-anonymized review, Elsevier format rules, declarations, and the data/replication policy. Final checks; it does not draft content.
---

# Submission Preflight (eer-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Editorial Manager
- Unsure which files, fees, and declarations EER expects
- Confirming the Elsevier format requirements are met
- Verifying the data/code availability statement and replication readiness

## Process facts (检索于 2026-06；以官网为准)

- EER is **Elsevier's** general-interest European economics journal (founded 1969), hosted on **ScienceDirect** (ISSN 0014-2921). Submission is via **Editorial Manager** at `https://www.editorialmanager.com/eerev`.
- **Editors (journal home, capture of 2026-05-19, read 2026-12-27):** Stefania Garetto (Boston University), Donna Gilleskie (UNC Chapel Hill), David K. Levine (Royal Holloway), Evi Pappa (Universidad Carlos III de Madrid), Peter Rupert (UC Santa Barbara), and Robert Sauer (Bar-Ilan University). The page titles them all "Editors"; recheck the ScienceDirect journal home before naming one in a cover letter.
- **Review model:** **single-anonymized** (single-blind) — referees see author identities; editors desk-screen for scope/novelty before sending to **≥2 referees**. The journal home reports 8 days to first decision and 82 days to decision after review (capture of 2026-05-19).
- **Submission fee (verified 2026-06-22):** **non-refundable EUR 125** for new submissions (**EUR 100** if the contact author is a PhD student; **EUR 50** if from a Research4Life **Group B** country); **Research4Life Group A** countries eligible for a **full waiver via a voucher** requested before submission. Submissions are considered only after the fee is paid. Re-verify current amounts and waiver routes before filing.
- **Mandatory replication policy:** accepted papers with empirical/simulation/experimental content must provide data, programs, and computational details **before publication**. If you cannot provide the files (proprietary data, for example), say so **at submission**; the editors decide whether the paper can be reviewed, and later exceptions are not considered (see `eer-replication-package`).
- **No resubmission of rejected papers:** "Previously rejected papers cannot be submitted again" (guide, archive copy of 2024-01-09; current wording 待核实).
- **Open access:** optional Gold OA with an APC (**USD 3,870** excl. tax on the journal home, search rendering read 2026-12-27; USD 3,760 in May 2026); the subscription route has **no APC**. Re-confirm the current APC on the journal page before quoting it.
- **Appeals:** one formal appeal per submission, per Elsevier's appeal policy; the appeal decision is final.

## Preflight checklist

### Format & reporting (Elsevier economics)
- [ ] Manuscript in an **editable format** (LaTeX or Word) — editable source is required to typeset the final article
- [ ] **Abstract** of no more than **250 words**, **JEL codes** (one to six in the 2024 copy of the guide; current wording 待核实), and **1–7 keywords** present (guide for authors, checked 2026-12-27)
- [ ] **Research highlights** (encouraged, not mandatory): 3–5 bullets of at most 85 characters each, uploaded as a separate file with "highlights" in the file name
- [ ] Figures/tables legible for review; **editable/vector source** ready for final files
- [ ] **Standard errors reported** (discipline norm, not a rule in the guide); significance stars do not replace SEs/magnitudes
- [ ] References complete and consistent (Elsevier reference style; re-confirm exact style — 检索于 2026-06)
- [ ] Re-confirm any length/word guidance on the guide for authors (the 2024 copy sets no limit; the full current guide could not be read — 待核实)

### Files & fees (Editorial Manager)
- [ ] Main manuscript (editable) + figures/tables + any supplementary appendix
- [ ] Submission fee ready (EUR 125 / EUR 100 PhD / EUR 50 R4L Group B), or **Research4Life Group A voucher obtained in advance**
- [ ] Cover letter (scope/contribution). The 2024 copy of the guide says it **is shown to reviewers**: put nothing confidential in it, and enter any referee suggestions or exclusions in the portal fields if offered

### Declarations & policy
- [ ] **Declaration of interest** statement (Elsevier requirement) + funding sources
- [ ] **Data and code availability statement** consistent with the replication package
- [ ] Confirmed not under review elsewhere; **AI not listed as an author**; any generative-AI use in preparing the manuscript **declared at submission** (Elsevier template statement); author roles (CRediT) ready if the portal asks — general Elsevier practice, not in the 2024 copy of the EER guide
- [ ] Experimental papers: instructions/transcripts included; pre-registration noted where applicable

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue eer-skills   # from a clone of the AJS repository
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

- Submitting an out-of-scope/low-novelty paper and losing the **non-refundable fee** to a desk reject
- Forgetting the **Research4Life voucher must be requested before** submitting
- Uploading a non-editable PDF-only manuscript with no editable source
- Significance stars instead of SEs; missing declaration of interest
- Treating the optional OA APC as a mandatory submission-time charge
- A data-availability statement that overclaims what is actually deposited
- Suggesting referees who are obvious conflicts, or naming excluded referees in the cover letter, which reviewers can see
- Submitting with declaration-of-interest or funding statements left blank

## Output format

```
【Format】editable source + abstract/JEL/keywords/highlights present? [Y/N]
【Exhibits】SEs reported, stars not load-bearing, editable figures? [Y/N]
【Fee】EUR 125 / EUR 100 PhD / EUR 50 R4L Group B ready, or Group A voucher obtained? [Y/N]
【Declarations】declaration of interest + data-availability + no-AI-author? [Y/N]
【Replication】deposit ready per mandatory policy? [Y/N]
【Next step】submit via Editorial Manager → eer-rebuttal after the decision
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — 8-section pre-submission self-check
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Elsevier/ScienceDirect URLs behind every fact
