# External Tools for Organization Studies

Most OS papers rest on fieldwork, archives or interviews, so the main tools are records that let a reader follow the path from material to theory. The statistical code in this pack is for the quantitative minority.

## Fieldwork, interviews and archives

| Tool or source | Use |
|----------------|-----|
| Field log (dates, sites, hours, your role) | Supports the account of access and immersion in the methods section, and the table of data sources |
| Interview register and guide | Records who, when, in what role and with which version of the guide |
| Archive or document inventory | For historical work: what the archive holds, what is missing, and who made the record |
| Reflexive memos | Raw material for the passage on how your position shaped access and interpretation, which reviewers here may ask for |
| Pseudonym key, kept apart from the data | Masks sites and people consistently in quotations, tables and figures |

## From material to theory

| Tool or source | Use |
|----------------|-----|
| Codebook with first-order codes, second-order themes and aggregate dimensions | Source for the data-structure figure. Note who coded and how disagreements were settled |
| Evidence table (construct, code, quotation or document extract) | Holds the supporting quotations, so the text keeps only the few that carry the argument |
| Event chronology and temporal brackets | For process papers: marks turning points and what set off each one. It feeds the labeled arrows in the process figure |
| Negative-case file | Lists what did not fit and how it changed the theory |

## Quantitative papers

| Tool or source | Use |
|----------------|-----|
| [`code/stata/03_did_modern.do`](code/stata/03_did_modern.do) and [`08_robustness.do`](code/stata/08_robustness.do) | Staggered adoption of a practice across organizations, clustered inference and placebo tests |
| [`code/stata/07_mechanism.do`](code/stata/07_mechanism.do) | Evidence on the organizational mechanism, which matters more here than the main coefficient |
| StatsPAI or Stata MCP ([`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md)) | Estimate, audit and export tables. Skip it for interpretive studies |

## Finding the debate and checking the files

| Tool or source | Use |
|----------------|-----|
| OS archive (https://journals.sagepub.com/home/oss) | Trace the debate you join. The theory-only articles in it predate the rule of June 2025 and are not models for a new submission |
| Comparison set: Administrative Science Quarterly, Organization Science, Journal of Management Studies, Academy of Management Review, *Organization Theory* | Check where your closest references appeared. If nearly all are from one of these, ask whether the paper belongs there |
| OS Style and Reference Guide (August 2025; link in the [source map](official-source-map.md)) | APA 7th edition without exceptions, and consistent UK or US spelling |
| Keyword list in the OS ScholarOne system | Four of your 5 to 7 keywords must come from it |
| Separate title page | Carries authors, funding, ethics, consent, competing interests and data availability; none of it goes in the anonymous file |
| `python3 tools/preflight.py paper.docx --venue organization-studies-skills`, run from a clone of this repository | Checks the 13,000-word cap, the 300-word abstract, keywords, citations and placeholders |
