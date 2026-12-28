# External Tools for World Development

The journal takes quantitative, qualitative and mixed-methods work. Use the block that fits, and read the last two blocks in any case.

## Quantitative papers

| Tool or source | Use |
|----------------|-----|
| DHS, LSMS, Afrobarometer | Household, health and attitude data. Cite round and version |
| Second source for the main outcome | Check a survey measure from an informal economy against administrative records or another survey |
| Geocoded data and maps | Show where the program and the outcome are; allow for spatial correlation. Never publish exact locations of vulnerable people |
| [`code/stata/03_did_modern.do`](code/stata/03_did_modern.do), [`04_iv.do`](code/stata/04_iv.do), [`05_rdd.do`](code/stata/05_rdd.do) | Staged policies, instruments and eligibility cut-offs. If none fits, call the finding an association |
| Robustness log ordered by doubt | One line per doubt: the test and a one-line verdict. It replaces a wall of appendix tables |
| StatsPAI or Stata MCP ([`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md)) | Fit and audit a causal design; not for the qualitative part |

## Qualitative and mixed-methods papers

| Tool or source | Use |
|----------------|-----|
| Case-selection note | States the logic (most similar, most different, process tracing) and why these cases can bear the claim |
| Codebook and coding rules | Let another researcher follow how themes were made |
| Theme-by-case matrix, process timeline, quotation table | Display the pattern across the whole body of material, with quotations that disagree |
| Negative-case file | Answers the charge that quotations were hand-picked |
| Integration plan | Says what the survey does and what the interviews do, and where one tests the other |
| Ethics approval, consent form and position statement | Needed for the declarations and for reviewers who ask how access shaped the answers |

## The policy debate

| Tool or source | Use |
|----------------|-----|
| Reports by the World Bank, UNDP, FAO and large NGOs | Show the debate practitioners know. Cite them as positions in that debate, not as settled evidence |
| World Development archive (https://www.sciencedirect.com/journal/world-development) | Find work on your problem from more than one discipline |
| Comparison set: Journal of Development Economics, World Bank Economic Review, Journal of Development Studies, Economic Development and Cultural Change | Write the cover-letter sentence on why the paper needs readers from several fields |

## Files and submission

| Tool or source | Use |
|----------------|-----|
| Data dictionary, versioned scripts and replication README | Due with the revised version of any empirical, simulation or experimental paper, and published with the article |
| Early note to the editors about restricted data | Send it with the first submission; the journal does not consider later requests |
| Two versions of the data statement | One for review without links that reveal the authors, one for publication with the deposit |
| Highlights page | 3 to 5 points of at most 125 characters each, not counting spaces (rule last read 2026-06-28) |
| `python3 tools/preflight.py paper.docx --venue world-development-skills`, run from a clone of this repository | Checks length, the 250-word abstract, keywords, statements and citations |
