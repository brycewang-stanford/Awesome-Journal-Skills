---
name: jeg-submission
description: Use when running the final Journal of Economic Growth submission preflight through Springer Nature, including abstract length, title-page metadata, LaTeX or Word source files, declarations, data availability, and Open Choice fee checks.
---

# Submission Preflight (jeg-submission)

## When to trigger

- Submitting to JEG this week
- Checking Springer Nature file and metadata requirements
- Checking the submission fee, optional APC, declarations, and source files

## Preflight checklist

- [ ] Submission portal: Springer Nature "Submit manuscript" path for journal 10887
- [ ] Abstract is 150-250 words
- [ ] Title page includes author details, ORCID (if available), corresponding-author email,
      abstract, 4-6 keywords, JEL codes, and Statements/Declarations
- [ ] Editable source files provided: LaTeX preferred, Word accepted
- [ ] Submission fee checked on the form: a non-refundable USD 100 fee was stated in the guidelines archived 2025-12-19,
      and is absent from the version archived 2026-06-08; budget for it until the form shows otherwise
- [ ] Data Availability Statement included
- [ ] Competing Interests in a "Statements and Declarations" section (submissions without it are returned as incomplete)
- [ ] Author Contribution and Competing Interest information also ready for the submission interface
- [ ] LLM use documented in the Methods section if applicable (AI-assisted copy editing is exempt); LLM not listed as author
- [ ] Subscription route chosen unless Open Choice APC is intentionally selected
- [ ] APC amount and editor facts re-verified on live Springer pages

## JEG-specific final read

Before upload, read only the title, abstract, introduction, and first results/model section and check:

- The paper is visibly about long-run growth, development, or dynamic macroeconomics.
- The contribution is framed as a growth mechanism, not a generic method or adjacent-field estimate.
- Theory/empirics classification is clear, with the right appendix and data/code expectations.
- Declarations and Data Availability Statement match the actual empirical, simulation, or calibration files.

If these fail, fix framing before formatting details. A polished Springer file will not save a weak JEG fit.

## Exhibit and appendix calibration

Hedged anchors drawn from what accepted JEG articles typically look like (treat as priors, verified against recent issues, never as hard limits):

- The main text usually carries a focused exhibit set — roughly 6-10 tables and figures — with the robustness mass pushed to an online appendix that can hold several times the main text's exhibit count.
- Common appendix blocks: data construction and sources, proofs, additional robustness (alternative samples, Conley cutoffs, alternative instruments), and calibration detail with untargeted moments.
- Persistence and comparative-development papers usually include at least one map exhibit; theory papers a transition-path or phase-diagram figure.

## Worked vignette — a submission-day audit

Illustrative final pass on a deep-determinants manuscript:

- Abstract at 241 words (inside the 150-250 window); 5 keywords; JEL codes O11, O33, N10 plus a mechanism-specific code.
- 8 main exhibits and 23 appendix exhibits; every table note states sample, units, clustering, and Conley cutoffs where outcomes are geocoded.
- The Data Availability Statement names the digitized historical-census deposit and the restricted survey's access path — matching the replication package line for line.
- Title page carries ORCID and declarations, and the Methods section documents LLM use; the cover letter's one-paragraph pitch leads with the growth mechanism, never the estimator.
- The replication README is cross-checked against the jeg-replication-and-data-policy output, and the calibration folder regenerates both transition-path figures on a clean machine.
- Two gaps caught: a map exported as a low-resolution bitmap (replaced with vector) and a missing JEL code for the historical content — both fixed before upload.

## Fit-mismatch triggers to clear before upload

- The abstract's first sentence names a policy or program rather than a question about why economies grow or diverge.
- No introduction sentence states what the paper changes in our understanding of long-run growth or comparative development.
- The headline estimand is short-run and partial-equilibrium with no long-run translation anywhere in the text.
- Keywords and JEL codes signal an adjacent field (labor, public finance, IO) rather than growth, development, demography, or technological change — re-pick them to match the mechanism.

Any one of these is worth delaying submission to repair; portal mechanics and current file-format rules should be re-confirmed against the journal's current author guidelines on submission day.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jeg-skills   # from a clone of the AJS repository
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

## Output format

```text
[Files] tex/docx + pdf + figures + bib
[Metadata] abstract / keywords / JEL / ORCID
[Declarations] DAS / contributions / competing interests / LLM
[Fees] submission fee checked on the form (USD 100 stated until at least 2025-12); OA APC only if chosen
[Next step] submit or fix listed gaps
```
