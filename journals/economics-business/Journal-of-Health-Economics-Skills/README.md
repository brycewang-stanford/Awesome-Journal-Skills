# Journal of Health Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Health Economics Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jhe-102a54)](https://www.sciencedirect.com/journal/journal-of-health-economics)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.sciencedirect.com/journal/journal-of-health-economics)

English | [简体中文](README.zh-CN.md)

These twelve agent skills help you prepare a manuscript for the **Journal of Health Economics (JHE)**, Elsevier's journal on the value, production and distribution of health and healthcare. The pack looks for two things together: a causal design that deals with who enrols, who gets treated and who stays in the data, and a correct account of how the insurance program, payment rule or care market in question works.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| What to know | JHE in practice |
|--------------|-----------------|
| Topics | Insurance design and demand, provider payment and incentives, competition among hospitals and insurers, medical technology and drugs, health behaviors, health and human capital, health policy. Results must matter beyond one narrow place |
| Not normally published | Opinion pieces, (systematic) reviews, cost-of-illness studies, routine cost-effectiveness, efficiency or discrete-choice applications, time-series analyses, and epidemiology without economics |
| A question that fits | One driven by a mechanism of the health system. How an income tax changes insurance purchases is public finance. How a price change alters who enrols, and so the risk pool, is a JHE question |
| Selection first | Enrolment, treatment and survival are not random. An "effect of coverage" mixes new enrolment, crowd-out of other insurance and moral hazard. Separate them, or report bounds |
| A reform is not an experiment | Say what else changed at the time, who could anticipate it and where it was carried out differently. For staggered state adoption use estimators that allow different effects; with few states use a wild cluster bootstrap |
| Keeping to the claim | More visits or more coverage is not more welfare; that step needs a model of demand and cost. Health spending is skewed with many zeros, so least squares on log spending needs a defence or a replacement |
| What gets turned away | Another dataset for a well-known coverage or moral-hazard estimate; use of care reported as welfare; wrong institutional facts; health as one outcome among many |
| Odds | About 1,200 submissions a year, about 6% published and about 75% desk-rejected, by the journal's own figures. A rejected paper cannot be resubmitted unless the decision letter sets conditions |
| Review | Single anonymized: reviewers see the authors, so there is no need to remove names. Papers sent out typically get at least two reviewers |
| Length and format | Papers of any length, and short papers are encouraged. Abstract up to 250 words, 1 to 7 keywords. Whether Highlights are required, and how many JEL codes, is 待核实 (to be verified); prepare both |
| Data and code | Stricter since 6 May 2026: every submission needs a Data Availability Statement. On acceptance, empirical papers must supply a replication package, with the code always and the data unless a stated restriction prevents it |

The nearest journals, and where the line falls:

| If the paper mainly offers… | Consider |
|-----------------------------|----------|
| description or evaluation of US health policy | American Journal of Health Economics. JHE has more appetite for structural models of insurance and providers |
| a tax or transfer mechanism, with health as the outcome | Journal of Public Economics |
| methods or measurement | Health Economics |
| a policy lesson written for economists in every field | AEJ: Economic Policy |

Review, submission figures and data policy were checked on 2026-12-27. The pages read mention no submission fee, but the live Guide could not be opened to confirm that. The official texts disagree on whether a rejection can be appealed, so do not count on it. What makes a question fit, the advice on selection, reforms and claims, what gets turned away and the comparison of journals are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Health-Economics-Skills
/plugin install jhe-skills
```

Manual use: start with [`skills/jhe-workflow/SKILL.md`](skills/jhe-workflow/SKILL.md).

## Default Workflow

```text
jhe-workflow → jhe-topic-selection → jhe-literature-positioning → jhe-identification → jhe-theory-model → jhe-robustness → jhe-tables-figures → jhe-writing-style → jhe-replication-package → jhe-referee-strategy → jhe-submission → jhe-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jhe-workflow`](skills/jhe-workflow/SKILL.md) | Sorts the paper into coverage, provider payment, health behavior, insurance demand or medical technology, finds the bottleneck and names the next skill |
| 2 | [`jhe-topic-selection`](skills/jhe-topic-selection/SKILL.md) | Tests whether a health-system mechanism drives the question or whether it is public finance or labor economics with health data, and suggests a venue |
| 3 | [`jhe-literature-positioning`](skills/jhe-literature-positioning/SKILL.md) | Places the contribution in the insurance, provider, behavior or human-capital literature and says what a health economist does not yet know |
| 4 | [`jhe-identification`](skills/jhe-identification/SKILL.md) | Checks reform DiD, selection into coverage, eligibility cutoffs such as age 65, instruments and structural parameters, and rules out concurrent reforms |
| 5 | [`jhe-theory-model`](skills/jhe-theory-model/SKILL.md) | Picks a model of insurance demand, moral hazard or provider incentives to interpret the estimate, and checks it against the real institution |
| 6 | [`jhe-robustness`](skills/jhe-robustness/SKILL.md) | Matches checks to threats: selection, concurrent reforms, skewed spending, few states and multiple health outcomes |
| 7 | [`jhe-tables-figures`](skills/jhe-tables-figures/SKILL.md) | Builds the main results table, an exhibit on the institutional setting, spending distributions and event studies so the policy effect is quick to find |
| 8 | [`jhe-writing-style`](skills/jhe-writing-style/SKILL.md) | Shapes the abstract, introduction and institutional section, and keeps use of care apart from welfare |
| 9 | [`jhe-replication-package`](skills/jhe-replication-package/SKILL.md) | Writes the Data Availability Statement, organizes the code, and explains how claims or records data can be obtained, at what cost and wait |
| 10 | [`jhe-referee-strategy`](skills/jhe-referee-strategy/SKILL.md) | Anticipates objections on selection, concurrent reforms, welfare claims and fit with neighbouring journals, and puts the answers in the main text |
| 11 | [`jhe-submission`](skills/jhe-submission/SKILL.md) | Checks abstract, keywords, competing-interest and AI declarations and the required Data Availability Statement; no anonymizing needed |
| 12 | [`jhe-rebuttal`](skills/jhe-rebuttal/SKILL.md) | Sorts comments by the editor's priorities, plans the selection or concurrent-reform tests, and structures the point-by-point reply |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.sciencedirect.com/journal/journal-of-health-economics
- https://www.elsevier.com/journals/journal-of-health-economics/0167-6296/guide-for-authors

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
