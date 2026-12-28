# Journal of Financial Markets Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Financial Markets Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jfm-102a54)](https://www.sciencedirect.com/journal/journal-of-financial-markets)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.sciencedirect.com/journal/journal-of-financial-markets)

English | [简体中文](README.zh-CN.md)

These twelve agent skills help you prepare a manuscript for the **Journal of Financial Markets (JFM)**, Elsevier's journal on how securities are traded and priced. The pack is written for papers whose main force sits inside the trading process: spreads, depth, order flow, trading rules, price discovery. It spends most of its effort on what microstructure referees check first, which is how liquidity was measured and what makes the variation exogenous.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| What to know | JFM in practice |
|--------------|-----------------|
| Topics | Securities trading and pricing: the design of trading mechanisms, order placement, information in markets, liquidity and price discovery, with a balance of theory and evidence. The official scope also covers intermediation tied to securities investment, such as brokerage and mutual funds, and price behaviour over short and long horizons |
| A question that fits | One you cannot state without spreads, depth, order flow, trading rules or price formation. "Index-fund ownership affects returns" is general asset pricing. "Rebalancing trades change price impact and quoted depth" is a JFM question |
| Measuring liquidity | Often the main dispute. Say how trades were signed, how they were matched to quotes and which records were dropped, then repeat the result with another measure: quoted, effective or realized spread, or Amihud. Daily proxies cannot support an intraday claim |
| Identification | Liquidity, volume and volatility move one another, so controls do not settle causality. The best variation comes from changes in market structure: tick-size pilots, decimalization, circuit breakers, a new venue. Separate the mechanical effect of a rule from the change in how people trade |
| Institutional detail | Describe the market you study. The logic of an equity limit order book does not carry over to dealer-traded corporate bonds, to FX without a consolidated tape, or to an automated market maker |
| Theory papers | The model has to predict something observable in a market: a spread, depth, price impact or the speed of price discovery |
| What gets turned away | A corporate-finance or macro mechanism with a liquidity variable attached; a result that holds for one liquidity measure only; an event window placed where the effect is largest; ordinary standard errors on a stock-by-day panel |
| Review | Double anonymized, with author details on a separate title page and none in the manuscript or its file properties. The journal home reported 3 days to a first decision and 63 days to a decision after review (October 2026 archive) |
| Submission fee | US$275 for new submissions, due before the paper is considered; half is refunded if the editor rejects it without review. The figure comes from an undated copy of the Guide, so check the payment screen |
| Format | Abstract up to 250 words, 1 to 7 keywords, Highlights required, editable source files rather than PDF. Current rules on JEL codes and reference style are 待核实 (to be verified) |
| Data | Depositing the data, or explaining why it cannot be shared, is encouraged, not required |

The nearest journals, and where the line falls:

| If the paper mainly offers… | Consider |
|-----------------------------|----------|
| a result that matters across finance | Journal of Finance |
| broad evidence on firms or asset prices | Journal of Financial Economics |
| a model or design of general use | Review of Financial Studies |
| a detailed account of how one market works, with a tested mechanism | JFM. The general journals will ask for wider meaning; here depth in one market can be enough |

Review, fee and format were checked on 2026-12-27, and the scope was read from the October 2026 archive of the journal home. What makes a question fit, the advice on measurement, identification, market detail and theory, what gets turned away and the comparison of journals are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Financial-Markets-Skills
/plugin install jfm-skills
```

Manual use: start with [`skills/jfm-workflow/SKILL.md`](skills/jfm-workflow/SKILL.md).

## Default Workflow

```text
jfm-workflow → jfm-topic-selection → jfm-literature-positioning → jfm-identification → jfm-empirical-design → jfm-robustness → jfm-tables-figures → jfm-internet-appendix → jfm-writing-style → jfm-submission → jfm-referee-strategy → jfm-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jfm-workflow`](skills/jfm-workflow/SKILL.md) | Sorts the paper into trade-and-quote evidence, a market-structure change, theory, liquidity pricing or fast trading, finds the bottleneck and names the next skill |
| 2 | [`jfm-topic-selection`](skills/jfm-topic-selection/SKILL.md) | Tests whether the mechanism lives in the trading process, compares JFM with the general finance journals, and looks for a microstructure version of a broad question |
| 3 | [`jfm-literature-positioning`](skills/jfm-literature-positioning/SKILL.md) | Places the paper in its line of work (Kyle, Glosten-Milgrom, Amihud and others) and names the three to five closest papers and what they left open |
| 4 | [`jfm-identification`](skills/jfm-identification/SKILL.md) | Checks DiD, RDD and intraday event studies built on market-structure changes, and says what in the data pins down PIN or Kyle's lambda |
| 5 | [`jfm-empirical-design`](skills/jfm-empirical-design/SKILL.md) | Sets sample and cleaning rules: trade-quote matching, trade signing, the intraday U-shape, and how spreads, depth and price impact are built |
| 6 | [`jfm-robustness`](skills/jfm-robustness/SKILL.md) | Changes the liquidity measure first, then tests inference, sample filters and microstructure noise, each against a named doubt |
| 7 | [`jfm-tables-figures`](skills/jfm-tables-figures/SKILL.md) | Builds spread, depth, price-impact and event-study exhibits with units, horizons and pre-event periods shown |
| 8 | [`jfm-internet-appendix`](skills/jfm-internet-appendix/SKILL.md) | Decides what stays in the text and what moves to the appendix, writes the codebook, and documents access to TAQ or proprietary feeds |
| 9 | [`jfm-writing-style`](skills/jfm-writing-style/SKILL.md) | Names the trading mechanism in the first paragraph, gets venue, matching rule and tick size right, and states results in basis points |
| 10 | [`jfm-submission`](skills/jfm-submission/SKILL.md) | Checks anonymity, the submission fee, Highlights, declarations and the data statement before upload |
| 11 | [`jfm-referee-strategy`](skills/jfm-referee-strategy/SKILL.md) | Raises a microstructure referee's objections before submission, and sorts a report into fatal, fixable and arguable points |
| 12 | [`jfm-rebuttal`](skills/jfm-rebuttal/SKILL.md) | Writes the point-by-point reply: another liquidity measure for a measurement doubt, a better design rather than more controls for endogeneity |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.sciencedirect.com/journal/journal-of-financial-markets
- https://www.elsevier.com/journals/journal-of-financial-markets/1386-4181/guide-for-authors

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
