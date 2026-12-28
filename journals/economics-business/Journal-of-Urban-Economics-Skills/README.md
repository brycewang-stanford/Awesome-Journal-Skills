# Journal of Urban Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Urban Economics Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jue-102a54)](https://www.sciencedirect.com/journal/journal-of-urban-economics)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.sciencedirect.com/journal/journal-of-urban-economics)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for manuscripts targeted at **Journal of Urban Economics (JUE)**. JUE publishes on agglomeration, housing supply, land use and zoning, commuting and transport, local public finance, the location of households and firms, and place-based policy. The question for every paper is what space does in the argument; a city code in the data does not make it urban economics. A quick test: strike every spatial word from the abstract. If what is left still makes sense, the paper probably belongs elsewhere.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | At JUE |
|----------|--------|
| What a paper needs | Three things. A spatial mechanism that produces the result: capitalization, agglomeration, sorting, congestion or market access. An account of equilibrium, because people and firms move. And an addition to knowledge beyond "X affects house prices": a new mechanism, design, geographic dataset, or a magnitude policy can use |
| Threats to identification | Sorting: prices rose because richer households moved in. Spillovers: demand was pushed into the control area. Spatial correlation: neighboring places move together and standard errors come out too small. Boundary designs, Bartik instruments and place-based DiD must each answer all three |
| Exhibits | A map of the variation that identifies the effect (the border, the line, the exposure), not a colored map of raw data. Beside it, the discontinuity or event-study plot |
| Journal of Public Economics | When the design of a tax or spending program is the point and geography is the setting |
| Journal of Economic Geography | For clusters and evolutionary economic geography |
| Regional Science and Urban Economics | When the contribution is mainly regional-science or spatial-econometric method |
| AEJ: Applied Economics | When a clean causal design happens to take place in a city |
| What it turns away | A labor or finance question aggregated by city; "the first study of city X"; causal claims from cross-city OLS; a local border effect presented as citywide |
| Review | Single-anonymized. Names and affiliations must be on the title page or the paper is returned. Editors may reject without review; otherwise at least two reviewers |
| Cost | US$100 for each new submission, US$50 for full-time students, non-refundable; VAT is added for European authors and authors in some low-income countries may get waivers. The paper is considered only after payment. Invited resubmissions are free. Optional open access: US$4,500 before tax |
| Format | Abstract of at most 250 words; 1–7 keywords; Elsevier's competing-interests tool, even with nothing to declare; CRediT roles; a declaration before the references if generative AI was used in the writing. Whether JEL codes are still required is unconfirmed (待核实) |
| Replication | Mandatory. After acceptance and before publication, data, code and a Read Me go to a repository such as Mendeley Data or ICPSR; an author's website does not count. If the data are confidential, ask for an exemption in the cover letter of the first submission. Later requests are refused, and the editors may decline to review the paper |
| Short papers: JUE Insight | At most 6,000 words with footnotes and 5 exhibits; each exhibit fewer buys 200 words, up to 7,000 with none. The title starts "JUE Insight:" and the word count goes in the cover letter. Same review standard. Suits one clean finding that needs no full model |
| Coming from another journal | A paper turned down by a listed general-interest or AEJ journal can bring all its earlier reports and letters, as one PDF uploaded as the cover letter. Leaving anything out means rejection |

Rules were checked on 2026-12-27; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The live Guide for Authors could not be opened directly, so parts were read in search results and archive copies; look at the page again before you pay. The advice on evidence, the comparisons between journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Urban-Economics-Skills
/plugin install jue-skills
```

Manual use: start with [`skills/jue-workflow/SKILL.md`](skills/jue-workflow/SKILL.md).

## Default Workflow

```text
jue-workflow → jue-topic-selection → jue-literature-positioning → jue-identification → jue-theory-model → jue-robustness → jue-tables-figures → jue-writing-style → jue-replication-package → jue-referee-strategy → jue-submission → jue-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jue-workflow`](skills/jue-workflow/SKILL.md) | Sorts the paper into housing, agglomeration, place-based policy, neighborhood effects, transport or quantitative spatial model, finds where it is stuck, and names the next skill |
| 2 | [`jue-topic-selection`](skills/jue-topic-selection/SKILL.md) | Applies the mechanism, equilibrium and contribution tests, and chooses between a full article and JUE Insight |
| 3 | [`jue-literature-positioning`](skills/jue-literature-positioning/SKILL.md) | Names the literature the paper advances (agglomeration, housing supply, spatial equilibrium, neighborhoods, local public finance) and the gain over the closest papers |
| 4 | [`jue-identification`](skills/jue-identification/SKILL.md) | Tests boundary designs, Bartik and historical instruments, place-based DiD and mobility experiments against sorting, spillovers and spatial correlation |
| 5 | [`jue-theory-model`](skills/jue-theory-model/SKILL.md) | Decides how much model is needed, from a few equilibrium conditions to a quantitative spatial model, and where the gain ends up: land, wages or firms |
| 6 | [`jue-robustness`](skills/jue-robustness/SKILL.md) | Varies spatial units, buffer radii, fixed effects and the Conley distance cutoff, then runs placebos, to see whether the estimate itself holds |
| 7 | [`jue-tables-figures`](skills/jue-tables-figures/SKILL.md) | Maps the identifying variation, adds the discontinuity or event-study plot, and puts the main coefficient first with its spatial standard error |
| 8 | [`jue-writing-style`](skills/jue-writing-style/SKILL.md) | Leads with the spatial question and mechanism, gives a readable magnitude early, and keeps local estimates local |
| 9 | [`jue-replication-package`](skills/jue-replication-package/SKILL.md) | Builds the mandatory data-and-code folder, records geocoder and boundary-file versions, and handles exemptions for confidential data |
| 10 | [`jue-referee-strategy`](skills/jue-referee-strategy/SKILL.md) | Reads the draft as two referees: one who cares only about identification, one who asks why the result matters for cities |
| 11 | [`jue-submission`](skills/jue-submission/SKILL.md) | Last check: fee, names on the title page, abstract and keywords, declarations, JUE Insight format, and any data exemption in the cover letter |
| 12 | [`jue-rebuttal`](skills/jue-rebuttal/SKILL.md) | Starts with the spatial identification problem the editor singled out, then sorts what to run, what to contest with evidence and what to decline |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.sciencedirect.com/journal/journal-of-urban-economics
- https://www.elsevier.com/journals/journal-of-urban-economics/0094-1190/guide-for-authors

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
