# External Tools for Research Policy

Referees here know innovation data well and ask how each variable was built. Most rows below help you answer that question.

## Patent and publication data

| Tool or source | Use |
|----------------|-----|
| Patent office records, with office and years stated | Define the sample. Say which office's patents you count and why that suits your firms |
| Patent family definition (DOCDB or INPADOC) | Avoid counting one invention several times. Name the definition in the text |
| IPC or CPC classes, with version | Assign technical fields and build measures such as originality, generality and technological proximity; give the formula |
| Citation file that separates applicant from examiner citations | Remove self-citations, test results without examiner citations, and apply a fixed window for recent years |
| Matching record (patents to firms, inventors or regions) | Document the matching and name-disambiguation steps, with error rates from a hand-checked sample |

## Surveys and cases

| Tool or source | Use |
|----------------|-----|
| Firm innovation surveys of the CIS type | Reach innovation that never becomes a patent. Report sampling frame, response rate and non-response checks |
| Marker variable or separate respondents | Deal with common-method bias in the design; Harman's test alone is not enough |
| Case protocol, coding scheme and evidence table | Show why each case was chosen and how quotations became constructs |
| Integration note for mixed methods | One paragraph on what each part does for the other, so the paper does not read as two |

## Estimation

| Tool or source | Use |
|----------------|-----|
| Fixed-effects Poisson, PPML or negative binomial command | Patents and citations are counts with many zeros. The pack's code has no count-model template, so write and document your own |
| [`code/stata/03_did_modern.do`](code/stata/03_did_modern.do) | Policies introduced in stages: subsidies, missions, reforms of intellectual property |
| [`code/stata/05_rdd.do`](code/stata/05_rdd.do) | Grant or subsidy programs with an eligibility cut-off, with density and bandwidth checks |
| [`code/stata/08_robustness.do`](code/stata/08_robustness.do) | Another innovation measure in place of the main one, a dominant sector dropped, wild cluster bootstrap with few regions or laboratories |
| StatsPAI or Stata MCP ([`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md)) | Fit a causal design and list the checks still owed |

## Scope and submission

| Tool or source | Use |
|----------------|-----|
| Tally of your reference list by field | If nearly every item is from an economics or management journal, the paper risks being returned as out of scope. Fix the question before the list |
| Research Policy archive (https://www.sciencedirect.com/journal/research-policy) | Find the three to six papers whose argument you extend or contest |
| Current editor list on the journal's editorial-board page | Choose the handling editor, then check shared institutions, collaborations and relationships over the past five years for every author |
| Highlights file | 3 to 5 points of at most 85 characters each, spaces included, in a separate editable file |
| `python3 tools/preflight.py paper.pdf --venue research-policy-skills`, run from a clone of this repository | Checks length, abstract, keywords, required statements and citations |
