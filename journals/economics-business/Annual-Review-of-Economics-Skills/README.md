# Annual Review of Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Annual Review of Economics Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-arecon-102a54)](https://www.annualreviews.org/journal/economics)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.annualreviews.org/journal/economics)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing a review for the **Annual Review of Economics (AREcon)**. AREcon is an annual volume of review articles from Annual Reviews, a nonprofit publisher; it began in 2009. The Editorial Committee chooses the topics and invites the authors. It does not consider finished articles that nobody agreed to in advance, but you may propose a topic by email. The readers are economists in general, so an article has to work for someone who has never read the literature it covers.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | What holds at AREcon |
|----------|----------------------|
| What does it print? | Reviews only, with no new estimates of the author's own. An article says what economists know about a question, what they still dispute, and what should be studied next |
| How do you get in? | Mostly by invitation. You may also propose a topic: one email, no attachments, the journal's name in the subject line, and in the body a title, the authors, links to their CVs, an abstract of about 150 words and a few sentences on why the topic needs a review. The committee meets once a year, so an answer can take nearly a year |
| How long does it take? | A manuscript is generally due 9 to 12 months after the meeting and appears about 10 months after that. A proposal accepted in 2027 usually appears in the 2029 volume |
| Which topics fit? | Settled enough to have real debates, of interest outside the subfield, and without a recent article that already guides newcomers in. A topic that is only now taking off may be out of date by the time the volume appears |
| What matters most? | One structure that holds the article together: a taxonomy, a simple common model, or a chain of questions. An economist from another field should be able to repeat it after one reading and know where a new paper belongs |
| What is the evidence bar? | Studies are weighed by how credible the identification is and by whether they estimate the same thing, not by counting signs. If an early staggered difference-in-differences paper ignored heterogeneous effects, the review says so when it quotes the number. Unpublished work is avoided where possible and labelled when used |
| Who reads it? | One or more committee members and/or an external reviewer, for accuracy, rigor and balance. The official pages do not say whether the review is blind. Co-editors: Philippe Aghion, Timothy Besley and Hélène Rey |
| Format | Abstract up to 150 words, up to 6 keywords, name-and-year references. The invitation letter sets the length; there is no public figure. Ten recent articles in Volume 18 (2026) ran 22 to 33 typeset pages |
| AI | AI should not write the outline or the first draft. It may check completeness and improve readability, and any use is acknowledged. Every submission goes through an AI-text detector. Use this pack to plan, check and revise text you wrote yourself, and acknowledge it |
| Costs | No author fees. A volume is opened only if enough institutions subscribe (Subscribe to Open) |
| How do the neighbors differ? | A Journal of Economic Literature survey is deeper and longer. Journal of Economic Perspectives is shorter, non-technical and written for a wider public. A Handbook chapter aims to be exhaustive. A topic only its own subfield follows suits that field's journals, and new estimates belong in a research journal |
| What gets turned away? | A full manuscript nobody asked for; a paper-by-paper list with no structure; a retrospective of the author's own work; notation that an outsider cannot get through |

Process and format were checked on 2026-12-27; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The comparisons with other outlets, and the account of what gets turned away beyond uninvited manuscripts, are this pack's judgment, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Annual-Review-of-Economics-Skills
/plugin install annual-review-of-economics-skills
```

Manual use: start with [`skills/arecon-workflow/SKILL.md`](skills/arecon-workflow/SKILL.md).

## Default Workflow

```text
arecon-workflow → arecon-topic-selection → arecon-proposal-framing → arecon-literature-synthesis → arecon-organizing-framework → arecon-evidence-standards → arecon-tables-figures → arecon-writing-style → arecon-editor-strategy → arecon-submission → arecon-review-process → arecon-revision
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`arecon-workflow`](skills/arecon-workflow/SKILL.md) | Finds out how far the review has got and what is blocking it, then names the next skill |
| 2 | [`arecon-topic-selection`](skills/arecon-topic-selection/SKILL.md) | Judges whether a literature is mature, important and short of a good guide, and turns the topic into a question about the field |
| 3 | [`arecon-proposal-framing`](skills/arecon-proposal-framing/SKILL.md) | Prepares the proposal email to the committee, or fixes the angle once you are invited |
| 4 | [`arecon-literature-synthesis`](skills/arecon-literature-synthesis/SKILL.md) | Runs the search: follows citations both ways, sweeps by keyword and JEL code until nothing important is new, and records each study in an evidence matrix |
| 5 | [`arecon-organizing-framework`](skills/arecon-organizing-framework/SKILL.md) | Builds the structure of the review, uses it to explain why studies disagree, and turns its empty cells into open questions |
| 6 | [`arecon-evidence-standards`](skills/arecon-evidence-standards/SKILL.md) | Rates how much weight each reviewed study can carry, and checks fairness to rival views and the share of self-citation |
| 7 | [`arecon-tables-figures`](skills/arecon-tables-figures/SKILL.md) | Designs who-found-what tables and the figure of the framework; no regression tables of the author's own |
| 8 | [`arecon-writing-style`](skills/arecon-writing-style/SKILL.md) | Revises for economists outside the subfield: intuition before notation, conclusions early, a close that names specific open questions |
| 9 | [`arecon-editor-strategy`](skills/arecon-editor-strategy/SKILL.md) | Plans how to settle scope with the committee and the production editor, and what reviewers ask of a review |
| 10 | [`arecon-submission`](skills/arecon-submission/SKILL.md) | Checks the draft before delivery: 150-word abstract, assigned length, AI rule, reference style, figure permissions |
| 11 | [`arecon-review-process`](skills/arecon-review-process/SKILL.md) | Explains who reads the delivered draft, what they judge, and how the annual volume sets the calendar |
| 12 | [`arecon-revision`](skills/arecon-revision/SKILL.md) | Handles comments on gaps, balance, structure and readability, and drafts the reply |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.annualreviews.org/journal/economics
- https://www.annualreviews.org/page/authors/general-information

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
