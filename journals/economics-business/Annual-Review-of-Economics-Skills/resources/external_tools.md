# External Tools for Annual Review of Economics

An AREcon article needs a complete search, a fair weighing of other people's estimates, and files the Production Editor can use. It has no dataset of its own unless it includes a meta-analysis.

| Tool or source | Use it for | Skill |
|----------------|------------|-------|
| EconLit, RePEc, NBER, SSRN | Searching by keyword and again by JEL code, which catches papers filed under a neighboring field. Check whether a working paper has since been published before you cite it | [`arecon-literature-synthesis`](../skills/arecon-literature-synthesis/SKILL.md) |
| Google Scholar, Scopus | Following citations forward from the seed papers, and reference lists backward, until a round turns up nothing you must cite | [`arecon-literature-synthesis`](../skills/arecon-literature-synthesis/SKILL.md) |
| Evidence matrix (one row per study) | Estimand, method and data, size of the finding, how credible it is, and which studies it conflicts with. Only rows with the same estimand may share a magnitude column in a table | [`arecon-tables-figures`](../skills/arecon-tables-figures/SKILL.md) |
| DOI or publisher record of every reference | Confirming that the item exists and is cited correctly. You still have to read it: Annual Reviews also wants it to say what the review claims | [`arecon-submission`](../skills/arecon-submission/SKILL.md) |
| StatsPAI tools `callaway_santanna`, `bacon_decomposition`, `effective_f_test` ([guide](shared/empirical-methods/execution-with-mcp.md)) | Checking a central published estimate when its replication data are public: what a correction for staggered timing does to it, or whether its instrument is strong. Label the result as your re-analysis | [`arecon-evidence-standards`](../skills/arecon-evidence-standards/SKILL.md) |
| Data and code archive for a meta-analysis | Only if the review pools estimates. Then the data-availability statement applies, and publication bias has to be tested | [`arecon-submission`](../skills/arecon-submission/SKILL.md) |
| Journal of Economic Literature, Journal of Economic Perspectives, Handbook chapters | Checking whether the topic already has a guide, and what yours would add for a reader from another field | [`arecon-topic-selection`](../skills/arecon-topic-selection/SKILL.md) |
| Annual Reviews style files (Word, LaTeX, EndNote) and Article Length Estimator | Name-and-year references with abbreviated journal titles, and the typeset length of a Word draft set against the length in your invitation letter | [`arecon-submission`](../skills/arecon-submission/SKILL.md) |
| Vector drawing software | Drawing the framework figure to size: at most 6.33 by 7.66 inches, sans-serif lettering of 7 to 9 points. Color is free | [`arecon-tables-figures`](../skills/arecon-tables-figures/SKILL.md) |
| Permission from copyright holders | Any figure you reproduce: obtained and paid for by you before submission. Redrawing several studies on one set of axes avoids the issue and usually says more | [`arecon-tables-figures`](../skills/arecon-tables-figures/SKILL.md) |
| Manuscript Submission Checklist (Annual Reviews) and `tools/preflight.py` in this repository | Abstract, keywords, running title, references and exhibits before delivery. The publisher runs its own iThenticate and AI-text checks, so look for text recycled from your earlier papers first | [`arecon-submission`](../skills/arecon-submission/SKILL.md) |

Addresses of the checklist, the author handbook and the policies page are in [`official-source-map.md`](official-source-map.md).
