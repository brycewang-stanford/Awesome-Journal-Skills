# Review of Accounting Studies Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Review of Accounting Studies Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-rast-102a54)](https://link.springer.com/journal/11142)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://link.springer.com/journal/11142)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing, submitting and revising a paper for the **Review of Accounting Studies (RAST)**, Springer's journal of financial accounting and reporting: disclosure, earnings quality, valuation and capital markets, analysts, audit and tax. Two things set it apart from the other leading accounting journals. Analytical models stand on equal footing with archival work here, and some experiments appear as well. And the journal tries to decide early: most papers that are accepted get that decision on the first submission or the first revision. So send a paper that is close to final, and do not count on the review rounds to finish it.

**Official basis re-verified 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Topic | At RAST |
|---|---------|
| What it takes | Accounting research with a firm base in economics: archival, analytical and experimental. The accounting question has to be the thing studied, not a control variable |
| An archival paper must show | Which friction the accounting information acts on (information asymmetry, agency, contracting), and then a credible source of identification. Disputed measures, such as accruals quality or a disclosure index, need a second and third version |
| An analytical paper must show | The simplest information structure that yields the propositions, full proofs, and comparative statics with a meaning for accounting. An elegant model that says nothing about reporting does not pass |
| The best fit | A paper that joins a model to data: a test of what disclosure theory predicts, or a model that explains a known pattern. This is the pack's judgment |
| Review | Double-blind; the manuscript must not carry names, affiliations or acknowledgments. The journal aims to accept or reject early, and generally keeps revise-and-resubmit for new submissions that are not yet acceptable but have a clear path to publication |
| Submission fee | US$500 per paper, paid online within 7 days of submitting. No invoice is sent, and an unpaid paper is removed. If the paper is rejected without full review, the fee comes back less US$75. Resubmissions under review cost nothing more |
| Format | Abstract at most 150 words, 4 to 6 keywords, APA 7th edition references, footnotes and never endnotes. The guidelines state no page or word limit and do not mention JEL codes |
| Data | A data availability statement is required. Sharing the data is encouraged, not mandatory |
| Nearest journals | The Accounting Review: mostly archival, judged on the size of the contribution to the literature. Journal of Accounting Research: identification first, with a posted data-and-code package. Journal of Accounting and Economics: contracting and capital markets, in an economics style. Contemporary Accounting Research: broad, open to all methods. A model, or a model joined to a test, is more at home at RAST |
| What gets turned away | An asset-pricing paper that uses one accounting variable; a correlation between two accounting variables with no mechanism; a new estimator shown off on accounting data; an economics model with no accounting reading; a paper whose design or model is still moving |

Review, fee and format rules were checked 2026-12-27; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). Springer's site was down that day, so its pages were read in archive copies from December 2025 to March 2026; the London Business School editorial-office page, read directly, confirms the fee and the submission system. The Managing Editor is Lakshmanan (Shiva) Shivakumar of London Business School. The advice on what a paper must show, the comparisons between journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Review-of-Accounting-Studies-Skills
/plugin install review-of-accounting-studies-skills
```

Manual use: start with [`skills/revacc-workflow/SKILL.md`](skills/revacc-workflow/SKILL.md).

## Default Workflow

```text
revacc-workflow → revacc-topic-selection → revacc-theory-development → revacc-literature-positioning → revacc-methods → revacc-data-analysis → revacc-contribution-framing → revacc-tables-figures → revacc-writing-style → revacc-submission → revacc-review-process → revacc-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`revacc-workflow`](skills/revacc-workflow/SKILL.md) | Sorts the paper into archival, analytical or experimental, finds the step where it is stuck, and names the next skill |
| 2 | [`revacc-topic-selection`](skills/revacc-topic-selection/SKILL.md) | Tests whether this is a real financial-accounting question or a finance question that borrows accounting data, and says so when it belongs elsewhere |
| 3 | [`revacc-theory-development`](skills/revacc-theory-development/SKILL.md) | Archival: states the friction, channel and predicted sign. Analytical: fixes the information structure, equilibrium, propositions and proofs, and strips spare assumptions |
| 4 | [`revacc-literature-positioning`](skills/revacc-literature-positioning/SKILL.md) | Places the paper in one debate (disclosure, earnings, valuation, analysts, audit or tax) and states the step beyond the closest paper |
| 5 | [`revacc-methods`](skills/revacc-methods/SKILL.md) | Finds a credible shock and design for an accounting choice that is not random (DiD, IV, RDD, event study), or fixes a model's basics before solving |
| 6 | [`revacc-data-analysis`](skills/revacc-data-analysis/SKILL.md) | Runs estimates and checks: clustering by firm or by firm and year, other versions of the accounting measure, a record of screens and data versions |
| 7 | [`revacc-contribution-framing`](skills/revacc-contribution-framing/SKILL.md) | Turns the estimate or proposition into one sentence on what accounting learns, and under what conditions |
| 8 | [`revacc-tables-figures`](skills/revacc-tables-figures/SKILL.md) | Lays out variable definitions, descriptives, main results and event-time plots in accounting style; for models, plots the comparative statics |
| 9 | [`revacc-writing-style`](skills/revacc-writing-style/SKILL.md) | Puts the result and its accounting meaning on page one, cuts the abstract to 150 words, and gives a model's intuition before its algebra |
| 10 | [`revacc-submission`](skills/revacc-submission/SKILL.md) | Final check before Editorial Manager: full anonymity, payment within 7 days, title page, statements and files |
| 11 | [`revacc-review-process`](skills/revacc-review-process/SKILL.md) | Explains the early-decision policy, how to read a short rejection, whether to use the RAST Conference route, and when to try another journal |
| 12 | [`revacc-rebuttal`](skills/revacc-rebuttal/SKILL.md) | After a revise-and-resubmit: first resolves the identification, channel, measurement or model problem the editor names, then writes the replies |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://link.springer.com/journal/11142
- https://link.springer.com/journal/11142/submission-guidelines

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
