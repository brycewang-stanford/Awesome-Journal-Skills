---
name: journal-of-international-economics
description: Use when targeting Journal of International Economics (JIE) or deciding whether an international trade or international macro/finance manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of International Economics (journal-of-international-economics)

## Journal positioning

The Journal of International Economics (JIE) is the field flagship for both international trade and international macro/finance, publishing the most consequential theory and empirics on the international economy. The paper that wins here advances how the field understands trade flows, gains from trade, exchange rates, capital flows, or global imbalances — through a quantitative trade model, an open-economy macro model, or a credibly identified empirical study. The readership spans trade and open-economy macro economists, so the contribution must matter to one of those communities, not merely apply a familiar method to international data.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the publisher's own site or submission system.

## When to trigger

- The author names JIE (or a top international outlet) as the target venue.
- A paper studies trade, exchange rates, or capital flows and the author is choosing among international and general/field venues.
- An applied or theory paper needs re-framing so the international mechanism — trade gains, transmission, openness — is the contribution.
- The author needs this venue's desk-reject risks and a credible trade / international-macro alternative list before submitting.

## Scope & topic fit

- International trade: theory and empirics of trade flows, gains from trade, firms and exporters, global value chains, trade policy, and tariffs.
- Quantitative trade models: gravity, Eaton-Kortum / Melitz-class frameworks, and counterfactual analysis of trade and policy.
- International macro and finance: exchange rates, current accounts, capital flows, global imbalances, sovereign debt, and international transmission.
- The aims also name country or regional growth and development, international factor mobility, and spatial economics.
- Open-economy mechanisms studied with discipline, whether through structural quantitative models or credible empirical identification.

## Method & evidence bar

- Quantitative trade models are expected to be disciplined to data, with transparent mechanisms and defensible counterfactuals — not a calibration that asserts its conclusion.
- Empirical trade and international macro need credible identification (policy shocks, gravity with proper fixed effects and inference, instruments) and pre-empted confounders.
- Open-economy macro models need a clear mechanism and a reason their quantitative answer differs from existing frameworks.
- Robustness across specifications, samples, and parameterizations is expected; inference must match current standards.

## Structure & house style

- The introduction states the international question, the model or identification, the mechanism, and the quantitative headline, and says why it matters for trade or open-economy macro.
- Make the contribution explicit against the closest quantitative-trade or international-macro work; connect the model to the empirical or counterfactual design.
- The journal caps the abstract at 150 words and asks for 1-7 keywords; the January 2024 guide also asked for up to 6 JEL codes, which could not be confirmed in the current one. An online appendix carries derivations, additional counterfactuals, and robustness.
- Exhibits report magnitudes, gravity estimates, impulse responses, or counterfactual effects; the central mechanism should be legible from a key figure or table.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.sciencedirect.com/journal/journal-of-international-economics/publish/guide-for-authors (verified 2026-12-27 in the depth pack; the live page refuses automated reads, so it was read by search rendering, with an archive snapshot of 2024-01-22 as the older edition).
- Verified essentials, as of 2026-12-27:
  - Single-anonymized review, typically with at least two reviewers.
  - Abstract of at most 150 words; 1-7 keywords; highlights encouraged. No limit is stated for regular papers; Short Papers are at most 6,000 words and 5 exhibits, with a separate word-count PDF.
  - Fee USD 190, nonrefundable; USD 95 when all authors are PhD students.
  - Results must be replicable, with programs and data available at the JIE repository. A Previously-Reviewed Papers route takes papers from the top-5 journals (AER, JPE, Econometrica, QJE, REStud) with the decision letter and all reports.
  - Always upload the Word file from Elsevier's competing-interests tool; declare generative-AI use in a section before the references; deposit and link research data at submission, or state why it cannot be shared.
- For the full workflow install `jie-skills`.
- Re-check the online-appendix policy, which was not read, and whether JEL codes are still asked for.
- Re-check the current code-and-replication-package expectation and any structured-submission requirements on the editorial system.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating why a trade or international-macro economist should change their view because of this paper.
- [ ] The contribution is stated as mechanism / quantitative result / identification, not as model fit or significance.
- [ ] The introduction positions the paper against the current quantitative-trade / international-macro frontier.
- [ ] The quantitative model is disciplined to data with defensible counterfactuals, empirical identification is credible, or, for a theory paper, the result is original and matters for trade or open-economy macro.
- [ ] The replication package (code, data, calibration/estimation targets) is ready and reproducible.

## Common desk-reject triggers

- A quantitative trade or open-economy model with one extra feature and no new mechanism or counterfactual insight.
- Gravity or trade regressions with wrong fixed-effect structure, improper inference, or no credible identification.
- A calibration that hits targets without a transparent mechanism or defensible counterfactual.
- A domestic applied or macro paper with no genuine international dimension framed as international economics.

## Re-routing decision

- General-interest international at top-5 ambition → `american-economic-review`; strong open-economy macro just below that bar → `aej-macroeconomics`.
- Closed-economy quantitative macro and monetary transmission → `journal-of-monetary-economics`; money/banking-international → `journal-of-money-credit-and-banking`.
- Long-run growth and cross-country development with no trade or open-economy core → `journal-of-economic-growth`; trade-and-development in low/middle-income settings → `journal-of-development-economics`.
- IO of firms/markets without an international core → `rand-journal-of-economics`; general theory in which trade is only the setting → `journal-of-economic-theory` (trade theory itself is in scope here).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of International Economics
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the theory / quantitative model / identification clear this venue's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <submission system / fee / online appendix / replication package / formatting>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
