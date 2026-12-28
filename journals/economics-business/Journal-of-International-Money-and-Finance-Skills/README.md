# Journal of International Money and Finance Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of International Money and Finance Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jimf-102a54)](https://www.sciencedirect.com/journal/journal-of-international-money-and-finance)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.sciencedirect.com/journal/journal-of-international-money-and-finance)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for papers going to the **Journal of International Money and Finance (JIMF)**, Elsevier's field journal for international monetary and financial economics. It prints work on exchange rates, capital flows, cross-border banking, sovereign risk and the spillovers of monetary policy, and its readers sit in central banks and international institutions as well as universities. The cross-border element has to be the subject. If you could take out the exchange rate, the capital flow or the foreign shock and lose only a section, the paper belongs at a domestic money or finance journal.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack for JIMF?

| Question | At JIMF |
|----------|---------|
| What it prints | Exchange rates and pass-through; capital flows and the global financial cycle; cross-border banking and the international transmission of monetary policy; sovereign debt and risk; currency crises; intervention and capital controls; international asset pricing (UIP, carry, term premia) |
| Which topics fit | How Fed surprises move emerging-market currencies and flows: yes. How a domestic macroprudential rule cuts domestic credit: no, unless the leak across the border is the point. Leverage and stock returns in one country: no |
| When a domestic result qualifies | When the international side becomes the question: does the effect travel abroad through banks, trade or portfolios; does it change with the exchange-rate regime, capital-account openness or foreign-currency debt; does the domestic variable react to a foreign shock? One extra robustness column does not count |
| The objection to expect | "This is the global financial cycle, not your variable." Absorb common shocks with time fixed effects, or interact the global shock with exposure each country had beforehand, so that global push and country pull are told apart |
| Other identification problems | Capital controls and intervention usually answer the very flows and exchange-rate moves under study, so explain why their timing is exogenous. With high-frequency policy surprises, separate the policy shock from the news the central bank reveals about the economy |
| Comparable data | Say why you use the bilateral dollar rate or an effective rate, gross or net flows, balance-of-payments or EPFR fund data. Report advanced and emerging economies separately, and do not pool pegs with floats |
| Robustness | Does the result survive without the 2008 crisis, without the United States, and within each exchange-rate regime? With few countries and common shocks, use two-way clustering, Driscoll–Kraay errors or a wild cluster bootstrap |
| Nearest journals | Real trade with no monetary or financial channel: Journal of International Economics. Domestic monetary policy: Journal of Monetary Economics or JMCB. Corporate finance or closed-economy asset pricing: Journal of Financial Economics |
| What it turns away | A domestic paper in international wrapping; "first study of X in country Y"; a well-known cross-country regression with a few more years; a causal claim that is really co-movement with a global factor; a result that vanishes once the crisis years are dropped |
| Review | Single-anonymized, so authors' names stay on the paper; suitable papers typically go to at least two reviewers. Posted times: 12 days to first decision, 123 to a decision after review, 258 to acceptance. The journal home archived in August 2025 allows six months for a major revision and three for a minor one; after that the paper counts as a new submission |
| Submission fee | US$250 for each submission, paid before the paper is considered and kept even after a desk rejection. A paper moved over by Elsevier's transfer service does not pay again |
| Format and data | Abstract up to 250 words; 1 to 7 keywords; Highlights required, 3 to 5 bullets of at most 85 characters. Data deposit is encouraged, not required. The parts of the guide we could read give no text limit and no JEL rule; have JEL codes ready anyway |

The fee, format rules and review times were checked on 2026-12-27, the review model on 2026-11-24. The live guide could not be opened, so these come from search-engine renderings of it; [`resources/official-source-map.md`](resources/official-source-map.md) has the details. The current editors are 待核实 (unconfirmed), so do not name one in the cover letter yet. The topic tests, the evidence bar and the comparison with other journals are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-International-Money-and-Finance-Skills
/plugin install jimf-skills
```

Manual use: start with [`skills/jimf-workflow/SKILL.md`](skills/jimf-workflow/SKILL.md).

## Default Workflow

```text
jimf-workflow → jimf-topic-selection → jimf-literature-positioning → jimf-identification → jimf-empirical-design → jimf-robustness → jimf-tables-figures → jimf-internet-appendix → jimf-writing-style → jimf-submission → jimf-referee-strategy → jimf-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jimf-workflow`](skills/jimf-workflow/SKILL.md) | Works out whether the paper is a high-frequency study, a country panel, a policy experiment or an open-economy model, finds where it is stuck, and names the next skill |
| 2 | [`jimf-topic-selection`](skills/jimf-topic-selection/SKILL.md) | Tests whether the cross-border element carries the paper, whether a domestic result can honestly be recast, and whether JIMF or a neighboring journal is the right home |
| 3 | [`jimf-literature-positioning`](skills/jimf-literature-positioning/SKILL.md) | Places the paper in the literature on the global cycle, pass-through, capital flows or sovereign risk, against its two or three closest rivals |
| 4 | [`jimf-identification`](skills/jimf-identification/SKILL.md) | Checks policy surprises, capital-control and intervention episodes, country panels and model parameters, with the common global factor as the first suspect |
| 5 | [`jimf-empirical-design`](skills/jimf-empirical-design/SKILL.md) | Builds the cross-country data: which countries and years, how daily, monthly and quarterly series line up, which exchange-rate, flow and spread measures are used and why |
| 6 | [`jimf-robustness`](skills/jimf-robustness/SKILL.md) | Re-runs the result without the crisis, without the United States, by regime, with other measures and other standard errors, one check for each doubt |
| 7 | [`jimf-tables-figures`](skills/jimf-tables-figures/SKILL.md) | Lays out country-panel tables, event-study and impulse-response figures and country-by-country coefficients, with fixed effects and clustering stated |
| 8 | [`jimf-internet-appendix`](skills/jimf-internet-appendix/SKILL.md) | Ties every appendix table to a sentence in the text, organizes the code, and says how to obtain Bloomberg, EPFR and other licensed data |
| 9 | [`jimf-writing-style`](skills/jimf-writing-style/SKILL.md) | Rewrites the introduction, abstract and Highlights so the international question and a number come first, for academic and policy readers |
| 10 | [`jimf-submission`](skills/jimf-submission/SKILL.md) | Runs the last check before Editorial Manager: US$250 fee, abstract, Highlights, keywords, contribution and interest statements, data statement |
| 11 | [`jimf-referee-strategy`](skills/jimf-referee-strategy/SKILL.md) | Plays the referee before submission (it is only the global cycle, only the dollar, barely international) and sorts what to fix now from what can wait |
| 12 | [`jimf-rebuttal`](skills/jimf-rebuttal/SKILL.md) | Reads the editor's emphasis in the decision letter, sorts the comments, plans the new tests and drafts the reply without letting the paper turn domestic |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.sciencedirect.com/journal/journal-of-international-money-and-finance
- https://www.elsevier.com/journals/journal-of-international-money-and-finance/0261-5606/guide-for-authors

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
