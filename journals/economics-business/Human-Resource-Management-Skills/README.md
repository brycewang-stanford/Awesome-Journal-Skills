# Human Resource Management Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Human Resource Management Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-hrm-102a54)](https://onlinelibrary.wiley.com/journal/1099050x)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://onlinelibrary.wiley.com/journal/1099050x)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for a manuscript aimed at **Human Resource Management (HRM)**, the US-based Wiley journal on how employers design and carry out HR practices, how employees experience them, and what follows for people and organizations. The journal sets two tests at once. A paper has to move the scholarly literature, and it has to say what the result means for workforce policy or HR practice. Miss either half and the Editor-in-Chief, who screens every paper before review, has a reason to return it.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

Check the title first. *Human Resource Management Journal* (HRMJ) is a different Wiley journal, linked to the CIPD in the UK, with a more critical, employment-relations outlook.

| Question | What holds at HRM |
|----------|-------------------|
| What is it about? | HR practices and systems, the employment relationship, talent, and their results, for individuals, teams, firms or across levels. Quantitative, qualitative, meta-analytic and critical-review work are all in scope. Before you start, ask whose HR decision changes if you are right |
| The scholarly half | At least one step forward in theory, evidence or method. "The first study in this country or sector" is not a step |
| The practical half | Name the practice, the people it works for, the conditions and the size of the effect. Referees recognize "managers should pay attention to X" as filler |
| Survey studies | Take the predictor and the outcome from different people at different times. Common-method bias has to be designed out; a Harman test added afterwards does not answer the objection |
| Multilevel studies | Report r_wg and ICC when individual ratings are averaged into a unit score, and model the nesting. OLS on employees nested in units will not do |
| Firm-performance studies | Firms choose their HR systems, so adoption is endogenous. Use panel fixed effects, a difference-in-differences design, an instrument or a natural experiment, and state what each one assumes |
| What gets turned away? | Careful micro-psychology with nothing an HR department could act on; a timely management essay with no scholarly advance; causal advice drawn from one cross-sectional self-report survey |
| Review | Double-blind, with the title page as a separate file. The Editor-in-Chief decides whether a paper goes to referees |
| Length | An Original Article runs to about 10,000–12,000 words, not counting references, tables, figures and appendices. It is the only article type the guidelines list. Unstructured abstract, at most 200 words |
| Required with the paper | Data availability statement, IRB statement and ORCID; a data transparency table if other studies have used the dataset. References in APA style |
| Portal and costs | Wiley Research Exchange, not ScholarOne. Open access is optional: USD 4,360 / GBP 2,860 / EUR 3,650 on Wiley's list of 23 December 2026 |

The nearest journals, and what a paper would need to move from there to here:

| Journal | Where its weight lies | What HRM would ask you to add |
|---------|-----------------------|-------------------------------|
| Human Resource Management Journal | Critical and European work on employment relations in context | The design of HR practices, and results that can be measured |
| Personnel Psychology | Selection, performance and individual differences | A link from the individual effect to the HR system, the unit or the firm |
| Journal of Applied Psychology | Psychological mechanisms within individuals | The HR practice as the cause, not only a state of mind |
| Academy of Management Journal | Tests of management theory in general | A consequence for practice or policy beside the extension of theory |
| Journal of Management | Strategy and organizational behaviour broadly, and reviews | The HR system or the employment relationship at the centre throughout |

Review, length, required statements and charges come from Wiley's pages, some read as search renderings or a 2024 archive copy; see [`resources/official-source-map.md`](resources/official-source-map.md). The rows from "What is it about?" to "What gets turned away?" and the comparison with other journals are mainly this pack's reading.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Human-Resource-Management-Skills
/plugin install human-resource-management-skills
```

Manual use: start with [`skills/hrm-workflow/SKILL.md`](skills/hrm-workflow/SKILL.md).

## Default Workflow

```text
hrm-workflow → hrm-topic-selection → hrm-theory-development → hrm-literature-positioning → hrm-methods → hrm-data-analysis → hrm-contribution-framing → hrm-tables-figures → hrm-writing-style → hrm-submission → hrm-review-process → hrm-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`hrm-workflow`](skills/hrm-workflow/SKILL.md) | Finds the step your draft is stuck on and names the skill to open next |
| 2 | [`hrm-topic-selection`](skills/hrm-topic-selection/SKILL.md) | Tests the question against both halves, scholarly and practical, and catches papers that belong at HRMJ or Personnel Psychology |
| 3 | [`hrm-theory-development`](skills/hrm-theory-development/SKILL.md) | Opens the black box between HR practice and performance with AMO, HR-system strength, social exchange or signaling, with hypotheses fixed before the results |
| 4 | [`hrm-literature-positioning`](skills/hrm-literature-positioning/SKILL.md) | Finds the conversation to join and the two to four works that own it, and says why the paper is for HRM and not HRMJ or JAP |
| 5 | [`hrm-methods`](skills/hrm-methods/SKILL.md) | Designs multi-source, multi-wave, multilevel studies that deal with common-method bias and self-selected adoption before data are collected |
| 6 | [`hrm-data-analysis`](skills/hrm-data-analysis/SKILL.md) | Runs multilevel models, SEM, mediation and moderation, and justifies aggregation; for qualitative work, sets out the coding trail |
| 7 | [`hrm-contribution-framing`](skills/hrm-contribution-framing/SKILL.md) | Writes the contribution as two sentences: what scholars now know, and which HR decision should change |
| 8 | [`hrm-tables-figures`](skills/hrm-tables-figures/SKILL.md) | Builds the correlation table with reliabilities, the stepwise model tables, the interaction plots and a model figure that matches the hypotheses |
| 9 | [`hrm-writing-style`](skills/hrm-writing-style/SKILL.md) | Makes the text readable to scholars and practitioners, with both halves of the contribution in the abstract and the first two pages |
| 10 | [`hrm-submission`](skills/hrm-submission/SKILL.md) | Last check before upload: anonymized main file and title page, APA style, data and IRB statements, ORCID, Research Exchange |
| 11 | [`hrm-review-process`](skills/hrm-review-process/SKILL.md) | Explains the Editor-in-Chief's screen, double-blind review and revision rounds, and how to find the editor's priorities in a decision letter |
| 12 | [`hrm-rebuttal`](skills/hrm-rebuttal/SKILL.md) | Drafts the point-by-point reply after revision, including to "common-method bias", "endogenous adoption" and "what is the practical implication?" |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://onlinelibrary.wiley.com/journal/1099050x
- https://onlinelibrary.wiley.com/page/journal/1099050x/homepage/forauthors.html

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
