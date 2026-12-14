---
name: tjyj-simulation
description: "Use when reviewing an estimator simulation, model calibration or numerical verification for 《统计研究》 (Statistical Research). Audit random-number provenance, failed runs, Monte Carlo error and links from claimed properties to derivations and executable evidence."
---

# 《统计研究》 · 模拟与校准 | Simulation and calibration

Review the supplied simulation or calibration against the exact property the manuscript claims. A finite experiment cannot establish a general theorem, and matching a calibration target cannot independently validate that same target. Under the [journal’s data specification](../../resources/official-source-map.md), the random-number process, computing environment, executable materials and supporting derivations matter alongside the displayed table.

## Recover the trial design

Write a run key for each design point: data-generating process version, parameter vector, sample size, dependence structure, missingness, estimator settings, replication identifier and random stream. Identify the population quantity or known truth. Some apparent bias is an estimand mismatch: for example, a sample-weighted mean compared with an unweighted target. Do not select a new target after inspecting which method wins.

Trace the seed to the random-number generator and the software and operating-system versions. If the computation is parallel, check stream assignment by replication and whether changing worker order changes results. A single global seed need not reproduce a multithreaded run. For paired comparisons verify that methods really share draws and that a method’s internal resampling cannot perturb the data drawn for the next method.

## Audit success and failure together

Retain counts for attempted, converged, admissible and scored replications for each estimator. Distinguish nonconvergence, inadmissible estimates, absent standard errors and valid extreme estimates. Ask which denominator the result uses and whether failures concentrate in difficult designs.

Example: 1,000 independent attempts produce 950 usable intervals, of which 903 cover the target. Conditional coverage is 903/950 ≈ 95.05%. The share of attempts yielding a covering interval is 903/1,000 = 90.3%. They answer different questions. Failed fits cannot quietly disappear from a claim of reliability. Neither fraction alone justifies a general statement about all sample sizes.

For independent Bernoulli coverage indicators, report the Monte Carlo standard error `sqrt(p*(1-p)/R)` with the stated denominator. At 95% and 1,000 independent draws this is about 0.69 percentage points. A small difference from nominal coverage may be simulation noise. For paired methods, estimate uncertainty using per-draw differences on a declared common set; do not treat shared draws as independent groups.

## Separate calibration, evaluation and proof

Locate the target statistics, units, source vintages, objective weights, constraints, stopping criteria and starting points. Compare fitted and held-out moments separately. If several parameter vectors fit equally well but imply opposing conclusions, flag weak identification of the conclusion rather than choosing the most convenient optimum. State which empirical moments come from the same source and may have correlated errors.

For a numerical check of an analytical result, link each lemma, proposition and corollary to the relevant derivation. Identify where simulated parameters violate assumptions; label that cell a stress test, not a failed proof. Review the [replication handoff](../tjyj-replication/SKILL.md) for the specification’s separate language about proofs and calibration.

Return the run registry, denominator reconciliation, numerical precision limits and a list of affected exhibits. When an authorized environment exists, use [execution-with-mcp](../../resources/shared/empirical-methods/execution-with-mcp.md) for a small deterministic rerun before a full job. Preserve the original log and distinguish a successful smoke test from reproduction of every reported cell.

## Worked diagnostic: exactly matched is not independently validated

```text
Synthetic inputs: mean 20 and variance 4, both calibration targets.
Reported check: simulated mean 20 and variance 4 after minimization.
Finding: agreement tests the calibration routine, not external validity.
Held-out quantity listed by the author: the upper decile, not yet scored.
Next step: locate its independent source, vintage and uncertainty. Check
that the fitted parameters were frozen before the comparison.
If the upper decile influenced tuning, label it another fitted moment.
Do not backfill a successful check or treat a missing validation exercise
as evidence against the fitted parameter values themselves.
```
