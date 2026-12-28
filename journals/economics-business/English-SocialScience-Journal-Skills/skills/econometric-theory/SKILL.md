---
name: econometric-theory
description: Use when targeting Econometric Theory (ET) or deciding whether an econometric-theory manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Econometric Theory (econometric-theory)

## Journal positioning

Econometric Theory is a specialist journal for econometric theory: asymptotic and finite-sample distribution theory, and the mathematical foundations of estimation and inference. It is highly technical and proof-driven; the value of a paper is the rigor and depth of its theoretical result, not an empirical application. What wins here is a correct, non-trivial theoretical contribution that advances the limit theory, the distributional analysis, or the mathematical understanding of an estimator or test. The readership is theoretical econometricians and mathematically inclined statisticians.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Cambridge University Press / journal site and the submission system.

## When to trigger

- The author names Econometric Theory (ET) as the target venue.
- A paper's core is a theorem about an estimator, test, or process — asymptotics, limit theory, or finite-sample distributions.
- A methods paper is too theory-heavy for an applied-econometrics venue and needs the proof-driven ET framing.
- The author needs ET's desk-reject risks and a credible econometric-theory alternative list.

## Scope & topic fit

- Asymptotic theory: limit distributions, rates of convergence, functional limit theorems, and large-sample analysis of estimators and tests.
- Finite-sample theory: exact distributions, expansions (Edgeworth, saddlepoint), and bias / higher-order results.
- Time-series and nonstationary econometrics: unit roots, cointegration, long memory, locally stationary processes.
- Semiparametric / nonparametric theory, high-dimensional theory, and the probabilistic and mathematical foundations of inference.

## Method & evidence bar

- The contribution is the theorem: results must be correct, rigorously proved, and non-trivial, with clearly stated assumptions and regularity conditions.
- Generality and sharpness matter — weaker conditions, sharper rates, or more general processes than existing results.
- Proofs are the heart of the paper and are expected to be complete and self-contained or fully referenced.
- Empirical illustration and Monte Carlo are encouraged but not required (most regular articles include one, and editors or reviewers can ask for it); they never substitute for the theory.

## Structure & house style

- The introduction should state the theoretical problem, the assumptions, the main result, and how it strengthens or generalizes existing theory.
- Frame as a theory paper: theorems, lemmas, and proofs carry the contribution; applications are illustrative at most.
- Use precise, standard mathematical notation and a clean theorem-proof structure; state conditions explicitly.
- Long proofs and technical lemmas can go to appendices, but appendices count toward the page limit and the journal wants the main paper, including all proofs, as self-contained as possible; the main text should make the result and its significance clear.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.cambridge.org/core/journals/econometric-theory/information/author-instructions/preparing-your-materials (read 2026-12-27).
- Verified essentials, as of that date:
  - Single-anonymous review: reviewers know the authors, so names stay on the title page.
  - Regular Articles at most 50 pages including references, tables, figures and appendices (at least 11-pt font, 1.5 spacing, 1.25-inch margins); a longer paper needs the journal manager's approval before submission; Miscellanea are typically under 20 pages. Abstract at most 200 words; keywords required; APA references.
  - Competing-interest and funding statements in the manuscript; AI use declared (minor language checks exempt); any supplementary material is submitted with the paper; papers with a simulation or application should give a URL to public code and data, which the editorial board may make a condition of publication.
  - No submission fee is listed; gold open access is optional and paid. New submissions go through ScholarOne.
- Not stated on the official pages: whether JEL codes are expected.
- For the full workflow install `ectheory-skills`.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the theoretical result and how it strengthens or generalizes existing theory.
- [ ] The contribution is a correct, non-trivial theorem with clearly stated assumptions, not an empirical finding.
- [ ] Proofs are complete, rigorous, and self-contained or fully referenced.
- [ ] Conditions are as weak / results as sharp as the contribution claims; notation is standard and precise.
- [ ] Any Monte Carlo or application is clearly secondary to the theory.

## Common desk-reject triggers

- An applied or methods paper whose core is an application, not a theorem.
- A result that is incremental, follows trivially from existing theory, or rests on incomplete / incorrect proofs.
- Overly strong or opaque assumptions that gut the result's value.
- Theory presented informally without rigorous statement and proof.

## Re-routing decision

- Methods with strong empirical / applied emphasis → `journal-of-econometrics`, `journal-of-applied-econometrics`, or `journal-of-business-and-economic-statistics`.
- A short paper (normally at most 20 pages) whose theory or method has direct or potential applied value → `the-econometrics-journal`; structural / quantitative methods → `quantitative-economics`.
- A flagship theoretical advance with discipline-wide reach → `econometrica`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Econometric Theory
[Topic tags] <2–3 closest topics>
[Method/evidence] <is the core a correct, non-trivial theorem that clears this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <ScholarOne portal / 50-page limit / keywords / declarations / supplementary proofs>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
