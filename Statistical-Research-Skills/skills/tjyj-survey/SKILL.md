---
name: tjyj-survey
description: "Use when a 《统计研究》 (Statistical Research) manuscript generalizes from a household, enterprise or questionnaire sample. Check its sampling frame, calibration weights, response process, design uncertainty and evidence of fieldwork before accepting a population claim."
---

# 《统计研究》 · 调查与权重 | Survey evidence

Inspect the author’s design, not individual respondents. The [《统计研究》 data specification, section I](../../resources/official-source-map.md) links survey claims to fieldwork documentation. Ask for an aggregate disposition table, blank instrument and design description before considering access to microdata. Do not request personal identifiers, recordings or signed agreements when a description of their existence and access conditions is enough.

## Draw the path to the estimate

Write one row per sampling stage: target population → frame → selected units → eligible units → completed interviews → estimation sample. Record the unit, period, count, exclusions and whether it has a known selection probability. A sample of enterprises and a sample of employees have different targets even if the same establishments respond. Distinguish a business register’s coverage gaps from refusals by businesses it lists.

For a probability design, follow a record from its selection probability through base weight, nonresponse adjustment, calibration and any trimming. Check that the manuscript identifies the source and reference date of calibration totals. For a voluntary panel, do not manufacture inclusion probabilities; list auxiliary variables used for adjustment and population segments missing entirely. Matching marginal totals is not proof of representativeness within cells.

## Rebuild one reported number

Use an invented check case. Stratum A has 80 target units and 8 of 10 respondents reporting yes. B has 20 target units and 1 of 10 reporting yes. Equal weighting gives 9/20 = 45%; weighting to the two target counts gives (80 × 0.8 + 20 × 0.1)/100 = 66%. The 21-percentage-point difference identifies a weighting dependency, not a proven correction for nonresponse. State which rate the paper displays and whether the weights align with its claim.

For unequal-probability designs, inspect the variance estimator too. Look for strata, primary sampling units, replicate weights or a justified approximation; treatment of singleton strata; and domain estimation rather than deletion of outside-domain units when the design needs them. If only final weights are available, state which precision claims cannot be independently reproduced. Do not report nominal sample size as effective sample size.

## Check the instrument and evidence chain

For an ordered response scale, distinguish refusal, a substantive middle category, structural non-applicability and a recorded zero. Ask whether a change of mode, question order or coding coincides with the reported trend. Compare weighted category counts before and after exclusions. The [journal examples](../../resources/exemplars/library.md) show why measurement choices matter, not a mandatory model.

For fieldwork, locate dates, places, sample size, selection method and authenticity evidence. For case or questionnaire work, inventory the plan, timeline, interview or survey outline and coding process. Record a proof document as **held under restricted access** if appropriate; do not insert its identifying contents in the blind manuscript. Route conflicts between verification and blinding to [anonymity](../tjyj-anonymity/SKILL.md).

Return one discrepancy table with columns `claim | target | sample/base | weight | uncertainty | missing evidence`. In an authorized local rerun, follow [execution-with-mcp](../../resources/shared/empirical-methods/execution-with-mcp.md) and log the design specification alongside estimates, not only the final coefficients. Send the aggregate counts and permitted attachments list to [replication](../tjyj-replication/SKILL.md); no external transfer is part of this check.

## Synthetic coverage finding

```text
Frame: 1,000 establishments, of which 120 opened this year.
Invite list: only the 880 continuing establishments.
Responses: 660. Response among invited units: 75%.
Question: can adjusting the 660 observations to sum to 1,000 recover
an all-establishment estimate?
Finding: new entrants had zero invitation probability. A larger weight
on continuing firms cannot supply an observed entrant response.
Action: locate a supplementary sample or an explicit model assumption.
Without either, flag the all-establishment label and identify the
continuing-firm population actually represented. Keep the fieldwork
evidence separate from the anonymous sample flow shown to reviewers.
```
