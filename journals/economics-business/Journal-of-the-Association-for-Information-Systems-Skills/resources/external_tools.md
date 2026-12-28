# External Tools for Journal of the Association for Information Systems

JAIS prints several kinds of work, and each needs its own tools. Find the block for your paper. The last block applies to every submission.

## Finding the debate

| Tool or source | Use |
|----------------|-----|
| JAIS archive in the AIS eLibrary (https://aisel.aisnet.org/jais/) | Find the theory pieces, reviews and perspectives JAIS has already printed on your phenomenon, so the introduction can answer them |
| The eleven journals on the AIS Senior Scholars' List | Set the search field for a literature review, and check that the introduction reaches beyond your own tradition. The list is in the [source map](official-source-map.md) |
| Search and coding log for a review | Record search terms, dates, inclusion and exclusion rules and coding decisions. The review section wants a method and a theoretical result, not a summary |

## Surveys, experiments and structural equation models

| Tool or source | Use |
|----------------|-----|
| Covariance-based SEM or PLS-SEM software | Fit the measurement model before the paths. Covariance-based SEM suits testing theory with reflective constructs; PLS-SEM suits prediction and formative constructs. Say why you chose one. This pack has no SEM template |
| Reliability and validity table (alpha or composite reliability, AVE, Fornell-Larcker or HTMT) | Show that constructs are reliable and distinct before any hypothesis test |
| Marker variable or unmeasured method factor | Test for common-method bias. Harman's single-factor test alone will not satisfy a reviewer |
| Correlation or covariance matrix with means and standard deviations | Goes in the appendix of every SEM paper; JAIS requires it |

## Economics of information systems

| Tool or source | Use |
|----------------|-----|
| Dated record of the platform rule change, system go-live, breach or staged rollout | Fix the treatment date for each unit. The rollout order needs its own explanation |
| [`code/stata/03_did_modern.do`](code/stata/03_did_modern.do) | Staggered rollouts: Bacon decomposition, `csdid`, `did_imputation`, event study and test of pre-trends |
| [`code/stata/04_iv.do`](code/stata/04_iv.do) | Instruments: effective F with `weakivtest`, Anderson-Rubin inference with `weakiv` |
| StatsPAI or Stata MCP ([`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md)) | Fit the design, then run `audit_result` to list the checks still missing |

## Design science and qualitative work

| Tool or source | Use |
|----------------|-----|
| Held-out test data, named baselines and an ablation table | Show that the artifact beats what a skeptic would use instead, and which design principle earns the gain |
| Field trial, A/B deployment or expert evaluation plan | Tie each result to one design proposition; "it ran" is not an evaluation |
| Coding structure (codes, themes, dimensions) and audit trail | Let a reader follow raw material to construct, with quotations and negative cases |

## Before you upload

| Tool or source | Use |
|----------------|-----|
| JAIS Style Guide PDF (https://aisel.aisnet.org/jais/JAIS_Style.pdf) | Table format, headings and the JAIS exceptions to APA 7th edition |
| Word count with references and appendices, and total page count | The count goes in the cover letter. Compare with 15,000 words and the 65-page ceiling |
| Generative-AI transparency page | Fill it in from a log kept while writing; it is due with every new and revised version |
| Anonymized dataset and codebook | Have them ready: Senior Editors and reviewers may ask to check the data |
| `python3 tools/preflight.py paper.pdf --venue jais-skills`, run from a clone of this repository | Checks length, required statements, citations against references, exhibit numbering and leftover placeholders |
