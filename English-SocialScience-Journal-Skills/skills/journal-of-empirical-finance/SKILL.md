---
name: journal-of-empirical-finance
description: Use when targeting Journal of Empirical Finance (JEF) or deciding whether an empirical-finance / financial-econometrics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Empirical Finance (journal-of-empirical-finance)

## Journal positioning

The Journal of Empirical Finance is an Elsevier journal that interprets empirical finance broadly: any type of empirical work in financial economics, financial econometrics, and theoretical work with clear empirical implications. It welcomes all fields of finance, including asset pricing, corporate finance, banking, international finance, microstructure, and behavioral finance. It sits in the strong field tier, says it is willing to take risks on innovative or controversial work, and is particularly interested in work by young scholars. The readership is empirical finance and financial-econometrics researchers.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Elsevier / JEF site and the editorial submission system.

## When to trigger

- The author names JEF (or empirical-finance / financial-econometrics venues) as the target.
- A paper's contribution is an empirical method, a measurement, or a careful empirical analysis in any field of finance.
- A general finance paper has a methods-of-empirical-finance core that should be framed as such.
- The author needs JEF's desk-reject risks and a credible empirical-finance / top-finance alternative list.

## Scope & topic fit

- Financial econometrics: estimation and testing for asset-pricing models, volatility, and dependence in financial data.
- Empirical asset pricing, the cross-section and time series of returns, and return predictability.
- Volatility modeling and forecasting (GARCH-family, realized/high-frequency measures, stochastic volatility) and risk measurement.
- Empirical corporate finance, banking, international finance, microstructure, and behavioral finance.
- Theoretical work with clear empirical implications, even without an empirical analysis.

## Method & evidence bar

- The empirical method or measurement should be the point of pride: correct estimation, valid inference, and honest evaluation.
- Predictability and asset-pricing claims must respect current concerns (multiple testing/p-hacking, out-of-sample evaluation, data-snooping, proper standard errors).
- Econometric procedures need stated assumptions and, where new, theoretical or simulation evidence of their properties.
- Where causal claims appear, identification must be credible; otherwise associations should be framed honestly.

## Structure & house style

- The introduction states the empirical question or method, the data, the evaluation strategy, and the headline result early.
- Distinguish the contribution from the nearest empirical-finance work explicitly; "a new dataset for an old test" is rarely enough alone.
- The abstract is factual and stands alone; an online appendix can carry robustness, derivations, and secondary results.
- Exhibits report economic and statistical magnitudes; out-of-sample and robustness evidence are expected for predictability claims.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.sciencedirect.com/journal/journal-of-empirical-finance/publish/guide-for-authors (read 2026-12-27 through search renderings of the page, because ScienceDirect blocks automated reads; aims and editorial policy read from the archive snapshot of the journal home dated 2026-10-20).
- Verified essentials, as of that date:
  - Double-anonymized review: the title page (author details, acknowledgements, interests) and the anonymized manuscript are separate files.
  - Non-refundable US$175 fee on first submissions, kept on desk rejection; no fee for special-issue submissions.
  - Abstract at most 250 words; 1-7 keywords; required highlights (separate file, 3-5 bullets of at most 85 characters). Generative-AI use is declared before the references.
  - Not verified in the current guide: JEL codes (the January 2024 guide asked for up to 6), any length limit, and the research-data rule.
- Re-check the submission fee, formatting, abstract/JEL, anonymization, and the competing-interests declaration.
- Re-check the current data/code and online-appendix requirements and any replication expectations.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the empirical/methodological contribution and why it matters.
- [ ] The contribution is stated as method / measurement / honest empirical evaluation, or as theory with clear empirical implications, not as an in-sample significant coefficient.
- [ ] The introduction positions the paper against the most recent empirical-finance work on this question.
- [ ] Inference concerns are addressed, plus out-of-sample evaluation and multiple testing for predictability and pricing claims.
- [ ] Disclosure, data sources, and the online appendix are ready.

## Common desk-reject triggers

- An in-sample predictability result with no out-of-sample or multiple-testing discipline.
- A method paper with no analysis of the method's properties (theory or simulation).
- Re-running a standard test on a new sample with no methodological or substantive advance.
- A topic or application too narrow to interest more than a small group of researchers (on the journal's own list of common reasons).
- A better fit for accounting, computational or mathematical finance, operations, statistics, econometrics, or practitioner journals (also on that list).

## Re-routing decision

- Top-3 empirical-finance importance → `journal-of-finance`, `journal-of-financial-economics`, `review-of-financial-studies`.
- Quantitatively careful empirical finance → `journal-of-financial-and-quantitative-analysis`; peer elite-field → `review-of-finance`.
- Microstructure/high-frequency empirics → `journal-of-financial-markets`; international empirics → `journal-of-international-money-and-finance`; broad applied, large volume → `journal-of-banking-and-finance`.
- Pricing/risk theory with proofs → `mathematical-finance`; general econometric methods → `journal-of-econometrics`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Empirical Finance
[Topic tags] <2–3 closest topics>
[Method/evidence] <is the empirical method / evaluation sound, and out-of-sample disciplined for predictability claims?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / disclosure / online appendix / data>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
