---
name: quantitative-economics
description: Use when targeting Quantitative Economics (QE) or deciding whether an empirical, structural, or computational economics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Quantitative Economics (quantitative-economics)

## Journal positioning

Quantitative Economics is an open-access journal of the Econometric Society. Its stated aims cover two kinds of work: empirical research rigorously informed by econometrics and/or economic theory, and econometric, theoretical, or computational work that is empirically directed. Structural and computational papers are a natural fit, but the journal is not limited to them. What wins here is a substantive economic question answered with first-rate quantitative methods. The readership is quantitative economists across micro and macro.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Econometric Society / journal site and the submission system.

## When to trigger

- The author names QE as the target venue.
- A structural / computational paper has a serious model-meets-data contribution and the author is choosing among quantitative venues.
- A reduced-form, experimental, or theory paper has real econometric or theoretical discipline and needs re-framing toward QE's strengths.
- The author needs QE's desk-reject risks and a credible quantitative / econometrics alternative list.

## Scope & topic fit

- Structural estimation and quantitative modeling across micro and macro: dynamic models, heterogeneous agents, IO, labor, public, trade, macro.
- Computational and numerical methods for solving and estimating economic models.
- Econometric methods oriented toward structural / model-based inference and identification.
- Empirical work, including experimental papers, that is rigorously informed by econometrics or economic theory.

## Method & evidence bar

- For structural papers, the model and its quantitative implementation must both be rigorous: clear economic structure, credible identification of structural parameters, and sound estimation / calibration / computation.
- Identification of the structural model should be transparent — what in the data pins down the parameters.
- Numerical methods and computational choices must be documented and defensible; results should be robust to reasonable alternatives.
- As an Econometric Society journal, the standard for technical correctness and transparency is high; replication code is part of the package.
- Studies that collect their own data need recognized pre-registration, or an editor-approved exemption, unless collection began before January 1, 2026; experimental papers supply instructions at submission.

## Structure & house style

- The introduction should state the economic question, the model or design, the identification, and what the quantitative exercise delivers (counterfactuals, decompositions, estimates).
- Frame the contribution as what the quantitative method delivers for the economic question — a new method, or an applied result weaker methods could not reach.
- Use a short abstract and keywords (JEL codes are optional). Computational detail and robustness can go to the Supplemental Appendix, but proofs of key results stay in the paper.
- Report standard errors and confidence or coverage sets; the journal asks authors not to mark statistical significance with asterisks or boldface.
- As an open-access journal, follow the current Econometric Society formatting; supplementary material and replication packages are expected.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.econometricsociety.org/publications/quantitative-economics/submissions/instructions-for-submitting-articles (read 2026-12-27). Disclosure rules: https://www.econometricsociety.org/publications/quantitative-economics/submissions/editorial-procedures-and-policies (read 2026-12-27). Aims and scope: https://www.econometricsociety.org/publications/quantitative-economics/aims-and-scope (read 2026-12-27).
- Verified essentials, as of 2026-12-27:
  - At least one author must be an Econometric Society member; submission fee US$100 (US$50 for student members), waived for Econometrica transfers. The student rate and the low-income-country exemption apply only if all coauthors qualify.
  - Abstract of at most 150 words; no page cap stated for the main manuscript; Supplemental Appendix of at most 25 pages.
  - The manuscript must be posted publicly during review unless the editor grants an exception, so do not anonymize it. Each coauthor completes a disclosure form, and the paper states its funding sources.
  - Publication fee of 100% of production cost per page (US$24 per page at that date) for papers submitted from January 1, 2026, with discounts; data and code are checked before final acceptance.
- For the full workflow install `qe-skills`.
- Re-check fees, the pre-registration rule, and the data and code policy; request any data exemption at initial submission.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating what the quantitative approach delivers on the economic question that weaker methods could not.
- [ ] The contribution is stated as model or design + identification + quantitative result, not as a significant coefficient.
- [ ] Identification of the parameters of interest is transparent and defensible.
- [ ] Computational methods, robustness, and replication materials meet Econometric Society standards.
- [ ] Open-access / formatting and the replication archive requirements are satisfied.

## Common desk-reject triggers

- A routine reduced-form paper informed by neither econometric nor theoretical discipline.
- A structural model with opaque or hand-waved identification of its parameters.
- Undocumented computational choices or results that are not robust.
- A pure-theory paper with no quantitative implementation, or applied work where the model is decorative.

## Re-routing decision

- Pure econometric theory / estimators with proofs → `econometric-theory` or `the-econometrics-journal`; applied-econometrics methods → `journal-of-econometrics`.
- General-interest structural work with broad ambition → `american-economic-review`; macro-structural → `aej-macroeconomics` or `journal-of-monetary-economics`.
- Theory-only contributions → `journal-of-economic-theory`; experimental work whose contribution is behavioral rather than quantitative → `experimental-economics` or `journal-of-economic-behavior-and-organization`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Quantitative Economics
[Topic tags] <2–3 closest topics>
[Method/evidence] <do the model and quantitative implementation clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <ES membership / fees / public posting / pre-registration / replication archive>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
