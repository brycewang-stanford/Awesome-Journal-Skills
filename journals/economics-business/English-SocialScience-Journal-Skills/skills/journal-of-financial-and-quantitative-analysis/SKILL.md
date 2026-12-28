---
name: journal-of-financial-and-quantitative-analysis
description: Use when targeting Journal of Financial and Quantitative Analysis (JFQA) or deciding whether a finance manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Financial and Quantitative Analysis (journal-of-financial-and-quantitative-analysis)

## Journal positioning

The Journal of Financial and Quantitative Analysis is an elite field journal in finance, published with Cambridge University Press and based at the University of Washington Foster School of Business, known for quantitatively careful empirical corporate finance and asset pricing with attention to methodological soundness. It sits in the top elite tier just below the finance "top-3" (JF/JFE/RFS): JFQA rewards clean, well-measured, technically disciplined work rather than the broadest splash. The readership is the academic finance profession.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the JFQA / Cambridge site and the editorial submission system.

## When to trigger

- The author names JFQA (or the elite-field tier) as the target venue.
- A finance paper is quantitatively careful and well-identified but narrower than a top-3 contribution, and the author wants a strong field home.
- An applied paper using financial data needs re-framing as a methodologically clean finance contribution.
- The author needs JFQA's desk-reject risks and a credible top-3 / elite-field alternative list.

## Scope & topic fit

- Empirical asset pricing, cross-section of returns, factor models, with rigorous measurement and inference.
- Corporate finance, governance, M&A, capital structure, payout, with credible identification.
- Market microstructure, derivatives, fixed income, banking, and household finance with a quantitative bent.
- Quantitative methods of particular relevance to finance researchers, and theory as well as empirical work: JFQA says it publishes both.
- Methodologically careful empirical work where the measurement and econometrics are the point of pride.

## Method & evidence bar

- JFQA prizes quantitative care: correct standard errors, sensible measurement, and inference that holds up to scrutiny.
- Asset-pricing empirics meet current standards (multiple-testing/p-hacking, factor-zoo skepticism, out-of-sample and placebo evidence).
- Corporate-finance causal claims need a real source of variation with modern DiD/IV/RDD rigor and pre-empted confounders.
- Theory should have clear financial-economics implications; structural work must be identified and its empirical implementation transparent.

## Structure & house style

- The introduction states the question, the mechanism, the identification, and the headline magnitude early, and explains why it matters for finance.
- Distinguish the contribution from the nearest top-3 and JFQA papers explicitly; "no one has tested X" is not a contribution.
- JFQA requires a one-paragraph abstract of at most 100 words; its official pages do not state a JEL-code requirement. An online/Internet Appendix carries robustness and secondary results.
- Exhibits report economic magnitudes (not only t-stats); the central result should be readable from one table.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official submission page: https://jfqa.org/submissions/ (verified 2026-11-24 in the depth pack); code policy: https://jfqa.org/jfqa-code-sharing-policy/.
- Verified essentials, as of 2026-11-24:
  - Double-anonymized review: author details and acknowledgments go only in a separate title-page file.
  - Abstract of one paragraph, at most 100 words. No fixed page or word limit, but excessively long papers are likely to be desk rejected.
  - Fee USD 350; USD 275 is refunded if the paper is not sent to a reviewer.
  - Accepted papers post code, data (or a pseudo dataset), and a read-me to the JFQA Dataverse; request exceptions on the initial submission. JFQA does not take back papers it has rejected unless the revision is substantially a new paper and the cover letter names the earlier rejection and explains why it is new; otherwise it is desk rejected and the corresponding author is barred for one year.
- For the full workflow install `jfqa-skills`.
- Re-check the fee, the funding-information request, and the AI and authorship policy on the day you submit.
- Re-check the current data/code and online-appendix requirements and any replication expectations.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this result matters to the academic finance profession.
- [ ] The contribution is stated as mechanism / identification / measurement, not as a significant coefficient.
- [ ] The introduction positions the paper against the most recent top-3 and JFQA work on this question.
- [ ] Measurement, standard errors, and robustness meet current quantitative standards.
- [ ] Disclosure, data sources, and the online appendix are ready.

## Common desk-reject triggers

- A "new anomaly / new factor" paper that does not clear the multiple-testing and robustness bar.
- A corporate-finance regression with endogeneity and no credible source of variation.
- Sloppy measurement or inference in a journal that explicitly values quantitative care.
- A paper that is really accounting or economics framed as finance, or a thin contribution better suited to a broad-volume outlet.

## Re-routing decision

- Top-3 importance → `journal-of-finance`, `journal-of-financial-economics`, `review-of-financial-studies`.
- Peer elite-field venues → `review-of-finance`, `journal-of-corporate-finance`, `journal-of-financial-intermediation`.
- Banking/markets/international → `journal-of-banking-and-finance`, `journal-of-financial-markets`, `journal-of-international-money-and-finance`.
- Narrower empirical-methods papers → `journal-of-empirical-finance` (quantitative methods relevant to finance are in scope here); quantitative/derivatives theory → `mathematical-finance`; practitioner-relevant → `financial-management`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Financial and Quantitative Analysis
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the measurement / identification clear the elite-field bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / disclosure / online appendix / data>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
