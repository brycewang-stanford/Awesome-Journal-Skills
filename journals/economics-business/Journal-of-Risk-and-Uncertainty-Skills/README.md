# Journal of Risk and Uncertainty Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Risk and Uncertainty Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jru-102a54)](https://link.springer.com/journal/11166)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://link.springer.com/journal/11166)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for manuscripts targeted at **Journal of Risk and Uncertainty (JRU)**. JRU publishes one kind of question: how people decide under risk and uncertainty, and how those preferences can be measured. Expected utility and its alternatives, risk and ambiguity attitudes, the value of a statistical life (VSL) and insurance demand all belong here, in theory, experiments or field data. A paper in which risk is only part of the setting does not.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | At JRU |
|----------|--------|
| What it publishes | Decision theory, experiments on risky choice, real-world risk taking, behavioral models of choice, and risk and public policy. Reviews are welcome |
| What it says it does not publish | Its scope page rules out four things: finance and behavioral finance, game theory, note-length papers, and papers that treat Likert-type scales as cardinal |
| Where the result has to land | On a parameter or function of risk or uncertainty: utility curvature, probability weighting, ambiguity attitude, a VSL, an insurance elasticity. "Small firms buy too little insurance" is a market fact. "They buy too little because they are ambiguity averse, not because they underrate disasters" is a JRU claim |
| Theory | Say which choices the model predicts and which it rules out. A model that fits any data explains nothing. Fix the reference point in advance |
| Experiments | Explain why participants have a reason to answer truthfully, and under which assumption. Separate utility curvature from probability weighting; one price list, such as Holt–Laury, cannot |
| Field data | Separate preferences from beliefs and from liquidity constraints. A VSL from wages and fatality risk must deal with workers choosing risky jobs, and be set beside the existing meta-analyses |
| Experimental Economics | If the risk task could be swapped for another task and the contribution would survive, the contribution is the method: send it there |
| Journal of Economic Behavior and Organization | For several behavioral findings without one decision-theoretic claim |
| Games and Economic Behavior, Management Science, Theory and Decision | For a game or equilibrium (check first who handles papers now); for a decision tool for managers; for axioms with nothing testable in them |
| What it turns away | An ordinary behavioral anomaly relabelled "risk"; "the first study in country Y"; an ambiguity paper that engages only risk models; a result that changes with the functional form |
| Review | Single-anonymous, so do not strip your names. The aims page wants introductions that knowledgeable researchers in other disciplines can follow. The home page gave a median of 32 days from submission to first decision (page archived in October 2026) |
| Length and format | At most 40 pages counting notes, references, tables and legends; over 50, rejected without review. Abstract of 150–250 words, 4–6 keywords, JEL codes. Word files, or LaTeX for mathematical papers |
| Statements | A data availability statement, and competing interests under "Statements and Declarations". Papers without the relevant declarations are returned |
| Cost | No submission fee and no charge on the subscription route. Open access is optional: GBP 2,290, USD 3,190 or EUR 2,590 |

Rules were checked on 2026-12-27; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The publisher's site was down that day: the full guidelines were read in an October 2025 archive copy and the open-access price in search results, so open the live pages before you submit. The advice on evidence, the comparisons between journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Risk-and-Uncertainty-Skills
/plugin install jru-skills
```

Manual use: start with [`skills/jru-workflow/SKILL.md`](skills/jru-workflow/SKILL.md).

## Default Workflow

```text
jru-workflow → jru-topic-selection → jru-literature-positioning → jru-theory-model → jru-identification → jru-robustness → jru-tables-figures → jru-writing-style → jru-replication-package → jru-referee-strategy → jru-submission → jru-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jru-workflow`](skills/jru-workflow/SKILL.md) | Sorts the paper into theory, experiment, field estimation or comparison of elicitation methods, finds where it is stuck, and names the next skill |
| 2 | [`jru-topic-selection`](skills/jru-topic-selection/SKILL.md) | Checks that the paper is about a risk or uncertainty parameter; if not, reframes it or suggests another journal |
| 3 | [`jru-literature-positioning`](skills/jru-literature-positioning/SKILL.md) | Places the paper in one literature (expected utility and its critics, non-expected utility, ambiguity, elicitation, VSL, insurance) and states the gain over the two or three closest papers |
| 4 | [`jru-identification`](skills/jru-identification/SKILL.md) | Asks whether the choices reveal the parameter: incentive compatibility in experiments, source of variation in field data, preferences apart from beliefs |
| 5 | [`jru-theory-model`](skills/jru-theory-model/SKILL.md) | Connects axioms, functional form and behavior, and states what the model predicts and what it forbids |
| 6 | [`jru-robustness`](skills/jru-robustness/SKILL.md) | Orders checks by threat: functional form, elicitation device, stakes, heterogeneous participants, multiple tests |
| 7 | [`jru-tables-figures`](skills/jru-tables-figures/SKILL.md) | Plots weighting functions, value functions or ambiguity premia against the expected-utility benchmark, with confidence bands |
| 8 | [`jru-writing-style`](skills/jru-writing-style/SKILL.md) | Opens on the decision problem, gives the size and precision of the parameter early, and keeps risk, ambiguity, risk aversion and loss aversion apart |
| 9 | [`jru-replication-package`](skills/jru-replication-package/SKILL.md) | Collects instructions, screens, payment rule, z-Tree or oTree code, seeds and analysis code, and drafts the data availability statement |
| 10 | [`jru-referee-strategy`](skills/jru-referee-strategy/SKILL.md) | Reads the draft as a decision theorist, an experimentalist, a VSL economist and a defender of expected utility, and moves the key evidence into the text |
| 11 | [`jru-submission`](skills/jru-submission/SKILL.md) | Last check: 40 pages, abstract and keywords, JEL codes, declarations, editable source files, and a cover letter that says why JRU |
| 12 | [`jru-rebuttal`](skills/jru-rebuttal/SKILL.md) | Deals first with comments that threaten the main parameter, reports how far it moved, then answers point by point |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://link.springer.com/journal/11166
- https://link.springer.com/journal/11166/submission-guidelines

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
