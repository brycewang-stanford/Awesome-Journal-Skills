# External Tools for The World Bank Economic Review

The rows follow the journal's two tests, credible identification and use for policy, and its rule that data and code be released.

## Data from developing countries

| Tool or source | Use |
|----------------|-----|
| LSMS household surveys | Consumption, income, farming and labor. Cite country, round and version, and state the recall period |
| DHS | Health, fertility, schooling and assets. Give the round and the registration step a replicator needs |
| Census and administrative records (enrollment, tax, land, firm registries) | Large samples and exact eligibility scores. Check who is missing, above all the informal sector |
| Original survey instruments and enumerator manuals | Go in the replication package for studies that collected their own data |
| Deflators, PPP factors and exchange rates, with sources | Make amounts comparable across years and countries; rerun the main result with another choice |

## Identification

| Tool or source | Use |
|----------------|-----|
| AEA RCT Registry or OSF Registries | Register the trial and analysis plan; report departures from it |
| Balance and attrition table, Lee bounds | Show who dropped out of each arm and how much it could matter |
| [`code/stata/03_did_modern.do`](code/stata/03_did_modern.do) | Reforms introduced by district or year: Bacon decomposition, cohort-robust estimates, leads |
| [`code/stata/05_rdd.do`](code/stata/05_rdd.do) | Poverty-line and proxy-means-test cut-offs, with density and donut checks for altered scores |
| [`code/stata/08_robustness.do`](code/stata/08_robustness.do) | Leave out a region, wild cluster bootstrap with few districts, placebo timing |
| Robustness log ordered by doubt | One line per check: the referee's worry, the test, the result, and whether it stays in the 40 pages or moves online |
| StatsPAI or Stata MCP ([`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md)) | Fit and audit the design; `romano_wolf` for many outcomes, `conley` for spatial correlation |

## From estimate to policy

| Tool or source | Use |
|----------------|-----|
| Program budget and unit costs | Compute cost per additional child enrolled, household reached or outcome gained |
| Population data for the scale-up group | Compare the people whose behavior you measured with those a national program would reach |
| Price and wage data from treated and untreated areas | Look for market responses that would change the effect at scale |

## Release and submission

| Tool or source | Use |
|----------------|-----|
| Data dictionary and README with an exhibit-to-script map | Let a stranger rebuild each table. Start from the [`code/`](code/) skeleton |
| Synthetic or public extract | Lets the code run when a statistics office does not allow the microdata to be posted |
| Repository that issues a DOI | Supplies the link for the "Data availability" section at the end of the paper |
| WBER archive (https://academic.oup.com/wber) | Find the estimate you revise, and check that the paper is not a survey for the World Bank Research Observer |
| Page count of the final PDF | At most 40 pages, with references and in-paper appendices counted |
| `python3 tools/preflight.py paper.pdf --venue wber-skills`, run from a clone of this repository | Checks length, JEL codes, required statements, numbering and citations |
