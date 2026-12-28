# Journal of Money, Credit and Banking Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Money, Credit and Banking Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jmcb-102a54)](https://onlinelibrary.wiley.com/journal/15384616)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://onlinelibrary.wiley.com/journal/15384616)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for manuscripts targeted at **Journal of Money, Credit and Banking (JMCB)**. Founded in 1969, JMCB is published seven times a year by Wiley-Blackwell on behalf of The Ohio State University, with its editorial office in the Department of Economics. Its subjects are money, credit and banks, and part of its audience reads for policy: how a rate rise reaches lending, whether capital rules tighten credit, what a larger central-bank balance sheet does. DSGE and other structural models, SVARs, local projections and bank-level data all have a place. The pack helps you state the monetary or credit channel, defend the shock, the timing and the institutions behind it, and carry the paper through submission and revision.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

Try to finish one sentence: this paper studies money, credit, banks or a policy tool; it works through this channel; a central bank or regulator could use it to decide this. If one of the three parts is missing, the topic is not ready.

| Question | At JMCB |
|----------|---------|
| What it wants | Money, credit, bank balance sheets or central-bank policy as the subject, not as a control variable. Typical topics: the bank lending and deposits channels, liquidity regulation, quantitative easing, sovereign–bank links, payments and money demand |
| Macro identification | A clean policy shock. A rate surprise also reveals what the central bank thinks of the economy, and that information effect has to be dealt with. SVAR orderings and sign restrictions need reasons, and the results under alternatives |
| Bank and loan data | Show that you measure credit supply and not firms' demand, usually with firm×time fixed effects. Standard errors should allow for correlation across banks and over time |
| Structural models | Say which feature of the data pins down each parameter, run a counterfactual that matters for policy, and argue that the parameters would survive the policy change |
| Data construction | Bank mergers, changed regulatory definitions, real-time or revised data: enough detail for someone else to rebuild the series. The well-known replication studies of 1986 and 2006 were both about this journal, so expect referees to look |
| Journal of Monetary Economics and Review of Economic Dynamics | The first goes deeper into monetary and macro theory, the second into dynamic general-equilibrium method. At JMCB the model should answer a concrete monetary or banking question |
| Journal of Finance and Journal of Financial Intermediation | They fit when asset prices, corporate finance or intermediation itself is the point. JMCB fits when policy passes through banks to lending and the economy |
| Journal of Banking & Finance | The better home for bank risk or performance with no link to transmission or credit supply |
| What it turns away | Correlations in bank data with no channel; a monetary model whose only advance is technical; an abstract that promises policy relevance and a text that never names the tool |
| Length | The journal strongly recommends no more than 40 pages at 1.5 spacing, counting references, tables and figures but not the online appendix. Excessively long papers may be rejected outright |
| Submission fee | US$150 for subscribers, US$200 for others. If an editor declines without consulting referees, all but US$50 is refunded. Invited revisions are free |
| Submission and review | Through Editorial Express, not a Wiley system. Single-anonymized: the title page gives every author's name, title and affiliation. The instructions state no abstract limit |
| Data | If the data cannot be made public, ask for an exemption when you submit, in a document labelled "Data Waiver Request". After acceptance, final files, data and code go to the editorial office |

Fees, page guidance and submission rules were re-checked on 2026-12-27, the review model on 2026-12-28. The evidence bar, the comparisons with other journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Money-Credit-and-Banking-Skills
/plugin install jmcb-skills
```

Manual use: start with [`skills/jmcb-workflow/SKILL.md`](skills/jmcb-workflow/SKILL.md).

## Default Workflow

```text
jmcb-workflow → jmcb-topic-selection → jmcb-literature-positioning → jmcb-identification → jmcb-empirical-design → jmcb-robustness → jmcb-tables-figures → jmcb-internet-appendix → jmcb-writing-style → jmcb-submission → jmcb-referee-strategy → jmcb-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jmcb-workflow`](skills/jmcb-workflow/SKILL.md) | Sorts the paper into structural model, macro shock, bank-level design or policy evaluation, and names the first thing to fix |
| 2 | [`jmcb-topic-selection`](skills/jmcb-topic-selection/SKILL.md) | Decides between JMCB and its monetary, macro and finance neighbors, and writes down which policy decision the result informs |
| 3 | [`jmcb-literature-positioning`](skills/jmcb-literature-positioning/SKILL.md) | Sets the paper against the canonical channels (bank lending, financial accelerator, deposits) and states what it changes |
| 4 | [`jmcb-identification`](skills/jmcb-identification/SKILL.md) | Tests monetary shocks, SVAR restrictions, model parameters and bank-panel designs |
| 5 | [`jmcb-empirical-design`](skills/jmcb-empirical-design/SKILL.md) | Documents bank and central-bank data: sources, definitions, mergers, sample window and timing |
| 6 | [`jmcb-robustness`](skills/jmcb-robustness/SKILL.md) | Matches each check to a named doubt: a contaminated shock, lag length, crisis years, standard errors that are too small |
| 7 | [`jmcb-tables-figures`](skills/jmcb-tables-figures/SKILL.md) | Impulse responses, event studies and regression tables that show shock size, units, horizon and economic meaning |
| 8 | [`jmcb-internet-appendix`](skills/jmcb-internet-appendix/SKILL.md) | Decides what stays in the 40 pages and what moves to the online appendix, and plans replication with restricted data |
| 9 | [`jmcb-writing-style`](skills/jmcb-writing-style/SKILL.md) | Rewrites abstract and introduction so that question, headline number and policy meaning come first |
| 10 | [`jmcb-submission`](skills/jmcb-submission/SKILL.md) | Last check before Editorial Express: page count, fee, title page, citations and data-waiver request |
| 11 | [`jmcb-referee-strategy`](skills/jmcb-referee-strategy/SKILL.md) | Plays the macro, banking, modeling and policy referee before submission and moves the answers into the text |
| 12 | [`jmcb-rebuttal`](skills/jmcb-rebuttal/SKILL.md) | Orders the revision by the editor's priorities, above all shock contamination and supply versus demand, then answers point by point |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://onlinelibrary.wiley.com/journal/15384616

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
