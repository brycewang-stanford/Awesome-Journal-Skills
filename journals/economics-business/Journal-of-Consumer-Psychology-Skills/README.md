# Journal of Consumer Psychology Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Consumer Psychology Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jcp-102a54)](https://myscp.onlinelibrary.wiley.com/journal/15327663)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://myscp.onlinelibrary.wiley.com/journal/15327663)

English | [简体中文](README.zh-CN.md)

These twelve agent skills help you prepare a manuscript for the **Journal of Consumer Psychology (JCP)**, the journal of the Society for Consumer Psychology, published by Wiley. Most JCP papers report laboratory or field experiments, and their subject is what happens in the consumer's mind. Showing that X changes what people buy is seldom enough for a full article. The paper also has to name the mental state that X changes and show that this state drives the choice.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| What to know | JCP in practice |
|--------------|-----------------|
| Topics | How consumers judge, decide, form attitudes, process information, feel and stay motivated, and how groups and cultures differ. Experiments dominate; surveys, correlational work and other methods are welcome when they add to the psychology |
| The contribution | A psychological process. "X affects Y" leaves a Research Article exposed; "X affects Y because it changes mental state M, so the effect disappears under condition C" gives it a case |
| Evidence | Several experiments with separate jobs: the effect exists, the process carries it, the moderator the theory predicts switches it off, and it survives new stimuli and samples. Measuring the mediator is the minimum. Manipulating it, or blocking the process, is much stronger |
| Experimental hygiene | Checks that the manipulation moved the intended construct and nothing else, a sample size set in advance, exclusion rules written beforehand, and Ns before and after exclusions. Preregistration is optional |
| Four manuscript types | Research Article and Conceptual Review: at most 50 double-spaced pages, counting abstract, references, tables and figures. Research Report: under 4,000 words, not counting abstract, title page, references, tables and figures. Research Dialogue: by invitation. No Registered Report is listed |
| The lower bar for Reports | A Research Report can rest on a new and well-supported finding with only a preliminary explanation. Inconclusive process evidence is not by itself a reason to reject it, unless another explanation is obvious and more compelling |
| What gets turned away | An old effect repeated in a new product category; a general psychology result with a thin consumer setting; a paper about what firms should do that never says what consumers think or feel |
| Review | Double blind, typically with at least two reviewers. The manuscript must not say where the data were collected |
| After a rejection | A rejected manuscript is not considered again, even revised. A successor needs an editor's invitation, new studies, a new conceptualization and a new write-up, and its cover letter must give the old manuscript number |
| Submission files | Empirical papers need a Methodological Details Appendix with every item, scenario and stimulus. The abstract is limited to 175 words. The style is APA; the author guidelines still name the 6th edition |
| Data | Commit at first submission to share data on request. A revision must link to data stored online that the editor and associate editor can open |
| Timing | Papers and revisions uploaded January 1–31, 2027 are not assigned or reviewed until February 1, 2027 |
| Cost | The pages read mention no submission fee. Open access is optional: $3,940 USD / £2,630 GBP / €3,320 EUR |

The nearest journals, and where the line falls:

| If the paper mainly offers… | Consider |
|-----------------------------|----------|
| the meaning or culture of consumption, or a broad theory of consumption | Journal of Consumer Research. It runs experiments too, but it also has an interpretive tradition that JCP lacks |
| a new measure, method or model | Journal of Marketing Research or Marketing Science |
| a firm's marketing strategy or decision | Journal of Marketing |
| a general psychological effect with little at stake for consumers | Psychological Science or another psychology journal |

Manuscript types, review, files, timing and cost come from official pages. Some of these were readable only in a March 2024 archive, so check the live guidelines before you submit. The rows on contribution, evidence, hygiene and rejections, and the comparison of journals, are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Consumer-Psychology-Skills
/plugin install jcp-skills
```

Manual use: start with [`skills/jcp-workflow/SKILL.md`](skills/jcp-workflow/SKILL.md).

## Default Workflow

```text
jcp-workflow → jcp-topic-selection → jcp-theory-development → jcp-literature-positioning → jcp-methods → jcp-data-analysis → jcp-contribution-framing → jcp-tables-figures → jcp-writing-style → jcp-submission → jcp-review-process → jcp-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jcp-workflow`](skills/jcp-workflow/SKILL.md) | Finds the step that is holding the manuscript back and names the skill to use next |
| 2 | [`jcp-topic-selection`](skills/jcp-topic-selection/SKILL.md) | Tests whether the contribution is a process in the consumer's mind, chooses between JCP and its neighbours, and picks the manuscript type |
| 3 | [`jcp-theory-development`](skills/jcp-theory-development/SKILL.md) | Names the mediator, derives a moderator that should switch the effect off, and sets up a test against the rival explanation |
| 4 | [`jcp-literature-positioning`](skills/jcp-literature-positioning/SKILL.md) | States what the field believes the process is, what the paper changes, and why it is not a JCR, JMR or Psychological Science paper |
| 5 | [`jcp-methods`](skills/jcp-methods/SKILL.md) | Plans the set of experiments: manipulations and checks, confounds, sample size, preregistration, and one link of the process per study |
| 6 | [`jcp-data-analysis`](skills/jcp-data-analysis/SKILL.md) | Analyses the effect, mediation, moderation and moderated mediation, with effect sizes, intervals and every condition reported |
| 7 | [`jcp-contribution-framing`](skills/jcp-contribution-framing/SKILL.md) | Writes the contribution as "X affects Y because it changes M" and keeps the claim within what the studies show |
| 8 | [`jcp-tables-figures`](skills/jcp-tables-figures/SKILL.md) | Builds condition-means tables, mediation path figures and interaction plots with simple effects, in APA format |
| 9 | [`jcp-writing-style`](skills/jcp-writing-style/SKILL.md) | Opens the introduction on the mental process and fits the abstract into 175 words and a Report under 4,000 |
| 10 | [`jcp-submission`](skills/jcp-submission/SKILL.md) | Checks manuscript type and length, blinding, the Methodological Details Appendix, data commitments and the Research Exchange upload |
| 11 | [`jcp-review-process`](skills/jcp-review-process/SKILL.md) | Explains screening and review, reads the decision letter, and judges whether the revision needs new studies |
| 12 | [`jcp-rebuttal`](skills/jcp-rebuttal/SKILL.md) | Plans the response to an R&R around new experiments that establish the process, and reports their results in the letter |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://myscp.onlinelibrary.wiley.com/journal/15327663
- https://myscp.onlinelibrary.wiley.com/hub/journal/15327663/forauthors.html
- https://myscp.org/journals/jcp/

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
