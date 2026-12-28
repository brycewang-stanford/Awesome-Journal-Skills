# Experimental Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Experimental Economics Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-experimental%20economics-102a54)](https://www.cambridge.org/core/journals/experimental-economics)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.cambridge.org/core/journals/experimental-economics)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for submitting to **Experimental Economics**, a journal of the Economic Science Association (ESA). It selects by method, not by topic: laboratory and field experiments in any area of economics, papers on how to run experiments, and replications of disputed findings. Two rules allow no exception. Participants may not be deceived, and they must be paid real incentives for what they decide. A paper that breaks either one will not be considered, however important its question.

**Official basis checked 2026-12-27** (published by Cambridge University Press for the ESA since January 2025; re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | What holds at Experimental Economics |
|----------|--------------------------------------|
| What does it print? | Lab and field experiments in economics, and in accounting, finance, political science and the psychology of decision making; theory and econometrics that start from experimental data; methodology; replications. Article types: Original Paper, Registered Report, Special Issue Submission, Experimental Tools |
| The two fixed rules | No deception, and paid decisions. By common practice in the field, keeping information back or using neutral wording is not deception; telling participants something false is, for example invented feedback, fake co-players or a rigged "random" draw. The journal's pages do not define the line themselves |
| What matters most? | The design. Treatment and control should differ in one thing, and rival theories should predict different behavior when it changes. A standard dictator game with a new story is usually not enough |
| What do referees check in the statistics? | A power calculation behind the sample size; inference at the level of the session or matching group, because decisions inside a group affect each other; correction when there are several treatments or outcomes. A null result from a well-powered design is worth publishing |
| What goes in at submission? | The instructions participants received. Before acceptance, the Data Editor evaluates a replication package: original instructions with an English translation, programs, raw data and a readme |
| Who reviews it? | Single-anonymized: referees see the authors' names, so the manuscript is not anonymized. Usually at least two referees, and two editors must approve an acceptance |
| Format | Abstract of 150 to 250 words, 4 to 6 keywords, APA 7 references. A "Statements and Declarations" section is required, and incomplete submissions are sent back. The corresponding author needs an ORCID iD. No page or word limit is stated |
| Costs | Fully open access, with a charge after acceptance. The fees page gives two sets of figures: a table with USD 3,655 (ESA members USD 2,925), possibly plus tax, and a sentence with USD 3,450 (members USD 2,760). Budget for the higher one and ask Cambridge. Institutional agreements can cover it, and authors with no funds for it can have it waived in full |
| How do the neighbors differ? | If the interest lies in the topic more than the design, send it to Journal of Economic Behavior & Organization. If it lies in a theorem that the experiment illustrates, the natural home is Games and Economic Behavior, but check who edits it first. If the experiment is one leg of a wider argument, try AEJ: Microeconomics. Short replications, null results, software notes and comments suit the ESA's other journal, Journal of the Economic Science Association (JESA) |
| What gets turned away? | Anything that looks like deception; hypothetical or token payments; missing instructions; a treatment that changes several things at once; tests that count every decision as an independent observation |

The two rules, process, format and charges were checked on 2026-12-27 and 28; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The views on design and statistics, and the comparisons with other journals, are this pack's judgment, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Experimental-Economics-Skills
/plugin install experimental-economics-skills
```

Manual use: start with [`skills/expecon-workflow/SKILL.md`](skills/expecon-workflow/SKILL.md).

## Default Workflow

```text
expecon-workflow → expecon-topic-selection → expecon-literature-positioning → expecon-theory-model → expecon-identification → expecon-robustness → expecon-tables-figures → expecon-writing-style → expecon-replication-package → expecon-referee-strategy → expecon-submission → expecon-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`expecon-workflow`](skills/expecon-workflow/SKILL.md) | Checks the two fixed rules first, then finds what is holding the paper back and names the next skill |
| 2 | [`expecon-topic-selection`](skills/expecon-topic-selection/SKILL.md) | Judges whether the question needs an experiment, chooses the treatment contrast, and settles pre-registration before any data are collected |
| 3 | [`expecon-literature-positioning`](skills/expecon-literature-positioning/SKILL.md) | Names the closest existing experiment, the one thing you change, and the two theories that change can tell apart |
| 4 | [`expecon-identification`](skills/expecon-identification/SKILL.md) | Checks control: incentive compatibility, randomization, no deception, and treatments not confounded with sessions |
| 5 | [`expecon-theory-model`](skills/expecon-theory-model/SKILL.md) | Writes down the game participants face and derives what each rival theory predicts in every treatment, before the data |
| 6 | [`expecon-robustness`](skills/expecon-robustness/SKILL.md) | Checks power, the independent unit, multiple testing, and whether results survive exclusion rules and learning |
| 7 | [`expecon-tables-figures`](skills/expecon-tables-figures/SKILL.md) | Makes the treatment effect and its uncertainty visible at once: raw behavior first, then tests, then regressions |
| 8 | [`expecon-writing-style`](skills/expecon-writing-style/SKILL.md) | Revises the abstract, introduction and design section until a reader could rerun the experiment from the text |
| 9 | [`expecon-replication-package`](skills/expecon-replication-package/SKILL.md) | Assembles instructions, z-Tree or oTree programs, raw data and analysis code to the ESA policy |
| 10 | [`expecon-referee-strategy`](skills/expecon-referee-strategy/SKILL.md) | Reads the draft as an experimentalist referee would, and sorts objections into fix now, disclose, or answer in the text |
| 11 | [`expecon-submission`](skills/expecon-submission/SKILL.md) | Checks the two rules, the instructions, authors on the title page, the declarations and the files for Editorial Manager |
| 12 | [`expecon-rebuttal`](skills/expecon-rebuttal/SKILL.md) | Plans the reply to a decision letter, above all when referees ask for another treatment or more sessions |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.cambridge.org/core/journals/experimental-economics
- https://www.cambridge.org/core/journals/experimental-economics/information/author-instructions/preparing-your-materials

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
