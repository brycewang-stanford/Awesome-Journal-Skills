---
name: journal-of-finance
description: Use when targeting Journal of Finance (JF) or deciding whether a finance manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Finance (journal-of-finance)

## Journal positioning

The Journal of Finance is the official journal of the American Finance Association and, with JFE and RFS, one of the finance "top-3." It publishes the most consequential work across asset pricing, corporate finance, banking/intermediation, and household finance, judged on whether the question and result move the field. The readership is the whole finance profession plus financial economists in economics departments, so a paper must matter beyond its niche.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the AFA / Wiley site and the editorial submission system.

## When to trigger

- The author names JF (or the finance top-3) as the target venue.
- A finance paper has a clean design or a genuinely new asset-pricing/corporate-finance insight and the author is choosing among JF / JFE / RFS.
- An applied paper using financial data needs re-framing into a finance contribution rather than an economics or accounting one.
- The author needs JF's desk-reject risks and a credible top-3 / top-field alternative list.

## Scope & topic fit

- Asset pricing (empirical and theoretical), cross-section of returns, factor models — but the bar for "new factor / new anomaly" papers is now very high.
- Corporate finance, governance, M&A, capital structure, payout, with credible identification.
- Financial intermediation, banking, liquidity, market microstructure, household and behavioral finance.
- Empirical regularities that are robust and economically meaningful, not data-mined.

## Method & evidence bar

- Identification and economic mechanism, not just significant loadings: a return predictor or corporate-finance effect must survive standard-error corrections, alternative explanations, and out-of-sample / placebo scrutiny.
- Asset-pricing empirics are held to current inference standards (multiple-testing/p-hacking concerns, proper standard errors, factor-zoo skepticism).
- Corporate-finance causal claims need a real source of variation (shocks, regulation, discontinuities), with the usual DiD/IV/RDD rigor and pre-empted confounders.
- Theory must deliver testable, economically interpretable implications, not only existence results.

## Structure & house style

- The introduction states the question, the economic mechanism, the identification, and the headline magnitude early, and explains why it matters for finance broadly.
- Distinguish the contribution from the nearest JF/JFE/RFS papers explicitly; "no one has tested X" is not a contribution.
- JF caps the abstract at 100 words; its official pages do not state a JEL-code requirement. An Internet Appendix carries robustness and secondary results.
- Exhibits report economic magnitudes (not only t-stats); the central result should be readable from one table.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official submission page: https://afajof.org/submissions/ (verified 2026-11-23 in the depth pack), with the Submission Guidelines PDF: https://afajof.org/wp-content/uploads/JF_Submission_Guidelines.pdf (Rev. March 12, 2024).
- Verified essentials, as of 2026-11-23:
  - Single-blind review: the title page carries all author names, so do not anonymize. Abstract of at most 100 words.
  - 60-page limit that includes appendices, references, figures, and tables; over-length papers are rejected automatically. The Internet Appendix goes at the end of the same PDF and is not counted.
  - A disclosure statement for each author by name, on the page after the title page; papers without it are returned. Request any data/code exemption at initial submission.
  - Fee (high-income economies): USD 400 for AFA members, USD 525 for non-members; lower or no fee only when all authors reside in middle- or low-income economies; USD 200 refunded on desk rejection (first submission only).
- For the full workflow install `jf-skills`.
- Re-check the fee tier, the disclosure wording, and the AI-use policy on the day you submit.
- Re-check the current data/code and Internet Appendix requirements and any replication expectations.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this result matters to the broad finance profession.
- [ ] The contribution is stated as mechanism / identification / new measurement, not as a significant coefficient.
- [ ] The introduction positions the paper against the most recent JF/JFE/RFS work on this question.
- [ ] Inference is robust to current standards (clustering, multiple testing, out-of-sample, placebo).
- [ ] Disclosure, data sources, and the Internet Appendix are ready.

## Common desk-reject triggers

- A "new anomaly / new factor" paper that does not clear the multiple-testing and robustness bar.
- A corporate-finance regression with endogeneity and no credible source of variation.
- Significant coefficients reported without economic magnitude or mechanism.
- A paper that is really accounting (`the-accounting-review`, `journal-of-accounting-and-economics`) or economics (`journal-of-political-economy`) framed as finance.

## Re-routing decision

- Equally strong, with a structural or heavily empirical core → `journal-of-financial-economics`; with a new method or theoretical angle → `review-of-financial-studies` (peers in the top-3, not a step down for specialized work).
- Second-tier-elite finance → `review-of-finance`, `journal-of-financial-and-quantitative-analysis`, `journal-of-financial-intermediation`.
- Banking/markets/international → `journal-of-banking-and-finance`, `journal-of-financial-markets`, `journal-of-international-money-and-finance`.
- Accounting-information or disclosure core → the accounting venues; macro-finance → `journal-of-monetary-economics`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Finance
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the identification / mechanism clear the finance top-3 bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / disclosure / Internet Appendix / data>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
