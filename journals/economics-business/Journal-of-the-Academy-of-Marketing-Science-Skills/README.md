# Journal of the Academy of Marketing Science Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of the Academy of Marketing Science Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jams-102a54)](https://link.springer.com/journal/11747)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://link.springer.com/journal/11747)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for manuscripts targeted at **Journal of the Academy of Marketing Science (JAMS)**. JAMS is the journal of the Academy of Marketing Science (AMS), published by Springer. It covers a wide field: marketing strategy, business-to-business marketing, services, retailing and channels, sales forces, branding, innovation, the marketing–finance interface and consumer behavior. A typical paper sets up a conceptual framework with mediators and boundary conditions, tests it with sound measurement or identification, and ends by telling a manager what to do.

**Official basis re-verified 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | At JAMS |
|----------|---------|
| The stated criterion | Contribution to "the science and/or practice of marketing". The minimum: a substantive marketing issue, fundamentally new insights, a basis in the literature, conceptual rigor and, for empirical work, methodological rigor. So a paper need not contribute to both theory and practice; this pack advises writing out both, because it makes the stronger case |
| How far theory must go | Far enough to draw: through what does X affect Y, and when does the effect grow, shrink or reverse? A main effect alone is too thin, and so is "prior work finds X affects Y, hence H1" |
| Surveys | Measurement comes before paths: reliability, convergent validity, discriminant validity, preferably with HTMT. Design against common method bias; Harman's single-factor test is not enough. Good fit is not causality |
| Secondary data | Firms choose their prices, advertising and market entry. Say what identifies the effect; a lagged regressor does not |
| Experiments | Show the mechanism as well as the effect, and size the sample for the interaction |
| Reporting | Convert coefficients into sales, share, customer lifetime value, margin or retention. "Managers should pay attention to X" says nothing |
| Journal of Marketing | For large strategic questions that win on managerial impact |
| Journal of Marketing Research | When the advance is the measurement or the identification itself |
| Marketing Science | When an analytical model, an equilibrium or an estimation method leads |
| Journal of Consumer Research | For consumer psychology or consumer culture that stops short of a marketing decision |
| What it turns away | A known relationship tested again in another country, industry or platform; a question that matters to one firm; a method looking for a use; clean data that would change no marketing decision |
| Review | Double-blind, at least two reviewers. Remove author details from the text and all files, and phrase self-citations neutrally. Names, affiliations, acknowledgements, funding and declarations go on a separate title page. If the paper was reviewed elsewhere, give its history under "Author Comments" |
| Format | Abstract of at most 150 words; 4–6 keywords; APA references. No page or word limit, only a length "reasonable for the contribution offered". 12-point, double-spaced, footnotes and no endnotes |
| Statements | A data availability statement is required. If there is no conflict of interest, a line saying so also goes immediately before the references, worded so that it does not identify you. Papers without the relevant declarations are returned |
| Cost | The Instructions mention no submission fee, and the subscription route is free. Optional open access: GBP 3,090, USD 4,990 or EUR 3,990 plus tax |

Rules were checked on 2026-12-27; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The publisher's pages were down that day, so the format rules come from the newest Instructions for Authors we could find (2023) and the open-access price from search results; compare them with the live page before submitting. The advice on evidence, the comparisons between journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-the-Academy-of-Marketing-Science-Skills
/plugin install jams-skills
```

Manual use: start with [`skills/jams-workflow/SKILL.md`](skills/jams-workflow/SKILL.md).

## Default Workflow

```text
jams-workflow → jams-topic-selection → jams-theory-development → jams-literature-positioning → jams-methods → jams-data-analysis → jams-contribution-framing → jams-tables-figures → jams-writing-style → jams-submission → jams-review-process → jams-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jams-workflow`](skills/jams-workflow/SKILL.md) | Sorts the paper into survey, secondary data, experiment, meta-analysis or conceptual work, finds where it is stuck, and names the next skill |
| 2 | [`jams-topic-selection`](skills/jams-topic-selection/SKILL.md) | Asks whether the topic is broad enough, has theory in it and would change a marketing decision, and separates JAMS from four neighboring marketing journals |
| 3 | [`jams-theory-development`](skills/jams-theory-development/SKILL.md) | Builds the conceptual framework: defined constructs, a mediating mechanism, boundary conditions, and a reason for every hypothesis |
| 4 | [`jams-literature-positioning`](skills/jams-literature-positioning/SKILL.md) | Finds the marketing literature the paper belongs to, states its theoretical, empirical and managerial gaps, and answers "this is only a new context" in advance |
| 5 | [`jams-methods`](skills/jams-methods/SKILL.md) | Checks that the design can carry the claim: construct validity and common method bias, identification, manipulation checks, coding reliability in meta-analysis |
| 6 | [`jams-data-analysis`](skills/jams-data-analysis/SKILL.md) | Chooses the estimator (SEM, PLS, multilevel, econometric or meta-analytic), reports effect sizes, and converts them into managerial quantities |
| 7 | [`jams-contribution-framing`](skills/jams-contribution-framing/SKILL.md) | Writes one sentence for theory and one for practice: what understanding changes, which manager decides differently, and up to what condition |
| 8 | [`jams-tables-figures`](skills/jams-tables-figures/SKILL.md) | Conceptual model figure, measurement and structural tables, simple-slopes plot, and one exhibit that turns estimates into sales or margin |
| 9 | [`jams-writing-style`](skills/jams-writing-style/SKILL.md) | Opens abstract, introduction and discussion on the marketing problem, states both contributions, and ties implications to a decision |
| 10 | [`jams-submission`](skills/jams-submission/SKILL.md) | Last check: anonymous manuscript and title page, 150-word abstract, APA style, data availability statement, and the conflict-of-interest line in both places |
| 11 | [`jams-review-process`](skills/jams-review-process/SKILL.md) | Explains how JAMS reviews and what the area editor does, and helps you tell decisive comments in the letter from secondary ones |
| 12 | [`jams-rebuttal`](skills/jams-rebuttal/SKILL.md) | Puts the editor's decisive concerns first, strengthens both contributions, and drafts an anonymous point-by-point response |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://link.springer.com/journal/11747
- https://www.springer.com/journal/11747/submission-guidelines

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
