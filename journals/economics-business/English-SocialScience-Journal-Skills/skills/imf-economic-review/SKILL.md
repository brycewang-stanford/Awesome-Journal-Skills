---
name: imf-economic-review
description: Use when targeting IMF Economic Review or deciding whether an international macro / finance manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# IMF Economic Review (imf-economic-review)

## Journal positioning

IMF Economic Review is the official research journal of the International Monetary Fund, published by Palgrave Macmillan / Springer Nature, and its flagship outlet for international macroeconomics and finance. It publishes open-economy macro, exchange rates, capital flows, sovereign debt, financial crises, and global imbalances, with a policy-relevant slant aimed at the international monetary and financial system. What wins here is rigorous theory or empirics on cross-border macro-financial questions that also speaks to policy. The readership is international-macro economists and policy researchers, including central banks and international institutions.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Springer / journal site and the submission system.

## When to trigger

- The author names IMF Economic Review as the target venue.
- An international-macro or macro-finance paper has a global / open-economy question and a policy reading, and the author is choosing among macro-finance venues.
- A domestic macro or finance paper needs re-framing around an open-economy or international-system angle.
- The author needs this venue's desk-reject risks and a credible international-macro alternative list.

## Scope & topic fit

- Open-economy macroeconomics: exchange rates, current accounts, global imbalances, international transmission.
- Capital flows, capital controls, the international monetary system, and global financial cycles.
- Financial and currency crises, sovereign debt, banking and macro-financial linkages across borders.
- Monetary and fiscal policy in open economies, spillovers, and international coordination.
- Empirical and theoretical contributions are both welcome when the question is international and policy-relevant.

## Method & evidence bar

- Open-economy theory must deliver interpretable, policy-relevant implications; quantitative DSGE / structural work needs credible calibration or estimation.
- Empirical cross-country and macro-financial work needs careful identification given endogeneity and reverse causality, with attention to small samples and structural breaks.
- Inference standards for panel and time-series macro data must be current; robustness to specification and sample is expected.
- The international and policy dimension must be central, not a footnote.

## Structure & house style

- The introduction should state the international macro-financial question, the mechanism or identification, and the policy stakes for the global system early.
- Frame the contribution against the open-economy macro and international-finance literature, not domestic macro alone.
- Use an abstract and JEL codes; relegate technical derivations, robustness, and additional results to an appendix.
- Exhibits should communicate magnitudes relevant to policy and the international system.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://link.springer.com/journal/41308/submission-guidelines (verified 2026-12-27 from an archive snapshot of 2025-12-07, partly confirmed in a search rendering; the live page returned HTTP 503).
- Verified essentials, as of that date:
  - Review is double-anonymous. Files that identify the authors are returned; contact details and biographies (at most 80 words each) go in a separate file.
  - No page, word, or abstract limit is stated. JEL numbers follow the abstract. Word is preferred; LaTeX needs the compiled PDF plus zipped source.
  - A data availability statement and any conflicts of interest are due at submission. Data, code, and a PDF readme go into an open repository after acceptance; tell the Editor at submission if the data are proprietary.
  - There is no submission fee. Submit through Editorial Manager (https://www.editorialmanager.com/imfe/Default.aspx).
- For the full workflow install `imf-economic-review-skills`.
- Re-check whether length limits have been added, and the JEL, reference-style, anonymization, and disclosure rules.
- Re-check the current data and code / replication policy and any associated archiving requirements.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why this matters for the international monetary and financial system.
- [ ] The contribution is stated as mechanism / identification / quantitative-model insight, not as statistical significance.
- [ ] The introduction positions the paper against recent open-economy macro and international-finance work.
- [ ] Identification or calibration is credible; inference is robust for macro panel / time-series data.
- [ ] Data and code are ready for the replication / availability workflow.

## Common desk-reject triggers

- A closed-economy or purely domestic paper with no international dimension.
- Cross-country regressions with endogeneity and no credible identification or robustness.
- A finance microstructure or corporate-finance paper with no macro / international angle.
- Policy claims unsupported by the model or data.

## Re-routing decision

- Domestic monetary / business-cycle macro → `journal-of-monetary-economics` or `aej-macroeconomics`; money and banking → `journal-of-money-credit-and-banking`.
- Trade and real open-economy questions → `journal-of-international-economics`.
- Core finance (asset pricing / corporate / banking) → `journal-of-finance`.
- Development-focused macro-financial questions → `world-bank-economic-review` or `world-development`; European policy debate → `economic-policy` (commissioned papers only).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IMF Economic Review
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the international macro-finance contribution clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / blinding / JEL / data-code / archiving>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
