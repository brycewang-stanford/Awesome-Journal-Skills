# Journal of Environmental Economics and Management Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Environmental Economics and Management Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jeem-102a54)](https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management)

English | [简体中文](README.zh-CN.md)

These twelve agent skills help you prepare a manuscript for the **Journal of Environmental Economics and Management (JEEM)**, Elsevier's field journal for theoretical and empirical work on natural resources and the environment. The pack covers the kinds of paper JEEM readers know best: evaluations of environmental regulation, valuation of goods that have no market, climate damages, and models of pollution control and resource use. In each case it asks for a number a regulator could use, such as a marginal damage, a willingness to pay or an efficient tax.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| What to know | JEEM in practice |
|--------------|------------------|
| Topics | Theory and evidence on natural resources and the environment. No book reviews, literature reviews or policy briefs; rarely replications, or established methods applied to a new case |
| A question that fits | One that falls apart if you delete "environmental", "climate" or "pollution" from it, and that leads to a welfare or policy quantity: a damage, a willingness to pay, an abatement cost, a tax or a quota |
| Policy evaluation | When a rule arrives in stages, use estimators that allow effects to differ across cohorts and show the pre-trends. For emissions trading, follow the emissions to sources the scheme does not cover |
| Valuation | As central here as policy evaluation. House-price studies must deal with people sorting by amenities and with omitted neighbourhood features. Contingent valuation and choice experiments need a scope test and an answer to hypothetical bias |
| Climate | A response to weather shocks is a short-run effect. A claim about long-run climate damage needs an argument about adaptation |
| Standard errors | Pollution, weather, land and house prices are correlated across space. Put Conley standard errors in the main table and show other cutoff distances |
| What gets turned away | The same recipe with another pollutant or another rule, when the authors cannot say what earlier work got wrong; a new dataset with no question; welfare claims on a correlation; the environment as scenery |
| Review | Double anonymized, with the title page and the anonymized manuscript as separate files. Papers sent out typically get at least two reviewers. A rejected paper cannot come back unless the decision letter allows it |
| Submission fee | US$100, or US$50 for full-time students, not refunded after a desk rejection. No page charges |
| Length and format | No limit is stated for regular papers. Short papers: at most 6,000 words excluding tables, figures and appendices, and 5 tables and figures in all. Abstract up to 250 words, 1 to 7 keywords, up to 6 JEL codes |
| Data | Deposit the research data in a repository and cite and link it, or state why it cannot be shared |

The nearest journals, and where the line falls:

| If the paper mainly offers… | Consider |
|-----------------------------|----------|
| the same kind of field contribution | JAERE, the closest substitute. Argue from the contribution, not from standing. JAERE and the Review of Environmental Economics and Policy are the AERE journals; JEEM no longer is one |
| general policy or public finance, with the environment as one application | AEJ: Economic Policy or Journal of Public Economics |
| an estimate of climate impacts with no economic behavior or welfare | Nature Climate Change or another science journal |
| pluralist, interdisciplinary work | Ecological Economics |

Fee, review and length come from the Guide for Authors as archived in March 2026 and were checked on 2026-12-27; open the live Guide before you submit. What makes a question fit, the advice on policy evaluation, valuation, climate and standard errors, what gets turned away and the comparison of journals are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Environmental-Economics-and-Management-Skills
/plugin install jeem-skills
```

Manual use: start with [`skills/jeem-workflow/SKILL.md`](skills/jeem-workflow/SKILL.md).

## Default Workflow

```text
jeem-workflow → jeem-topic-selection → jeem-literature-positioning → jeem-identification → jeem-theory-model → jeem-robustness → jeem-tables-figures → jeem-writing-style → jeem-replication-package → jeem-referee-strategy → jeem-submission → jeem-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jeem-workflow`](skills/jeem-workflow/SKILL.md) | Sorts the paper into policy evaluation, valuation, climate damages or resource theory, finds the bottleneck and names the next skill |
| 2 | [`jeem-topic-selection`](skills/jeem-topic-selection/SKILL.md) | Tests whether the environmental mechanism is essential and yields a number a regulator can use, and whether the 6,000-word short-paper route fits |
| 3 | [`jeem-literature-positioning`](skills/jeem-literature-positioning/SKILL.md) | Names the two or three closest papers, says what they got wrong or could not do, and keeps the paper from reading as a repeat on new data |
| 4 | [`jeem-identification`](skills/jeem-identification/SKILL.md) | Checks regulation DiD, permit markets, weather shocks, hedonic, travel-cost and survey valuation for whether they recover a welfare quantity |
| 5 | [`jeem-theory-model`](skills/jeem-theory-model/SKILL.md) | Builds a pollution-control or resource model that gives a testable prediction or an efficient tax or quota, or advises cutting it |
| 6 | [`jeem-robustness`](skills/jeem-robustness/SKILL.md) | Varies spatial cutoffs, buffer radii, housing-market boundaries and weather aggregation to see whether the damage or value holds |
| 7 | [`jeem-tables-figures`](skills/jeem-tables-figures/SKILL.md) | Builds treatment maps, event studies, dose-response curves and willingness-to-pay plots, with coefficients turned into money |
| 8 | [`jeem-writing-style`](skills/jeem-writing-style/SKILL.md) | Gets the problem, the design, the welfare number and the policy meaning onto page one, without advocacy |
| 9 | [`jeem-replication-package`](skills/jeem-replication-package/SKILL.md) | Records versions of satellite, monitor and weather data, scripts the spatial steps, and documents access to parcel or utility data |
| 10 | [`jeem-referee-strategy`](skills/jeem-referee-strategy/SKILL.md) | Anticipates sorting, spatial correlation, leakage, hypothetical bias and welfare overreach, and decides where the paper answers them |
| 11 | [`jeem-submission`](skills/jeem-submission/SKILL.md) | Checks scope, the anonymized file and title page, fee, abstract and short-paper limits, data statement and declarations |
| 12 | [`jeem-rebuttal`](skills/jeem-rebuttal/SKILL.md) | Orders the comments by the editor's priorities, assigns new spatial, valuation or DiD work, and structures the reply |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.sciencedirect.com/journal/journal-of-environmental-economics-and-management
- https://www.elsevier.com/journals/journal-of-environmental-economics-and-management/0095-0696/guide-for-authors

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
