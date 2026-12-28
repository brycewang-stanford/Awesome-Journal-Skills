# External Tools for Academy of Management Annals

An Annals review has no dataset. Its materials are a documented search, a coding matrix and a framework. The skill that explains each step is in the last column.

| Tool or source | Use it for | Skill |
|----------------|------------|-------|
| Web of Science, Scopus, EBSCO / Business Source | The recorded search: keep the terms, the date and the number of hits for each database, because the proposal section "Review scope and process" has to report them | [`amann-literature-synthesis`](../skills/amann-literature-synthesis/SKILL.md) |
| Google Scholar | Working forward from the seed papers to everything that cites them, and finding recent work and work in organizational psychology and sociology that the first search missed | [`amann-literature-synthesis`](../skills/amann-literature-synthesis/SKILL.md) |
| Saturation log | One line per search round: what it added that you must cite. The round that adds nothing is your answer to "why did you omit X?" | [`amann-literature-synthesis`](../skills/amann-literature-synthesis/SKILL.md) |
| Coding matrix (one row per study) | Construct, theory base, method and setting, finding, and which studies it conflicts with. Framework, tables and appraisals are all built from it | [`amann-literature-synthesis`](../skills/amann-literature-synthesis/SKILL.md) |
| Five hard-case papers | Testing the framework before drafting: place the five papers that resist sorting. If three have no home, redesign it | [`amann-organizing-framework`](../skills/amann-organizing-framework/SKILL.md) |
| PRISMA-style flow diagram or search-terms table | Showing how records found became articles reviewed | [`amann-tables-figures`](../skills/amann-tables-figures/SKILL.md) |
| Annals archive (journals.aom.org) | Finding earlier reviews of the same ground for the "Related reviews" section, and seeing how published reviews state their framework. Five checked examples are in [`exemplars/library.md`](exemplars/library.md) | [`amann-proposal-framing`](../skills/amann-proposal-framing/SKILL.md) |
| Academy of Management Review, Academy of Management Journal, Journal of Management | Checking the venue: new theory belongs in the first, new data in the second, a literature followed mainly by specialists may suit the third | [`amann-topic-selection`](../skills/amann-topic-selection/SKILL.md) |
| StatsPAI tools `bacon_decomposition`, `callaway_santanna`, `honest_did_from_result` ([guide](shared/empirical-methods/execution-with-mcp.md)) | The rare case where the review's account of a dispute turns on one published estimate and its replication data are public. Label the result as your own re-analysis | [`amann-evidence-standards`](../skills/amann-evidence-standards/SKILL.md) |
| AOM Editorial Style Guide | The full review: Word, Times New Roman 12 pt, double-spaced, abstract up to 200 words, footnotes and not endnotes. The proposal is single-spaced and has its own rules | [`amann-submission`](../skills/amann-submission/SKILL.md) |
| `tools/preflight.py` in this repository | An automatic check of page and abstract limits, citations against references, and exhibit numbering before upload to Manuscript Central | [`amann-submission`](../skills/amann-submission/SKILL.md) |

The style guide's address and the current proposal rules are in [`official-source-map.md`](official-source-map.md). The Stata and Python files in [`code/`](code/) are for primary data; a review needs them only for a re-analysis like the one above.
