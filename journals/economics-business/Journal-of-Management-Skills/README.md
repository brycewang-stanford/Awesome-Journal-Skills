# Journal of Management Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Management Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jomgmt-102a54)](https://journals.sagepub.com/home/jom)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://journals.sagepub.com/home/jom)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for papers going to the **Journal of Management (JOMgmt)**, usually called JOM, the journal of the Southern Management Association, published by SAGE eight times a year. It covers organizational behavior, human resources, strategy, entrepreneurship and research methods, and asks for a theoretical contribution and a method that will stand up to methodologists. More than its siblings, it gives reviews and meta-analyses a place of their own. The skills start with that choice (empirical paper, meta-analysis or review) and then work through theory, measurement and the 50-page limit.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack for the Journal of Management?

One question settles most cases of fit: would a strategy scholar and an organizational-behavior scholar both care about the mechanism? A paper that matters only inside its own subfield will struggle at the desk.

| Question | At the Journal of Management |
|----------|------------------------------|
| Scope | Organizational behavior, human resources, strategy, entrepreneurship, research methods. The mechanism must mean something to management scholars outside your area |
| Theory | Each hypothesis explains why the effect occurs and when it grows, fades or reverses. "Based on social exchange theory" is not an argument. A new construct must be told apart from the ones already in use |
| Measurement and design | Many referees know methods well. A self-report survey from one source at one time draws the most fire. Causal claims need an experiment, a time lag or an identification strategy; team-level theory cannot be tested by OLS on individuals |
| Meta-analyses | Submitted as regular research papers at any time. Correct for sampling and measurement error, then use the pooled evidence to decide between theories; an average correlation is not enough |
| Reviews | Go to the Review Issues, published each January and July, through a proposal first (in 2026 the window was 1 to 30 June). They need an integrating framework and a research agenda, not a list of papers. An invited paper is still reviewed and may be rejected |
| Against the Academy of Management Journal | A similar bar, but AMJ is mainly for empirical studies and has no matching tradition of reviews and meta-analyses |
| Against the Strategic Management Journal | SMJ is for strategy, competitive advantage and firm performance; micro work on behavior or human resources does not fit there |
| Against the Journal of Management Studies and Organization Science | JMS is more open to qualitative, process and critical work; Organization Science prizes new organization theory and bold methods. JOM leans toward hypotheses stated first and tested with quantitative data |
| What it turns away | "Nobody has studied X in setting Y"; a meta-analysis that settles no theory; a paper rejected by AMJ and sent on unchanged |
| Length | 50 pages, counting text, notes, references, appendices, tables and figures; papers well over the limit go back unreviewed. A first submission may not include an online supplement, so what does not fit is cut |
| Style | Title up to 15 words and abstract up to 250, both typed into ScholarOne. References follow the journal's own JOM Style Guide, not APA. Quantitative papers give exact p values (p = .072), never stars |
| Review and statements | Double-blind. Data shared with your other papers go in an anonymized data transparency table. If you used AI, name the tool and its use in the Methods section. For data collected online, report the safeguards against bots and careless respondents. The author instructions mention no submission fee |

The rules on length, anonymity, AI and proposals were checked again on 2026-12-28. The evidence bar, the comparison with other journals and the list of poor fits are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Management-Skills
/plugin install journal-of-management-skills
```

Manual use: start with [`skills/jmgmt-workflow/SKILL.md`](skills/jmgmt-workflow/SKILL.md).

## Default Workflow

```text
jmgmt-workflow → jmgmt-topic-selection → jmgmt-theory-development → jmgmt-literature-positioning → jmgmt-methods → jmgmt-data-analysis → jmgmt-contribution-framing → jmgmt-tables-figures → jmgmt-writing-style → jmgmt-submission → jmgmt-review-process → jmgmt-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jmgmt-workflow`](skills/jmgmt-workflow/SKILL.md) | Tells a micro study from a macro study, a meta-analysis or a review, finds the first gap, and names the next skill |
| 2 | [`jmgmt-topic-selection`](skills/jmgmt-topic-selection/SKILL.md) | Settles the question and the article type (empirical, meta-analysis or review), and names a better journal when JOM is wrong |
| 3 | [`jmgmt-theory-development`](skills/jmgmt-theory-development/SKILL.md) | Works out constructs, mechanism, boundary conditions and hypotheses, or the integrating framework of a review |
| 4 | [`jmgmt-literature-positioning`](skills/jmgmt-literature-positioning/SKILL.md) | Picks the debate to enter, names a doubtful assumption in it, and says why JOM rather than AMJ, SMJ or JMS |
| 5 | [`jmgmt-methods`](skills/jmgmt-methods/SKILL.md) | Designs the study: common-method bias, endogeneity, scale validation, levels of analysis, the coding plan of a meta-analysis |
| 6 | [`jmgmt-data-analysis`](skills/jmgmt-data-analysis/SKILL.md) | Runs SEM and CFA, multilevel models, regression with interactions, mediation, and meta-analysis with artifact corrections |
| 7 | [`jmgmt-contribution-framing`](skills/jmgmt-contribution-framing/SKILL.md) | States what we now know about the theory that we did not, and builds the discussion on it |
| 8 | [`jmgmt-tables-figures`](skills/jmgmt-tables-figures/SKILL.md) | Makes the correlation table, measurement table, model figure and forest plot in JOM style, with exact p values and no stars |
| 9 | [`jmgmt-writing-style`](skills/jmgmt-writing-style/SKILL.md) | Edits the introduction, title and abstract and brings the whole paper under 50 pages |
| 10 | [`jmgmt-submission`](skills/jmgmt-submission/SKILL.md) | Checks length, masking, data transparency table, AI statement and style before ScholarOne |
| 11 | [`jmgmt-review-process`](skills/jmgmt-review-process/SKILL.md) | Explains desk screening, repeated revision rounds and the Review Issue route, and how to read the decision letter |
| 12 | [`jmgmt-rebuttal`](skills/jmgmt-rebuttal/SKILL.md) | Writes the response: the editor's priorities first, then each reviewer, still within 50 pages |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://journals.sagepub.com/home/jom
- https://journals.sagepub.com/author-instructions/JOM

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
