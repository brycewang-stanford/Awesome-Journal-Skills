# Journal of Management Studies Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Management Studies Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jms-102a54)](https://onlinelibrary.wiley.com/journal/14676486)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://onlinelibrary.wiley.com/journal/14676486)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for manuscripts targeted at **Journal of Management Studies (JMS)**. JMS belongs to the Society for the Advancement of Management Studies and is published by Wiley; its editorial office is at Durham University. It takes strategy, organization theory, entrepreneurship, innovation and organizational behaviour. As this pack reads it, what sets JMS apart is that it has no preferred method: a careful case, ethnography or process study counts as much as a large-sample regression. The pack keeps a qualitative and a quantitative route all the way through, and both start from a real management phenomenon and end in a theoretical contribution.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

The first thing to guard against at the JMS desk is that the editors cannot find a contribution to theory. However vivid the case or strong the coefficient, the paper has to say which management debate it changes, and how.

| Question | At JMS |
|----------|--------|
| What it wants | A phenomenon a manager would recognise, tied to a named debate such as institutional logics, dynamic capabilities or paradox theory. National and institutional context is an asset here |
| Qualitative papers | Reviewers do not ask for hypotheses to be added. They ask why these cases, how many interviews and documents, how quotations became constructs, and where the model is |
| Quantitative papers | Expect questions on common-method bias, endogeneity and robustness, and a request to deepen the mechanism. One significant moderator is not enough |
| Article types | Original Articles may be empirical or purely conceptual; reviews are welcome. For a Point–Counterpoint, email an outline naming the authors of both sides. JMS Says is a personal essay: a 300-word proposal first, then up to 3,000 words by invitation |
| Journal of Management and AMJ | They lean toward hypotheses tested on large samples. At JMS inductive work and hypothesis testing have equal standing |
| Organization Studies | More process philosophy, and organization theory for its own sake. JMS wants the theory to reach a management or strategy problem |
| AMR and Strategic Management Journal | AMR is for theory papers; a conceptual paper for JMS should hold on to a phenomenon and a JMS debate. Strategic Management Journal gives more weight to strategy questions with economics-style identification |
| What it turns away | "No one has studied X in country Y"; a rich case with no concepts drawn from it; a fashionable method in search of a question; a "first ever" claim that two citations refute |
| Length | Typically 10,000–13,000 words including tables, figures and references. Over 15,000, the paper may be sent back to be cut |
| Cover letter | Required. State the contribution to JMS debates and cite the JMS papers concerned, state your use of AI even if there was none, disclose earlier use of the data, and name people who already know the paper. Any AI use, copy-editing included, is also declared in the manuscript |
| Style | Abstract of at most 200 words; 4–6 keywords in alphabetical order; UK or US English throughout; endnotes only; tables numbered in Roman numerals |
| Review | Double-blind, with author details only on a separate title page. Papers that pass the desk go to three reviewers, and the editors aim to decide within three months |

Length, cover letter, style and review rules were re-checked on 2026-12-28. The journal's submission pages do not mention a submission fee. The evidence bar, the comparisons with other journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Management-Studies-Skills
/plugin install jms-skills
```

Manual use: start with [`skills/jms-workflow/SKILL.md`](skills/jms-workflow/SKILL.md).

## Default Workflow

```text
jms-workflow → jms-topic-selection → jms-theory-development → jms-literature-positioning → jms-methods → jms-data-analysis → jms-contribution-framing → jms-tables-figures → jms-writing-style → jms-submission → jms-review-process → jms-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jms-workflow`](skills/jms-workflow/SKILL.md) | Finds the stage at which a qualitative, process, quantitative or debate paper is stuck, and names the next skill |
| 2 | [`jms-topic-selection`](skills/jms-topic-selection/SKILL.md) | Tests for a real phenomenon, a named debate and a fitting method, then decides between JMS, AMR, AMJ, Organization Studies and SMJ |
| 3 | [`jms-theory-development`](skills/jms-theory-development/SKILL.md) | Derives mechanisms and hypotheses for quantitative papers; draws constructs, propositions and a process model out of qualitative material |
| 4 | [`jms-literature-positioning`](skills/jms-literature-positioning/SKILL.md) | Names the debate the paper enters, opens with a tension in it, and separates the paper from its closest rival |
| 5 | [`jms-methods`](skills/jms-methods/SKILL.md) | Matches the question to cases, ethnography, process data, survey, archive or experiment, and makes the case or sample selection defensible |
| 6 | [`jms-data-analysis`](skills/jms-data-analysis/SKILL.md) | Regression, SEM and robustness for quantitative work; coding, abduction and trustworthiness for qualitative work |
| 7 | [`jms-contribution-framing`](skills/jms-contribution-framing/SKILL.md) | Reduces the contribution to one sentence of the right size, and derives an implication with an actor, a decision and a condition |
| 8 | [`jms-tables-figures`](skills/jms-tables-figures/SKILL.md) | Regression tables and interaction plots, or the data-structure figure, quotation table and process model of a qualitative paper |
| 9 | [`jms-writing-style`](skills/jms-writing-style/SKILL.md) | Revises abstract, introduction and line of argument; checks JMS author–date references, endnotes and consistent UK or US spelling |
| 10 | [`jms-submission`](skills/jms-submission/SKILL.md) | Last check before ScholarOne: anonymity, word count, title page, article type and the required cover letter |
| 11 | [`jms-review-process`](skills/jms-review-process/SKILL.md) | Explains the desk screen and the usual rounds of revision, and helps you read the editor's letter |
| 12 | [`jms-rebuttal`](skills/jms-rebuttal/SKILL.md) | Drafts the response: first show the handling editor how the theoretical contribution became clear, then answer point by point |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://onlinelibrary.wiley.com/journal/14676486
- https://onlinelibrary.wiley.com/page/journal/14676486/homepage/forauthors.html

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
