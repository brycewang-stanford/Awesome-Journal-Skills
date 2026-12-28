# External Tools for Journal of Management

What a JOM paper needs to have at hand depends on its kind, so the table is grouped that way. Rows come from the designs and checks the `jmgmt-*` skills discuss. The code folder covers archival panel data only; it has nothing for SEM, multilevel models or meta-analysis.

## Surveys, experiments and multilevel studies

| Tool or source | Use |
|----------------|-----|
| Validated multi-item scales and a pilot of any new one | A new construct must be shown to differ from its neighbors. Hinkin (1995) in the [exemplar library](exemplars/library.md) is JOM's own review of scale development |
| Predictor and outcome from different sources or waves | Protection against common-method bias built in before data collection; a Harman test afterwards will not satisfy a methods reviewer |
| CFA and SEM software | Measurement model first (loadings, CR or ω, AVE, HTMT), several fit indices, then paths with bootstrap intervals for indirect effects |
| Multilevel (HLM) software | Teams within firms or employees within teams. Report ICC(1), ICC(2) and r_wg, the centering choice and random slopes |
| Power calculation for the interaction | Moderation is where JOM hypotheses often sit and where samples are often too small |
| Data-integrity log for online samples | Recruitment, pay, bot and attention checks, exclusions, and which steps were planned. JOM wants this under "Data Integrity Safeguards" in the cover letter and the Methods section |

## Archival strategy and entrepreneurship studies

| Tool or source | Use |
|----------------|-----|
| `ivreg2`, `weakivtest`, `weakiv` | Governance, strategy or investment variables that firms choose; see [`04_iv.do`](code/stata/04_iv.do) |
| `reghdfe`, `csdid`, `bacondecomp` | Panel fixed effects and policy changes at different dates; see [`03_did_modern.do`](code/stata/03_did_modern.do) |
| Simple slopes and Johnson–Neyman plots | Every interaction claimed in the hypothesis table needs one |

## Meta-analyses and reviews

| Tool or source | Use |
|----------------|-----|
| Coding protocol, two coders, agreement statistic | Fix inclusion rules and theory-based moderators before coding |
| PRISMA-style flow of the search | Counts against the 50 pages, so keep it to one figure |
| Hunter–Schmidt or Hedges–Olkin estimation with artifact corrections | Report k, N, corrected mean, 95% confidence interval, 80% credibility interval, and Q, I² or τ² |
| Funnel plot, trim-and-fill, Egger's test, PET-PEESE or a selection model | Publication bias, with a sentence on what it does to the theoretical conclusion |
| Review Issue proposal | Seven pages of text and five of references, tables and appendices, in the June window; not for standalone meta-analyses |

## Before submission

| Tool or source | Use |
|----------------|-----|
| JOM Style Guide and the Reporting Requirements for Quantitative Submissions | Reference format, exact p values without stars, full correlation matrix; both are linked in [`official-source-map.md`](official-source-map.md) |
| [`09_tables.do`](code/stata/09_tables.do) with `nostar` in place of `star(...)` and the star note deleted | The template prints stars, which JOM does not allow, and `esttab` adds its own if `star(...)` is merely removed. Export standard errors and exact p values |
| Anonymized data transparency table | Lists overlap with your other papers without naming you |
| `tools/preflight.py` with `--venue journal-of-management-skills` (in a clone of this repository) | Checks the file against the 50-page, 15-word and 250-word limits and the no-stars rule |
| Academy of Management Journal, Strategic Management Journal, Organization Science, Journal of Management Studies | Search for the closest paper of the last few years; one that is missing from the references is the first thing a reviewer will raise |
