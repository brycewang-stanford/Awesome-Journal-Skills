# External Tools for IMF Economic Review

Data, software and checks an open-economy paper for this journal calls on. Record the release or download date of every series: later revisions change results.

## Data

| Source | What to use it for |
|--------|--------------------|
| IMF International Financial Statistics (IFS) | Exchange rates, reserves, interest rates and prices for many countries |
| Balance-of-payments statistics (BOP) | Gross and net capital flows. State which you use, and report the other as a check |
| World Economic Outlook database (WEO) | Growth, fiscal and external balances, and forecasts. Releases differ, so name the one you took |
| BIS statistics | Cross-border bank lending and debt securities, for spillovers and exposure to foreign currency |
| World Bank data and national accounts | GDP for scaling flows, and controls for low-income countries |
| EPFR fund flows | High-frequency portfolio flows and the investor base. Commercial: share the cleaning code and the route to a license, not the series |
| Bloomberg, Refinitiv, Datastream | Sovereign spreads, currencies, and futures prices around policy announcements. Licensed, so the same rule applies |
| VIX or another global-cycle factor | Separates your policy variable from the global financial cycle |
| Central-bank or IMF files under agreement | Intervention logs and program data. Never deposit them; give the build script and tell others whom to ask |
| Your own event list | Program dates, restructurings, capital-flow measures. Deposit it in full with the coding rules |

## Analysis

| Tool | What to use it for |
|------|--------------------|
| `csdid`, `eventstudyinteract`, `did_multiplegt_dyn` in Stata | Countries that adopt controls or rules at different dates. Templates are in [`code/stata/03_did_modern.do`](code/stata/03_did_modern.do) |
| `xtscc` in Stata, or Driscoll–Kraay errors in R's `fixest` | Errors correlated across countries |
| `boottest` | Wild cluster bootstrap when the panel has few countries |
| `weakivtest` and `weakiv` | Instruments built from policy surprises: effective F and Anderson–Rubin intervals; see [`code/stata/04_iv.do`](code/stata/04_iv.do) |
| Leave-one-country-out loop | A coefficient plot with each country dropped in turn, for the main text |
| Solver for a small open-economy model | Counterfactuals. Keep a list of which parameters are calibrated, estimated or free, with the source of each |
| Coverage table or map | Countries by years, balanced or not, by income group |
| [`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md) | Runs and audits the estimates where StatsPAI or Stata is connected |

## Checks before submission

| Check | What it catches |
|-------|-----------------|
| Units pass over every table and abstract number | Effects in percent of GDP or basis points; one convention for dollars or local currency, gross or net |
| Anonymity sweep of the main file and every exhibit file | Author details lead to a return for correction |
| File route | Word with separate exhibit files, or a PDF with the zipped LaTeX source. A PDF alone is returned |
| Data availability statement | Due at submission; one sentence is enough. Tell the editor then if data are proprietary |
| Repository for the replication package | Harvard Dataverse, Open ICPSR or Zenodo. The policy also names OSF, which no longer takes new projects |
| `tools/preflight.py` (repository root) | Compares the file with the journal's stated rules: `--venue imf-economic-review-skills` |
| Editorial Manager, https://www.editorialmanager.com/imfe/Default.aspx | The submission site |

Rules and dates are in [`official-source-map.md`](official-source-map.md).
