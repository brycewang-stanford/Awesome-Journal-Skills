# International Economic Review Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="International Economic Review Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-ier-102a54)](https://onlinelibrary.wiley.com/journal/14682354)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://onlinelibrary.wiley.com/journal/14682354)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for a manuscript aimed at **International Economic Review (IER)**, founded in 1960, owned by the Economics Department of the University of Pennsylvania and the Institute of Social and Economic Research at Osaka University, and published with Wiley. "International" refers to that partnership; the topic need not cross a border. IER is a general journal. It prints theory, econometrics, structural macro and applied micro, with a lean, in this pack's reading, toward theory and structural models, and it asks first whether a result is right and how far it carries.

**Official basis checked 2026-06; re-verified 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | What holds at IER |
|----------|-------------------|
| What is it about? | Take away the dataset, the country and the institution. A result that economists in another field could use should remain. One that only a small circle needs belongs in a field journal |
| Theory papers | Say which assumption does the work and what happens when it is relaxed. Prove existence and uniqueness; "under standard conditions" is not a proof. Sign the comparative statics analytically where you can |
| Structural and quantitative macro | Show which feature of the data identifies each parameter, whether the model matches moments it was not fitted to, and why the parameters would not move with the policy in the counterfactual. The standard complaint is calibration passed off as estimation |
| Econometric methods | Compare directly with the estimator people use now, in large samples and in finite ones |
| Applied micro | A design that holds up (staggered adoption needs more than two-way fixed effects) and a mechanism that is not tied to one place or one rule |
| What gets turned away? | A clean estimate of purely local interest; a known result in new notation; a headline number that hangs on one undefended calibrated elasticity; "important for policy" as the main argument |
| Review | Single-blind: referees know who the authors are, according to Wiley's Author Compliance Tool |
| Costs | A submission fee of US$150, or ¥15,000 through the Japan office, paid after you submit. No review starts until it arrives. Open access is separate and optional: USD 3,750 / GBP 2,450 / EUR 3,160 |
| Length and format | At most 50 pages, double-spaced. Abstract at most 100 words. Appendix before the references, acknowledgments in footnote 1. A PDF uploaded to Editorial Express |
| Data and code | The journal has adopted the AER's data availability policy. You accept it by ticking a box at first submission, and data and programs must be in a public repository before publication. If data cannot be released, tell the editor when you submit, not after acceptance. Experimental papers attach the full instructions at submission |

The nearest journals, and where the difference lies:

| Journal | What is different at IER |
|---------|--------------------------|
| QJE, JPE, REStud | They also ask that the question itself be of the first importance. IER puts a correct, general result ahead of a striking topic |
| Econometrica, Quantitative Economics | Both are Econometric Society journals and put method first. A paper whose whole value is one theorem or one estimator may sit better there; at IER, show who else would use it |
| The Economic Journal, European Economic Review | IER leans further toward theory and structural models, and is stricter about formal argument |
| Field journals in trade, econometrics and so on | At IER the result has to leave the field: at least two kinds of reader should care |

Review, costs, length and data rules come from the pages of the journal and of Wiley; see [`resources/official-source-map.md`](resources/official-source-map.md). The rows from "What is it about?" to "What gets turned away?" and the comparison with other journals are mainly this pack's reading.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/International-Economic-Review-Skills
/plugin install ier-skills
```

Manual use: start with [`skills/ier-workflow/SKILL.md`](skills/ier-workflow/SKILL.md).

## Default Workflow

```text
ier-workflow → ier-topic-selection → ier-literature-positioning → ier-theory-model → ier-identification → ier-robustness → ier-tables-figures → ier-writing-style → ier-replication-package → ier-referee-strategy → ier-submission → ier-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`ier-workflow`](skills/ier-workflow/SKILL.md) | Finds the step your draft is stuck on and names the skill to open next |
| 2 | [`ier-topic-selection`](skills/ier-topic-selection/SKILL.md) | Tests whether the result stands without its dataset and country, and settles whether to write it as theory, structure, method or application |
| 3 | [`ier-literature-positioning`](skills/ier-literature-positioning/SKILL.md) | States what the frontier cannot do and you can, and separates the paper from the top five, Econometrica and the field journals |
| 4 | [`ier-identification`](skills/ier-identification/SKILL.md) | Shows which feature of the data identifies which parameter, or tests whether a DID, IV or RD design holds |
| 5 | [`ier-theory-model`](skills/ier-theory-model/SKILL.md) | Finds the assumptions that carry the result, relaxes them one by one, and firms up existence, uniqueness and comparative statics |
| 6 | [`ier-robustness`](skills/ier-robustness/SKILL.md) | Orders the checks by what could overturn the result, and reports the headline number as a range over uncertain parameters |
| 7 | [`ier-tables-figures`](skills/ier-tables-figures/SKILL.md) | Gives each exhibit one question to answer; the parameter table shows the identifying moment and the standard error beside each estimate |
| 8 | [`ier-writing-style`](skills/ier-writing-style/SKILL.md) | Reworks the introduction and the 100-word abstract so that the result and its conditions appear within two pages, readable from outside the field |
| 9 | [`ier-replication-package`](skills/ier-replication-package/SKILL.md) | Prepares data, code and readme for the AER-style policy, and a proof appendix that stands on its own |
| 10 | [`ier-referee-strategy`](skills/ier-referee-strategy/SKILL.md) | Finds the one objection most likely to sink the paper and answers it in the text before submission |
| 11 | [`ier-submission`](skills/ier-submission/SKILL.md) | Last check before upload: 50 pages, 100-word abstract, US$150 fee, restricted-data notice, Editorial Express |
| 12 | [`ier-rebuttal`](skills/ier-rebuttal/SKILL.md) | Sorts referee comments by whether they question correctness or generality, then plans the revision and the reply |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://onlinelibrary.wiley.com/journal/14682354
- https://onlinelibrary.wiley.com/page/journal/14682354/homepage/forauthors.html

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
