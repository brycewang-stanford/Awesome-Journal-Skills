---
name: rt-execution-bridge
description: Use when an empirical analysis should be RUN and audited, not just advised — DiD, IV, RDD, synthetic control, DML, multiple-testing, sensitivity. Maps the design to the concrete StatsPAI / Stata MCP tools in this environment and reports the fitted, audited number. Defers result placement and house style to the target journal's pack.
---

# Execution Bridge (rt-execution-bridge)

Close the last mile: turn "you should use a heterogeneity-robust DiD / weak-IV-robust CI /
multiple-testing correction" into an actual fitted, audited estimate. Full map +
orchestration spine + validated worked-examples (DiD / IV / RDD / synthetic-control / DML):
[`shared-resources/empirical-methods/execution-with-mcp.md`](../../resources/shared/empirical-methods/execution-with-mcp.md).

## When to trigger

- You have data and a design and need the actual estimate + its diagnostics.
- A reviewer objection (real or simulated) needs an executed answer (e.g. "TWFE is biased
  under staggered adoption with heterogeneous effects" → run Callaway–Sant'Anna + Goodman-Bacon).

## The spine (always)

1. `detect_design` → `preflight` / `recommend` → fit with `as_handle=true`.
2. `audit_result(result_id)` — enumerate the checks the design still owes; run each
   `suggest_function` it names.
3. Design-specific sensitivity from the handle (`honest_did_from_result`,
   `sensitivity_from_result`, `evalue_from_result`; an E-value for a mean difference needs
   the outcome's standard deviation in `sd`).
4. `bibtex(keys=[…])` for citations — never invent references.

A function that is not on the server's own tool list runs through
`call_function(function="<name>", arguments={…}, result_id=…)`; look up its parameters with
`describe_function` first.

## Design → tools (summary; full table in the canonical doc)

- **Staggered DiD:** `callaway_santanna` / `sun_abraham` + `bacon_decomposition` + `honest_did_from_result`.
- **IV:** `iv` + `effective_f_test` + `anderson_rubin_ci` (weak-IV-robust).
- **RDD:** `rdrobust` + `rddensity` / `mccrary_test`.
- **Synthetic control:** `synth` / `sdid` + placebo inference.
- **DML / high-dim:** `dml` + `dml_diagnostics` (overlap) + `dml_sensitivity` (omitted-variable
  bias; `plr` and `irm` fits only, it refuses the IV models). `oster_delta` / `oster_bounds`
  and `sensemakr` do the same job for a linear regression with controls, not for the DML fit.
- **Multiple testing / inference:** `romano_wolf`, `twoway_cluster`, and `wild_cluster_bootstrap`
  for few clusters (OLS coefficients only; when few clusters are *treated*, add `ri_test` or
  `did_few_treated`). For a Callaway–Sant'Anna estimate with few clusters, use `cs_jackknife`.
- **Exhibits:** `did_summary` → `did_summary_to_latex` straight from the handle; report
  the per-method rows, because its top-level estimate is a mean across methods and its `se` is
  the spread between them, not a standard error. `regtable` /
  `etable` take fitted results, not a `result_id`, so call them in Python
  (`sp.regtable(fit1, fit2)`).

## Hard rules

1. **Run, don't claim** — every reported estimate/CI/F/bound traces to a tool call.
2. **`bibtex` is the only citation source.**
3. **Method here, placement there** — where the result goes (body vs. appendix, page limit,
   house table style) is the target pack's skills + `official-source-map.md`.
4. **Degrade honestly** — if StatsPAI/Stata are not connected, adapt the `code/` skeleton
   and flag any unverified number.

## Output format

```
【Design】DiD / IV / RDD / SCM / DML / …
【Estimate】point [CI] (estimator)
【Key diagnostic】(first-stage/effective F, pre-trends p, overlap, placebo p, …)
【Audit gaps run】…
【Magnitude】interpretable units
【Next】rt-submission-readiness / the pack's tables-figures skill
```
