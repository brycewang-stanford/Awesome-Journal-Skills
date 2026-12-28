# World Development Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="World Development Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-world%20development-102a54)](https://www.sciencedirect.com/journal/world-development)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.sciencedirect.com/journal/world-development)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing, submitting and revising a paper for **World Development**, Elsevier's monthly journal of development studies. Economists read it, and so do political scientists, sociologists, geographers, public-health researchers and people who run programs. It is not an econometrics journal. Regressions and randomized trials are welcome, and so are case studies, process tracing, ethnography and mixed methods, as long as the paper makes clear how it gets from evidence to conclusion. In this pack's judgment the first question is not how clean the identification is, but whether the study helps people understand or improve development in low- and middle-income countries.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Topic | At World Development |
|---|----------------------|
| What it takes | Poverty, inequality, livelihoods, institutions and governance, aid, agriculture and food, health, education, conflict, gender, environment and development, and how policies work once they are carried out |
| How to tell if a paper fits | State the finding in one sentence without naming the method. Would a development economist and a development sociologist both read on? The paper should also say who gains, who is left out, and what people elsewhere can learn |
| Quantitative papers | A causal claim needs a design behind it. With only OLS and control variables, call it an association. A trial in one place must explain why the lesson travels |
| Qualitative papers | Judged on open reasoning, not sample size: which logic of inference, why these cases, how other explanations were ruled out, what evidence did not fit |
| Mixed-methods papers | The two parts must explain one thing together, each doing what the other cannot. Two studies side by side, or interviews used as decoration, will be criticized |
| Review | Double-anonymized, with the title page and the anonymous manuscript in separate files. Suitable papers typically go to at least two reviewers. They may come from different fields, so prepare for one who examines the method and one who knows the setting |
| Length | Regular papers: 4,500 to about 10,000 words, without abstract, references, endnotes, figures and tables. Development Reviews: up to about 15,000 words, starting from a 500-word proposal due on the 15th of February, May, August or November. Insights are by invitation only |
| Abstract and highlights | Prepare an abstract of at most 250 words, 3 to 6 keywords, and 3 to 5 highlights |
| Data | Empirical, simulation and experimental papers must supply the data and programs needed for replication with the revised version; they are published with the accepted article. If you cannot share the data, tell the editors at first submission; later requests are not considered |
| Nearest journals | Journal of Development Economics: identification and method for their own sake. World Bank Economic Review: more economics, more policy evaluation. Journal of Development Studies: more political science and sociology. Economic Development and Cultural Change: long-run growth, culture, population. World Development Perspectives: the publisher's companion title |
| What gets turned away | A paper whose contribution is its estimator; a clean estimate with nothing to say about development; ordinary applied microeconomics in development vocabulary; "first study in country X" as the whole contribution; qualitative evidence that quotes only supporting voices |

Review, length and data rules were checked 2026-12-27; the highlights rule was last read 2026-06-28. Sources are in [`resources/official-source-map.md`](resources/official-source-map.md). A second passage in the author guide allows a 300-word abstract; this pack works to the stricter 250. The official pages that could be read mention no submission fee: 待核实 (unconfirmed). Open access is optional, listed at USD 4,910 before tax in October 2026. The Editors-in-Chief are Jampel Dell'Angelo (VU Amsterdam) and Angelika Rettberg (University of the Andes). The standards for each kind of paper, the comparisons between journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/World-Development-Skills
/plugin install world-development-skills
```

Manual use: start with [`skills/worlddev-workflow/SKILL.md`](skills/worlddev-workflow/SKILL.md).

## Default Workflow

```text
worlddev-workflow → worlddev-topic-selection → worlddev-literature-positioning → worlddev-identification → worlddev-theory-model → worlddev-robustness → worlddev-tables-figures → worlddev-writing-style → worlddev-replication-package → worlddev-referee-strategy → worlddev-submission → worlddev-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`worlddev-workflow`](skills/worlddev-workflow/SKILL.md) | Sorts the paper into quantitative, qualitative, mixed-methods or policy and practice, finds where it is stuck, and names the next skill |
| 2 | [`worlddev-topic-selection`](skills/worlddev-topic-selection/SKILL.md) | Puts five questions to the topic: is it interesting without the method, do other fields care, who gains, does it travel, can anyone act on it |
| 3 | [`worlddev-literature-positioning`](skills/worlddev-literature-positioning/SKILL.md) | Places the contribution in a debate about development, not in a methods literature, and draws on neighboring fields and World Bank or UN reports |
| 4 | [`worlddev-identification`](skills/worlddev-identification/SKILL.md) | Checks the causal design of a quantitative paper, the reasoning and case choice of a qualitative one, or how a mixed paper's parts support the claim together |
| 5 | [`worlddev-theory-model`](skills/worlddev-theory-model/SKILL.md) | Builds an analytical framework that does real work, not necessarily a formal model; one that could be deleted unnoticed is rebuilt or cut |
| 6 | [`worlddev-robustness`](skills/worlddev-robustness/SKILL.md) | Plans checks by doubt: specification, sample and measurement error for quantitative work; triangulation and contrary cases for qualitative work |
| 7 | [`worlddev-tables-figures`](skills/worlddev-tables-figures/SKILL.md) | Puts coefficients in units a non-economist understands, uses maps well, and shows qualitative evidence in matrices, timelines and quotation tables |
| 8 | [`worlddev-writing-style`](skills/worlddev-writing-style/SKILL.md) | Opens on a development problem in the world, removes single-field jargon, and ends on what the finding means for policy and practice |
| 9 | [`worlddev-replication-package`](skills/worlddev-replication-package/SKILL.md) | Prepares data and code, or a qualitative methods appendix; protects respondents and keeps a separate version that does not reveal the authors |
| 10 | [`worlddev-referee-strategy`](skills/worlddev-referee-strategy/SKILL.md) | Rehearses two reviewers before submission, one checking method and one asking about context, and decides what to fix now and what to defend |
| 11 | [`worlddev-submission`](skills/worlddev-submission/SKILL.md) | Final check before Editorial Manager: anonymous file, word count, keywords, competing interests, data and AI statements |
| 12 | [`worlddev-rebuttal`](skills/worlddev-rebuttal/SKILL.md) | Answers the reports point by point and explains the choice when reviewers from two fields want opposite things |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.sciencedirect.com/journal/world-development
- https://www.sciencedirect.com/journal/world-development/publish/guide-for-authors

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
