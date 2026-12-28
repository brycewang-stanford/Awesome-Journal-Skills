# The World Bank Economic Review Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="The World Bank Economic Review Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-wber-102a54)](https://academic.oup.com/wber)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://academic.oup.com/wber)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing, submitting and revising a paper for **The World Bank Economic Review (WBER)**, the World Bank's journal of development economics, published four times a year by Oxford University Press. A paper has to pass two tests at once. The identification must stand up to an applied microeconomist, and the result must be of use to someone who makes policy in a developing country. Passing only one of the two is the usual way to miss. Useful for policy does not mean speaking for the Bank: the journal states that World Bank policy plays no role in the selection of articles.

**Official basis checked 2026-12-28** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Topic | At WBER |
|---|---------|
| What it takes | Theory and evidence on what promotes or holds back development in low- and middle-income countries: evaluations of programs and reforms, poverty measurement, institutions, trade, labor, agriculture |
| Test one: identification | A randomized trial must say whose effect it estimates, how many people dropped out, and whether the treatment reached the control group. A reform introduced in stages needs more than two-way fixed effects. A regression discontinuity at a poverty line or eligibility score must check whether the scores were manipulated |
| Test two: policy | The step from a local estimate to advice has to be argued. Would it hold for other people? What happens to wages and prices at national scale? What does it cost the budget? In this pack's reading, the nearest journals often let that step pass and WBER does not |
| Data | Household surveys and administrative records contain errors and gaps; test for them openly. Releasing data and code, where ethically possible, is a condition of publication. If you cannot release them, say so in the cover letter when you submit |
| Review | Single-anonymized: your name and affiliation go on the title page. At least two referees, from the World Bank, from outside, or both. The decision to send a paper to referees generally takes one to two weeks, the first round at most 3 months, and revisions are due within 6 months |
| Standard article | At most 40 pages with tables, figures, references, footnotes and appendices all counted. Extra material goes in a separate online appendix, which does not count |
| Short Paper | Main text under 7,000 words (without abstract, references, tables and figures), abstract at most 150 words, up to 5 exhibits, first decision aimed for within 6 weeks. It suits a paper with one clean result |
| Other rules | Give JEL codes at submission. References follow Chicago author-date style. Disclose generative-AI use in the cover letter and the acknowledgments. The author guidelines state no abstract limit for standard articles and mention no submission fee: 待核实 (unconfirmed) |
| Nearest journals | Journal of Development Economics: as strict on method, less insistent on a policy use. World Development: interdisciplinary, open to qualitative work. Economic Development and Cultural Change: long-run change, culture and institutions. AEJ: Applied: not limited to development. Surveys belong in the World Bank Research Observer |
| What gets turned away | Studies of rich countries; literature reviews; a single-program evaluation that reads like a project report; "first study of this in country X" with no general lesson; a methods paper that uses development data as its example |

Review, length and data rules were checked 2026-12-28; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The editor is Eric Edmonds (Dartmouth College). Open access is optional, listed at USD 4,185 before tax in a May 2026 archive copy. What the two tests require in detail, the comparisons between journals and the reasons for rejection are this pack's reading of the journal's scope, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/World-Bank-Economic-Review-Skills
/plugin install wber-skills
```

Manual use: start with [`skills/wber-workflow/SKILL.md`](skills/wber-workflow/SKILL.md).

## Default Workflow

```text
wber-workflow → wber-topic-selection → wber-literature-positioning → wber-identification → wber-theory-model → wber-robustness → wber-tables-figures → wber-writing-style → wber-replication-package → wber-referee-strategy → wber-submission → wber-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`wber-workflow`](skills/wber-workflow/SKILL.md) | Finds where a trial, reform evaluation, poverty measure, structural model or Short Paper is stuck, and names the next skill |
| 2 | [`wber-topic-selection`](skills/wber-topic-selection/SKILL.md) | Tests whether the question can pass both the identification and the policy test, recasts a program evaluation as a question about a mechanism, and chooses full article or Short Paper |
| 3 | [`wber-literature-positioning`](skills/wber-literature-positioning/SKILL.md) | Turns "first study in country X" into a claim that can be tested, and says in one sentence why not JDE or World Development |
| 4 | [`wber-identification`](skills/wber-identification/SKILL.md) | Looks for holes in the trial, DiD, RDD or IV, then checks whether the step from local estimate to policy conclusion holds |
| 5 | [`wber-theory-model`](skills/wber-theory-model/SKILL.md) | Decides whether a model is needed at all; if so, ties each parameter to data before any policy simulation |
| 6 | [`wber-robustness`](skills/wber-robustness/SKILL.md) | Plans checks doubt by doubt, including those particular to developing-country data: recall error, a missing informal sector, price conversion, seasons |
| 7 | [`wber-tables-figures`](skills/wber-tables-figures/SKILL.md) | Lets an econometrician verify the design and an official read off how many children enrolled at what cost, within 40 pages |
| 8 | [`wber-writing-style`](skills/wber-writing-style/SKILL.md) | Edits abstract and introduction: development problem and size of the effect early, and the missing step from estimate to policy |
| 9 | [`wber-replication-package`](skills/wber-replication-package/SKILL.md) | Assembles data, code and the data availability statement; for restricted sources such as DHS or a census, documents how to apply |
| 10 | [`wber-referee-strategy`](skills/wber-referee-strategy/SKILL.md) | Rehearses two referees before submission, one on identification and one on policy, and helps with the cover letter |
| 11 | [`wber-submission`](skills/wber-submission/SKILL.md) | Final check before ScholarOne: the 40-page total, title page, JEL codes, data statement, Short Paper limits |
| 12 | [`wber-rebuttal`](skills/wber-rebuttal/SKILL.md) | Sorts the comments by what must change, orders the new analysis, and answers each kind of referee in turn |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://academic.oup.com/wber
- https://academic.oup.com/wber/pages/Author_Guidelines

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
