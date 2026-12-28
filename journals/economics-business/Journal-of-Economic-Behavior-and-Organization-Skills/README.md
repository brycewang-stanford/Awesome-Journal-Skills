# Journal of Economic Behavior and Organization Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Economic Behavior and Organization Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jebo-102a54)](https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization)

English | [简体中文](README.zh-CN.md)

These twelve agent skills help you prepare a manuscript for the **Journal of Economic Behavior and Organization (JEBO)**, an Elsevier journal on how people and organizations make economic decisions, and on economic change. It takes theory, laboratory and field experiments, observational studies and agent-based simulation. This pack reads all of them with one question: what preference, belief, rule of thumb or institutional response produces the result, and does the paper measure or model it?

**Official basis checked 2026-12-27** (re-check volatile details before submission; note the US$ 175 non-refundable submission fee): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| What to know | JEBO in practice |
|--------------|------------------|
| Topics | Economic decisions, organization, behavior and economic change, in theory and in data. The journal encourages controlled laboratory experiments. Typical subjects are bounded rationality, social preferences, heuristics and biases, learning, institutions and evolutionary or agent-based models |
| A question that fits | One that can be written as "people do X because of Y, and so markets or organizations show Z", and still makes sense without the name of the dataset. Y has to be measured or modelled in the paper, not added in the discussion |
| Experiments | Payoffs that make honest answers and real effort worthwhile; no deception, or a strong reason for it; comprehension checks; evidence that subjects were not simply pleasing the experimenter; a correction when many arms are compared |
| Field data and simulation | Observational papers need a credible design and then separate evidence that ties the estimate to the behavioral channel. Simulations need a basis for the behavioral rules, parameter sweeps and reported seeds |
| Replications | More open to a replication or a close extension than the general-interest journals, provided the introduction says so and names what is new: another population, other incentives, or the condition under which the result breaks |
| What gets turned away | A clean causal estimate with a behavioral story added in the conclusion; one laboratory task with no argument that the mechanism travels; unexplained deception; a replication presented as a discovery |
| Review | Single anonymized: reviewers see the authors' names, so do not strip them out. An editor screens first; papers sent out typically get at least two reviewers |
| Submission fee | US$ 175 for new submissions. The paper is considered only after payment, and the fee is not refunded after a rejection without review. Transfers from another Elsevier journal do not pay again |
| Format | Abstract up to 250 words, 1 to 7 keywords. Highlights are required: a separate editable file with 3 to 5 bullets of at most 85 characters, spaces included. Source files in Word or LaTeX, not PDF |
| Experimental instructions | The February 2024 Guide requires them in one separate file, in the original language and in English, with screenshots or record sheets, and returns papers without them unevaluated. The current wording is 待核实 (to be verified); prepare the file as if the rule stands |
| Data | Deposit the research data in a repository and cite and link it, or state why it cannot be shared |

The nearest journals, and where the line falls:

| If the paper mainly offers… | Consider |
|-----------------------------|----------|
| a new experimental method or elicitation tool | Experimental Economics |
| a theorem on equilibrium, learning or mechanism design | Games and Economic Behavior. Its editors resigned in August 2026 and left in November, so check who handles papers there now |
| an estimate of a policy's effect, with behavior in second place | Journal of Public Economics |
| organization theory in the management sense | Management Science |
| psychology first, with a light economic decision | Journal of Economic Psychology |

Fee, review and format were checked on 2026-12-27. The live Guide could not be opened, so they were read from search-engine copies of the current page; look again before you pay. What makes a question fit, the advice on experiments, field data and replications, what gets turned away and the comparison of journals are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Economic-Behavior-and-Organization-Skills
/plugin install jebo-skills
```

Manual use: start with [`skills/jebo-workflow/SKILL.md`](skills/jebo-workflow/SKILL.md).

## Default Workflow

```text
jebo-workflow → jebo-topic-selection → jebo-literature-positioning → jebo-identification → jebo-theory-model → jebo-robustness → jebo-tables-figures → jebo-writing-style → jebo-replication-package → jebo-referee-strategy → jebo-submission → jebo-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jebo-workflow`](skills/jebo-workflow/SKILL.md) | Sorts the paper into experiment, observational study, theory or simulation, finds the bottleneck and names the next skill |
| 2 | [`jebo-topic-selection`](skills/jebo-topic-selection/SKILL.md) | Tests whether a behavioral mechanism carries the paper, compares JEBO with its neighbours, and writes the "who does what, and why" sentence |
| 3 | [`jebo-literature-positioning`](skills/jebo-literature-positioning/SKILL.md) | States what was known, what was missing and what this paper adds, and says honestly when it is a replication or extension |
| 4 | [`jebo-identification`](skills/jebo-identification/SKILL.md) | Checks experimental designs (incentives, no deception, comprehension, demand effects) and DiD, IV or RDD designs for whether they isolate the claimed mechanism |
| 5 | [`jebo-theory-model`](skills/jebo-theory-model/SKILL.md) | Chooses how much model the paper needs and writes a prediction the rational benchmark does not make; also covers agent-based models |
| 6 | [`jebo-robustness`](skills/jebo-robustness/SKILL.md) | Matches each check to a threat: demand effects, multiple comparisons, confusion, attrition, or tuning in a simulation |
| 7 | [`jebo-tables-figures`](skills/jebo-tables-figures/SKILL.md) | Builds treatment comparisons, round-by-round plots and distributions that show the behavior without the text |
| 8 | [`jebo-writing-style`](skills/jebo-writing-style/SKILL.md) | Puts what people do, and why, ahead of the method, in prose that experimenters, theorists and organization economists can all follow |
| 9 | [`jebo-replication-package`](skills/jebo-replication-package/SKILL.md) | Collects instructions, z-Tree or oTree code, raw data, analysis scripts and the data statement so that others can rerun the experiment |
| 10 | [`jebo-referee-strategy`](skills/jebo-referee-strategy/SKILL.md) | Raises the likely objections before submission: demand effects, rival mechanisms, generality, and why JEBO |
| 11 | [`jebo-submission`](skills/jebo-submission/SKILL.md) | Runs the final check: US$ 175 fee, abstract, keywords, Highlights, declarations, data and the separate instructions file |
| 12 | [`jebo-rebuttal`](skills/jebo-rebuttal/SKILL.md) | Reads the editor's letter first, sorts the comments, plans extra treatments or sessions, and structures the reply |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization
- https://www.sciencedirect.com/journal/journal-of-economic-behavior-and-organization/publish/guide-for-authors

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
