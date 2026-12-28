# External Tools for Journal of Money, Credit and Banking

Official rules are in [`official-source-map.md`](official-source-map.md). Access terms for restricted data change; check with the provider before you build a design on them.

## Data

| Source | Use it to |
|--------|-----------|
| Bank Call Reports | Build bank-level balance sheets, income, capital ratios and deposit rates. Follow each RSSD identifier through mergers |
| Y-9C reports | Work at holding-company level. Use them when decisions are taken by the group, and say why you chose that level |
| FRED | Get revised macro and interest-rate series, with base year and seasonal adjustment noted |
| ALFRED (real-time vintages) | Use the data the policymaker saw, for any question about policy decisions |
| Rate changes in tight windows around FOMC or ECB announcements | Measure monetary surprises, and keep the announcement timestamps |
| Greenbook and Blue Chip forecasts | Remove the information effect: relate the surprise to forecast revisions before calling it a policy shock |
| Credit registers and supervisory loan data | Compare several banks lending to the same firm, which is how firm×time fixed effects absorb demand. State the access route |
| RSSD merger crosswalk | Combine acquirer and target before the merger, so that a takeover does not look like loan growth |

## Estimation

| Tool | Use it to |
|------|-----------|
| VAR and local-projection routines with bootstrap or HAR bands | Produce impulse responses, compare the two methods, and vary lags, ordering and sign restrictions. The code kit here has none, so write your own |
| DSGE or banking-model solver | Map each parameter to a moment and run the policy counterfactual. Also outside the kit |
| [`03_did_modern.do`](code/stata/03_did_modern.do) | Study regulation that reached banks at different dates, with event-study leads and a Bacon decomposition |
| [`04_iv.do`](code/stata/04_iv.do) | Test a credit-supply instrument: effective F and weak-instrument-robust intervals |
| `reghdfe` and `boottest` (install lines in [`00_master.do`](code/stata/00_master.do)) | Absorb firm×quarter effects, cluster by bank and quarter, and correct inference when there are few banks |
| StatsPAI tools in [`execution-with-mcp.md`](shared/empirical-methods/execution-with-mcp.md) | Run `twoway_cluster` and `wild_cluster_bootstrap`, and let `audit_result` list missing checks |

## Submission

| Tool | Use it to |
|------|-----------|
| [OSU submission instructions](https://economics.osu.edu/about-us/journal-money-credit-banking/submission-instructions) | Confirm the fee, the 40-page recommendation and what counts toward it |
| [Editorial Express for JMCB](https://editorialexpress.com/cgi-bin/e-editor/e-submit.cgi?dbase=jmcb) | Upload manuscript and cover letter, both as PDF. Wiley's own systems are not used |
| "Data Waiver Request" document | Ask for an exemption on the day you submit if supervisory or register data cannot be shared, with the access path written out |
| `python3 tools/preflight.py paper.docx --venue jmcb-skills` (from the repository root) | Check citations against the reference list, exhibit notes, and abstract numbers against the tables |
| Shock, size, units, horizon: a four-line note under each impulse response | Make the figure readable without the text |
