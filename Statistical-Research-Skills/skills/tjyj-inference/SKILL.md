---
name: tjyj-inference
description: "Use when auditing descriptive, predictive or causal claims in an existing 《统计研究》 (Statistical Research) analysis. Match each conclusion to its comparison, data vintage, validation design and uncertainty, especially for revised official series and generated indicators."
---

# 《统计研究》 · 结论与推断 | Claim and inference audit

Audit a claim the author has actually supplied. In 《统计研究》 a question about economic change may be answered by a well-defined statistic; it need not be sold as causal. Start with the strongest sentence in the abstract and identify the table, graph or proposition on which it depends. Do not generate the paper’s argument or use a new specification to rescue a preferred sign.

## Identify the comparison

| Claim in the draft | Minimum evidence to inspect | Frequent mismatch |
|---|---|---|
| “The distribution shifted” | Comparable frames, units, prices, weights and distributional summary | A change in region mix interpreted as a within-region shift |
| “The measure predicts turning points” | Real-time inputs, forecast origin, horizon and loss relative to a feasible benchmark | A revised series used as if released at forecast time |
| “The policy raised the rate” | Assignment process, comparison group, timing and assumptions needed for the counterfactual | A policy correlated with pre-existing local trends |
| “The indicator captures vulnerability” | Definition, conditioning set, uncertainty and calibration against the proposed construct | A tail association described as a causal transmission channel |

Treat these as diagnostic questions, not journal-mandated designs. Check the [journal’s scope and AI boundaries](../../resources/official-source-map.md) before requesting further material.

## Stress one link at a time

For a monitoring claim, build an information calendar. A predictor dated March but first published in May cannot support an April forecast made with that observation. Freeze seasonal-adjustment factors, normalization constants, training labels and published data vintages at each origin. A random split can reveal interpolation performance while saying little about future releases. Compare methods at the same origins and examine losses by horizon, especially across revisions or classification breaks. Do not compare errors on different subsets without a common-case result.

For a generated regressor or estimated index, distinguish uncertainty in its construction from uncertainty in the second-stage regression. Check whether the author recomputes all relevant steps inside a resampling scheme appropriate to the design. Resampling individual records may be invalid for a clustered survey or serially dependent series. Identify omitted uncertainty rather than silently substituting a convenient standard error.

For attribution, verify whether treatment, outcomes and inference use compatible units. If treatment varies at province level, many observations within a province do not create independent policy assignments. Inspect the number of independent units, timing variation, spillovers and plausible alternative explanations. Absence of a statistically significant pretrend is not evidence of equivalence. Where support is inadequate, classify the supplied evidence as association, not identified effect.

## Make the request reproducible

Produce a trace line for each consequential claim: `manuscript location → estimand → information available → comparison → uncertainty → limitation`. For a mismatch, give the smallest authorized diagnostic that would change the interpretation, what a contrary outcome implies and which exhibits would need revision. Preserve null and conflicting results.

Use [execution-with-mcp](../../resources/shared/empirical-methods/execution-with-mcp.md) only with permitted tools and inputs. Record the sample mask, vintage identifiers, command and run log for [replication](../tjyj-replication/SKILL.md). Label proposed diagnostics unrun until an artifact exists. If historical releases are unavailable, distinguish a revised-data backtest from a genuine real-time test in both language summaries; do not assert what real-time performance would have been.

## Worked check: hold the information set fixed

```text
Synthetic claim: a March indicator predicts April activity on April 1.
First release: May 8. Final revision: August 12.
Forecast file: August values shifted by one observation.
Result: the calendar does not support a real-time April 1 forecast.
Next check: rebuild the April 1 feature set using only releases available
by that date and compare both models on the same forecast origins.
If the author instead studies retrospective association, no April 1
availability is needed for that narrower interpretation. The current
table still cannot establish a real-time lead. Check both abstracts
for the same distinction.
```
