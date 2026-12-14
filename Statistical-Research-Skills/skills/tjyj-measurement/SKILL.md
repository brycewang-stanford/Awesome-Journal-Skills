---
name: tjyj-measurement
description: "Use when checking a national-accounting boundary, denominator change, index revision or price–volume decomposition in a 《统计研究》 (Statistical Research) manuscript. Reconcile the reported aggregate with micro units and separate real changes from reclassification."
---

# 《统计研究》 · 核算口径 | Accounting and measurement

When an author reports a jump in a total, index or rate, reconstruct **which quantity moved** before discussing significance. The journal explicitly includes national-accounting methods and official statistics in its [scope](../../resources/official-source-map.md). The reconciliation below is an analytical check, not a prescribed editorial formula. Audit the author’s existing definitions; do not supply the paper’s conceptual framework.

## Pin down a common basis

Make a short register for each series the draft compares. Include the statistical unit (establishment, legal entity or enterprise group), territorial or residence rule, reference period, valuation basis, classification edition, population frame, release vintage, deflator and any seasonal adjustment. “Same database” does not establish comparability.

Find a unit near the boundary. For example, if a service is purchased externally in one year and produced internally in the next, identify which source records it, whether both production and expenditure entries count it, and what treatment the manuscript says is consistent. Request the crosswalk or unallocated amount if the mapping is many-to-many. Do not invent allocation weights to force totals to agree.

## Reconcile before interpreting

For an additive total, compare the old baseline, that baseline on the new basis and the new observation. When the data allow it, show the signed differences and their denominators.

| Synthetic series | Value | Reading |
|---|---:|---|
| Period 0, old scope | 100 | Originally published |
| Period 0, new scope | 112 | Same date; twelve units added by reclassification |
| Period 1, new scope | 119 | Seven more on the comparable basis |

The published-to-current change is 19 units. Comparable growth is 7/112 = 6.25%, **not** 7/100. Twelve plus seven reconciles levels, not percentages with different bases. If the middle cell is unobserved, identify the gap and do not describe all 19 units as growth. See the [reproducible example](../../resources/worked-examples/bridge.md).

## Check the interpretation that survives

- With current prices, separate nominal change from quantity change. Verify that the price series and denominator cover the same product and period. For an additive single-product case, reconcile price, quantity and interaction or state the ordering used. Do not attribute an interaction twice.
- With chain-linked measures, verify the reference year and the author’s aggregation method before using an additive bridge. Nonadditivity need not indicate an error. Keep a reconciliation residual instead of folding it into the largest sector.
- For a share, compare numerator and denominator under each definition. If coverage expands only in the denominator, a declining share need not mean a decline in the numerator. Distinguish percentage changes from percentage points.
- For revisions, freeze the release used for the published comparison and rerun on a common vintage if permitted. Record any irrecoverable historical input. Never reconstruct an unavailable real-time vintage from a later file without labeling the approximation.

## Evidence to return

Produce a bridge with units, source vintage, formula, observed versus imputed cells, discrepancy and the exact sentence or table affected. Pair each unresolved category with the smallest input that could resolve it. Use [execution-with-mcp](../../resources/shared/empirical-methods/execution-with-mcp.md) only for an authorized local computation; retain the original series unchanged. For the journal’s data-provenance requirements, pass retrieval conditions, transformation code and result identifiers to [replication](../tjyj-replication/SKILL.md). An accounting reconciliation checks consistency, not causality.

## Reproduction check: two rows, two different stories

```text
Run from the pack root: python resources/code/check_bridge.py
T1: 100 → 112 → 119. Comparable growth is 6.25%.
A1:  90 →  80 →  76. Comparable growth is -5.00%.
A1 basis change: -10; subsequent change: -4; combined level change: -14.
Do not divide -14 by 90 and label it comparable growth.
Next input if comparability is disputed: the period-0 concordance showing
exactly which observations account for the ten-unit reduction.
A MATCH result verifies arithmetic only. It cannot validate the crosswalk,
the release vintage or the agency’s underlying coverage decision.
```
