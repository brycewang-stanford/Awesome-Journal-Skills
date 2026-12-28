# External Tools for International Economic Review

What a paper for this journal calls on depends on its branch. Find yours below; the checks at the end apply to all four.

## Theory

| Tool or record | What to use it for |
|----------------|--------------------|
| Ranked list of assumptions | The one or two that carry the result at the top, the ones made for convenience below, with what happens when each is relaxed |
| Small numerical example | A counterexample just outside the class where the theorem holds, to show the boundary is real |
| Self-contained proof appendix | Statement, assumptions used and full argument for each result; every lemma proved or cited. It goes before the references |

## Structural and quantitative models

| Tool or record | What to use it for |
|----------------|--------------------|
| Parameter table with sources | Which parameters are estimated, by which moment, and which are taken from outside, from where |
| Sensitivity matrix (Andrews–Gentzkow–Shapiro) | Shows how far each estimate moves when a targeted moment moves |
| Monte Carlo recovery | Simulate from known parameters, then check that the estimator finds them |
| Multi-start estimation log | Starting values, tolerances and objective values, as evidence of a global optimum |
| Second solver or finer grid | Shows that the counterfactual is not produced by the discretization |
| Moments held out of the fit | The table referees look for after the fit table |

## Econometric methods and applied micro

| Tool | What to use it for |
|------|--------------------|
| Simulation design near a real application | Compares your estimator with the one people use now, at sample sizes they have |
| [`code/stata/03_did_modern.do`](code/stata/03_did_modern.do) | `csdid`, `did_imputation`, `bacondecomp` and event-study plots for staggered adoption |
| [`code/stata/04_iv.do`](code/stata/04_iv.do) | `weakivtest` for the effective F, `weakiv` for Anderson–Rubin sets |
| [`code/stata/05_rdd.do`](code/stata/05_rdd.do) | `rdrobust` with bias-corrected intervals, and the `rddensity` test |
| `boottest`, `psacalc` | Few clusters, and how strong an omitted variable would have to be |
| [`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md) | Runs and audits those estimates where StatsPAI or Stata is connected |

## Checks before submission

| Check | What it catches |
|-------|-----------------|
| Page count of the whole double-spaced PDF | More than 50 pages. A single-spaced working paper usually fails |
| Abstract count | 100 words, short enough that the result must come first |
| Source-by-source data audit | Anything that cannot be deposited has to be reported to the editor when you submit, not at acceptance |
| Public repository, with a readme in PDF | Data and programs under the AER-style policy; set it up early, finish it after conditional acceptance |
| Instructions for experiments | Attached in full as an appendix at first submission |
| Submission fee | US$150 or ¥15,000, paid after the upload. Until it arrives the paper is not reviewed |
| `tools/preflight.py` (repository root) | Compares the file with the journal's stated limits: `--venue ier-skills` |
| Editorial Express, http://editorialexpress.com/ier | The submission site; it takes a PDF |

Rules and dates are in [`official-source-map.md`](official-source-map.md).
