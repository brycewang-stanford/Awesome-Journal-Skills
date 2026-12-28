# External Tools for Review of Accounting Studies

The first two blocks are for archival papers, the third for models and experiments, the last for every submission.

## Data for archival papers

| Tool or source | Use |
|----------------|-----|
| Compustat | Financial statement items: accruals, provisions, ratios. Record the item names, extract date and screens |
| CRSP | Returns for event windows and capital-market tests. State the benchmark and remove confounding announcements |
| I/B/E/S | Analyst forecasts. Record how actuals are defined, how old forecasts are dropped and how splits are adjusted |
| Audit data and filing or conference-call text | Auditor and disclosure measures. Say how the text was turned into a score |
| Variable dictionary | One line per variable with source field, formula and winsorization. It becomes the variable-definitions table referees use to rebuild the sample |

## Estimation and measurement

| Tool or source | Use |
|----------------|-----|
| Second and third proxies for the main construct | Rerun the main table with another accruals model, disclosure index or information-asymmetry measure |
| [`code/stata/03_did_modern.do`](code/stata/03_did_modern.do) | Standards or disclosure rules adopted at different dates |
| [`code/stata/05_rdd.do`](code/stata/05_rdd.do) | Covenant, index or size thresholds, with a density test for firms that manage their way across |
| [`code/stata/08_robustness.do`](code/stata/08_robustness.do) | Clustering by firm and by firm and year, wild cluster bootstrap for a state or country rule, changes in winsorization, placebo dates |
| Robustness log | One line per check: the objection it answers, the table it is in, the result. Report how many specifications you ran |
| StatsPAI or Stata MCP ([`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md)) | Fit, audit and export tables without retyping; `romano_wolf` adjusts for many outcomes |

## Models and experiments

| Tool or source | Use |
|----------------|-----|
| Assumption list | For each assumption, write what fails without it. Drop those that change nothing |
| Numerical example and comparative-static plot | Check the algebra and show the accounting meaning of each proposition |
| Proof appendix | Full proofs there, intuition in the text |
| Pre-registration, manipulation checks and a power calculation | For experiments: set the sample size for the interaction, not only the main effect. Keep the ethics approval |

## Before you upload

| Tool or source | Use |
|----------------|-----|
| Versioned scripts from raw extract to final table | Referees may ask how the sample was built. RAST requires a data availability statement, not a posted package |
| RAST archive (https://link.springer.com/journal/11142) | Find the closest paper and state the step beyond it |
| Comparison set: The Accounting Review, Journal of Accounting Research, Journal of Accounting and Economics, Contemporary Accounting Research | Test the venue choice: a paper that joins a model to data argues for RAST |
| Anonymity pass over text, file names and metadata | Review is double-blind; look for seminar thanks and "our earlier paper" |
| Payment reminder | The US$500 fee is due online within 7 days of submission, and no invoice is sent |
| `python3 tools/preflight.py paper.pdf --venue review-of-accounting-studies-skills`, run from a clone of this repository | Checks the 150-word abstract, keywords, required statements, numbering and citations |
