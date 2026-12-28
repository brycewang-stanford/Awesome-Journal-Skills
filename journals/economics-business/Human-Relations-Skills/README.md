# Human Relations Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Human Relations Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-human%20relations-102a54)](https://journals.sagepub.com/home/hum)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://journals.sagepub.com/home/hum)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for a manuscript aimed at **Human Relations**, from the choice of question to the reply to reviewers. The journal was founded in 1947 and appears monthly, published by SAGE for the Tavistock Institute of Human Relations. Its subject is how people stand to one another at work: power, identity, control and resistance, emotion, the institutions of employment. In this pack's reading, ethnography, critical research, surveys and mixed methods compete on equal terms, and what sinks a paper is reporting an effect that leaves the relationship behind it unexplained.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

**FT50:** no longer on the list; the Financial Times removed Human Relations in its April 2026 revision ([USC Libraries](https://libguides.usc.edu/blogs/marshall/financial-times-50), [McMaster University Library](https://libguides.mcmaster.ca/ft-top50); read 2026-12-27).

## Why a separate stack?

Editors look at fit and contribution before any reviewer sees the paper. Good data are necessary to get past them, and not sufficient.

| Question | What holds at Human Relations |
|----------|-------------------------------|
| What is it about? | Social relationships in and around work. If the question still stands once the relationship is taken out, as with firm performance or a single personality trait, it probably belongs elsewhere |
| What counts as a contribution? | Officially, a strong theoretical and/or empirical contribution to the literature on work relationships and organizational work processes; a conceptual paper must make a substantive theoretical one. The pack's advice is to aim for theory either way: say what scholars assumed, then which part of it your study changes |
| What is the evidence bar? | Qualitative: why these sites and people, how long in the field, and how the material became concepts. Critical: a claim others can build on, not only an exposure. Quantitative: measures that hold up, and multilevel models when the theory crosses levels |
| What gets turned away? | A vivid case with thin theory; advice to managers dressed as research; a paper on AI or hybrid work chosen because it is topical, with no relational mechanism |
| Review articles | Taken only through the annual call for critical reviews. One sent at any other time is rejected without review |
| Review | Double-blind. No author names, acknowledgements or links to outside websites in the manuscript; cite your own work in the third person |
| Length | At most 13,000 words, counting abstract, endnotes, references and appendices but not tables and figures. Papers that are too long or wrongly formatted are sent back. Abstract 100–200 words |
| Cover letter | Must name the Human Relations papers yours connects to. AI may be used only for copy-editing and proofing; declare it in the submission form and the cover letter, never in the manuscript |
| Reused data | If other papers use the same dataset, attach a data transparency matrix of the variables or qualitative material they share |
| How often may you submit? | At most two single-authored papers in any 12 months, at least six months apart |
| Costs | The journal's pages state no submission fee, and there are no page charges. Open access is optional: USD 4,170 / GBP 3,058 on the 2026 price list |

The nearest journals, and where the difference lies:

| If the weight of the paper is on… | It may fit better at… | Human Relations would want |
|-----------------------------------|------------------------|----------------------------|
| A debate inside organization theory | Organization Studies (empirical papers only since June 2025) | An argument that sociologists and psychologists of work can also follow |
| The firm, strategy, use to managers | Journal of Management Studies | The relationship as the object of study, with advice to managers second |
| Labour markets, class, conditions of employment | Work, Employment and Society | The case carried up to a theory of organizing and relating, not left as an account of the labour process |
| One organizational-behaviour hypothesis, tested | Academy of Management Journal | The social setting as part of the explanation, not a moderated-mediation template |
| Critique as an end in itself | Organization | A constructive claim that follows from the critique |

The rows from "Review articles" down come from the journal's and publisher's own pages; sources and dates are in [`resources/official-source-map.md`](resources/official-source-map.md). The first four rows, except where they say "officially", and the comparison with other journals are this pack's reading.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Human-Relations-Skills
/plugin install human-relations-skills
```

Manual use: start with [`skills/humrel-workflow/SKILL.md`](skills/humrel-workflow/SKILL.md).

## Default Workflow

```text
humrel-workflow → humrel-topic-selection → humrel-theory-development → humrel-literature-positioning → humrel-methods → humrel-data-analysis → humrel-contribution-framing → humrel-tables-figures → humrel-writing-style → humrel-submission → humrel-review-process → humrel-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`humrel-workflow`](skills/humrel-workflow/SKILL.md) | Finds the step your draft is stuck on and names the skill to open next |
| 2 | [`humrel-topic-selection`](skills/humrel-topic-selection/SKILL.md) | Tests whether the question is about relationships at work, and whether it belongs here or at Organization Studies, JMS, AMJ, WES or Organization |
| 3 | [`humrel-theory-development`](skills/humrel-theory-development/SKILL.md) | Builds the mechanism out of social theory (power, identity, institutions), chooses process or variance form, and sets boundary conditions |
| 4 | [`humrel-literature-positioning`](skills/humrel-literature-positioning/SKILL.md) | Picks the scholarly conversation to join, states what it cannot explain, and ties the paper to recent debate in the journal |
| 5 | [`humrel-methods`](skills/humrel-methods/SKILL.md) | Chooses among ethnographic, critical, quantitative and mixed designs, and supplies the sampling logic, reflexivity or construct validity each one needs |
| 6 | [`humrel-data-analysis`](skills/humrel-data-analysis/SKILL.md) | Makes the path from evidence to theory visible: coding, critical interpretation, multilevel models and targeted robustness checks |
| 7 | [`humrel-contribution-framing`](skills/humrel-contribution-framing/SKILL.md) | Turns "we found X" into one sentence of theoretical contribution, no larger than the evidence allows |
| 8 | [`humrel-tables-figures`](skills/humrel-tables-figures/SKILL.md) | Builds the data-structure figure, quotation tables, process model and regression tables, and checks that none reveals the site or the authors |
| 9 | [`humrel-writing-style`](skills/humrel-writing-style/SKILL.md) | Keeps the theory in view in every section, brings in the researcher's own standpoint, and fits the text to 13,000 words; introduction and abstract come last |
| 10 | [`humrel-submission`](skills/humrel-submission/SKILL.md) | Last check before upload: anonymity, word count, SAGE Harvard references, cover letter, AI declaration, data transparency matrix |
| 11 | [`humrel-review-process`](skills/humrel-review-process/SKILL.md) | Explains the editors' first screen and the double-blind round, how to read a decision letter, and when to move to another journal |
| 12 | [`humrel-rebuttal`](skills/humrel-rebuttal/SKILL.md) | Drafts the reply once the paper is revised, with the question "did the theory get deeper?" answered first |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://journals.sagepub.com/home/hum
- https://journals.sagepub.com/author-instructions/HUM

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
