# Research Policy Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Research Policy Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-research%20policy-102a54)](https://www.sciencedirect.com/journal/research-policy)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.sciencedirect.com/journal/research-policy)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing, submitting and revising a paper for **Research Policy**, Elsevier's journal of innovation studies. It publishes work on how innovation comes about, how it spreads and how it should be governed: R&D and technological change, innovation systems, science and technology policy, entrepreneurship and technology management, links between universities and industry, intellectual property. Its readers include economists, management scholars and people who work on science and technology policy. Using patent data does not make a paper a Research Policy paper, and the journal treats a reference list drawn almost entirely from economics or management journals as a sign that the paper is out of scope.

**Official basis checked 2026-12-28** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Topic | At Research Policy |
|---|--------------------|
| The first screen | Is this innovation studies? The journal's FAQ says references "almost entirely" to economics or management journals signal an out-of-scope paper. Adding a few citations does not fix that. The question itself has to join a debate in innovation studies, such as absorptive capacity, sectoral innovation systems or mission-oriented policy |
| How to state the contribution | Say what innovation scholars believed and what they should believe now. "The subsidy raised patents by some percent" is a result. "The subsidy works by creating new collaborations, not by easing finance" is a contribution. Policy advice should follow from the mechanism |
| Methods | Econometrics, patent and publication analysis, surveys, case studies and mixed methods all appear; none has priority |
| Patent data | A patent is not an innovation, and a citation is not the value of knowledge. Explain why the measure suits your question; deal with self-citations, citations added by examiners and the cut-off in recent years; describe the build so others can repeat it. Patents and citations are counts: use count models, not logs with OLS |
| Policy evaluation | Before-and-after comparisons are not enough. A policy introduced in stages needs more than two-way fixed effects: use an estimator built for staggered timing, such as Callaway–Sant'Anna. Case studies generalize to theory, not to a population |
| Review | Double-blind; author details go in a separate file, and you cite your own published work normally. There is no single Editor-in-Chief. You choose the editor closest to your topic. Anyone who in the past five years worked at the same institution as one of the authors, collaborated with one, or had another professional or personal tie to one is ruled out, and an undeclared conflict leads to rejection |
| Rejection and timing | The official pages disagree. The FAQ (undated) says about half of new submissions are rejected without review and just under 10 percent are published. The 2024 author guide says about a third are desk-rejected, a third rejected after review and a third accepted. The journal home page, archived October 2026, reports 24 days to first decision, 111 days to a decision after review and 469 days to acceptance |
| Length and format | Research Articles: up to 8,000 to 10,000 words, counting footnotes, references and text in tables. Research Notes: 3,000 to 5,000 words, with a cover letter justifying the format; they are neither quicker nor held to a lower standard. Abstract at most 250 words, 1 to 7 keywords, and a separate file of 3 to 5 highlights of at most 85 characters each. Whether JEL codes are still asked for: 待核实 (unconfirmed) |
| Cost | No submission fee and no charge on the subscription route. Open access is listed at USD 4,500 before tax; the amount you would pay is shown at submission |
| Nearest journals | Competitive advantage and firm performance: Strategic Management Journal. Industry dynamics and firm capabilities: Industrial and Corporate Change. General management questions: Management Science. Managing a technology in practice: Technovation. New product development: JPIM. A paper on entrepreneurship should also say why it is not for the Journal of Business Venturing: its conclusion should be about innovation or technological change |
| What gets turned away | An economics or strategy paper with "innovation" added to the abstract; a clean estimate that says nothing about innovation theory or policy; "first study of this country and industry" as the contribution; a policy paragraph attached at the end |

Rules and figures were checked between 2026-11-24 and 2026-12-28; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The journal's pages block automated reading, so some facts come from search renderings and archive copies: open the live page before you submit. The advice on what a paper must show, the comparisons between journals and the reasons for rejection are this pack's reading, not statements by the journal, except where the FAQ is quoted.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Research-Policy-Skills
/plugin install research-policy-skills
```

Manual use: start with [`skills/respol-workflow/SKILL.md`](skills/respol-workflow/SKILL.md).

## Default Workflow

```text
respol-workflow → respol-topic-selection → respol-theory-development → respol-literature-positioning → respol-methods → respol-data-analysis → respol-contribution-framing → respol-tables-figures → respol-writing-style → respol-submission → respol-review-process → respol-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`respol-workflow`](skills/respol-workflow/SKILL.md) | Sorts the paper by type (patent study, policy evaluation, survey, case study, mixed methods), finds what is holding it back, and names the next skill |
| 2 | [`respol-topic-selection`](skills/respol-topic-selection/SKILL.md) | Tests whether the question belongs to innovation studies or would be returned as economics or strategy, and suggests a better home if so |
| 3 | [`respol-theory-development`](skills/respol-theory-development/SKILL.md) | Builds the innovation mechanism (cause, process, outcome, institutional conditions) and links firm or patent findings to systems and policy |
| 4 | [`respol-literature-positioning`](skills/respol-literature-positioning/SKILL.md) | Ties the paper to the core debates in innovation studies and finds a gap in understanding, not just a country or sector without data |
| 5 | [`respol-methods`](skills/respol-methods/SKILL.md) | Chooses and defends the method (patent or publication data, causal policy evaluation, survey, case study, mixed) and says what each indicator measures |
| 6 | [`respol-data-analysis`](skills/respol-data-analysis/SKILL.md) | Builds patent and citation variables, runs count models or qualitative coding, retests with other innovation measures, and documents every step |
| 7 | [`respol-contribution-framing`](skills/respol-contribution-framing/SKILL.md) | Turns the result into an advance for innovation studies and draws one specific policy or management consequence from the mechanism |
| 8 | [`respol-tables-figures`](skills/respol-tables-figures/SKILL.md) | Builds regression tables, patent maps, event-study plots or case evidence tables that economists, managers and policy readers can follow without the text |
| 9 | [`respol-writing-style`](skills/respol-writing-style/SKILL.md) | Edits the introduction and abstract: the innovation puzzle first, finding and contribution within two pages, each field's jargon explained |
| 10 | [`respol-submission`](skills/respol-submission/SKILL.md) | Final check before upload: article type, length, anonymity, highlights file, data statement, and conflicts with the editor you choose |
| 11 | [`respol-review-process`](skills/respol-review-process/SKILL.md) | Explains double-blind review, out-of-scope rejection and the shared editorship; helps you weigh a Research Note and read the decision |
| 12 | [`respol-rebuttal`](skills/respol-rebuttal/SKILL.md) | Sorts referee comments into must-fix, framing and optional, drafts the replies, and protects the contribution to innovation studies |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.sciencedirect.com/journal/research-policy
- https://www.elsevier.com/journals/research-policy/0048-7333/guide-for-authors

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
