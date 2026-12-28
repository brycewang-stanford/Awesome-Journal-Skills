# Entrepreneurship Theory and Practice Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Entrepreneurship Theory and Practice Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-etp-102a54)](https://journals.sagepub.com/home/etp)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://journals.sagepub.com/home/etp)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for submitting to **Entrepreneurship Theory and Practice (ETP)**, a bimonthly entrepreneurship journal published by SAGE. It takes quantitative, qualitative and conceptual papers, and short Research Briefs. The author guidelines ask for work that develops, tests or extends entrepreneurship theory. In this pack's reading, that means the mechanism must belong to starting and running new ventures. A sample of startups is not enough if the argument is about firms, or financing, in general.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | What holds at ETP |
|----------|-------------------|
| What does it print? | Research on opportunities, venture creation, founder teams, entrepreneurial finance, ecosystems and family business. Family business is an old strength of the journal, and a paper on it has to deal with socioemotional wealth (SEW) theory |
| How entrepreneurial must the theory be? | Replace "founder" with "manager" and "new venture" with "established firm". If the research question still makes sense, it is not yet about entrepreneurship |
| Are practical implications required? | Not by the guidelines. The pack advises them, provided they follow from the mechanism and say what a founder, an investor or a family successor should do differently. A stock paragraph is worse than none |
| What is the evidence bar? | No preferred method. Expect the field's standing questions: who chooses to found a venture (selection), whether failed ventures are in the sample (survivorship), whether the timing supports a claim about cause or process, and whether constructs such as effectuation or SEW are measured well |
| How is it reviewed? | Double-anonymized. The journal picks the reviewers and takes no suggestions from authors; a Revise or Accept needs two independent reviews. The guidelines say fewer than 10% of submissions are accepted (archived page, June 2025) |
| Length and format | Original Articles usually up to 40 double-spaced pages, tables and references included, 12-point Times New Roman. Abstract of 100 words, or the paper is not considered. 2 to 5 keywords. APA references. For Research Briefs the page gives two figures: 20 pages plus tables and references, and 25 pages |
| Declarations | Ethics, consent, conflicts, funding and data availability go on the title page. Write "Not applicable" where one does not apply; do not delete the heading. The submitting author needs an ORCID |
| More than one paper from the same data? | The cover letter lists all earlier and ongoing work from the dataset, with a table comparing questions, theory, variables and samples |
| Costs | Free to submit and to publish. Only optional open access (Sage Choice) costs money; no ETP amount was found |
| Who edits it? | SAGE's board page still lists Johan Wiklund (Syracuse University), but he said farewell in the July 2026 issue and no successor was found. Check the page before naming anyone in a cover letter |
| How do the neighbors differ? | Journal of Business Venturing accepts a wider range of methods and narrative styles and is more multidisciplinary. Strategic Entrepreneurship Journal is about the strategy and competitive advantage of entrepreneurial firms. If entrepreneurship is only the setting for general management theory, send it to Academy of Management Journal; if the subject is innovation systems, R&D or policy, to Research Policy |
| What gets turned away? | A strategy or finance paper with a startup sample; a contribution that rests on "little research has examined"; a claim about venture processes from one cross-sectional survey; a file that reveals its authors |

Review rules, format, fees and the editor were checked on 2026-12-27; the full guidelines were read in an archived copy from June 2025. Sources are in [`resources/official-source-map.md`](resources/official-source-map.md). What reviewers press on, what gets turned away and how the neighbors differ are this pack's judgment, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Entrepreneurship-Theory-and-Practice-Skills
/plugin install entrepreneurship-theory-and-practice-skills
```

Manual use: start with [`skills/etp-workflow/SKILL.md`](skills/etp-workflow/SKILL.md).

## Default Workflow

```text
etp-workflow → etp-topic-selection → etp-theory-development → etp-literature-positioning → etp-methods → etp-data-analysis → etp-contribution-framing → etp-tables-figures → etp-writing-style → etp-submission → etp-review-process → etp-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`etp-workflow`](skills/etp-workflow/SKILL.md) | Finds the current bottleneck (theory, design, analysis or writing) and names the next skill |
| 2 | [`etp-topic-selection`](skills/etp-topic-selection/SKILL.md) | Tests whether the question is truly about entrepreneurship and whether ETP, JBV, SEJ or AMJ is the right home |
| 3 | [`etp-theory-development`](skills/etp-theory-development/SKILL.md) | Builds a venture-specific mechanism and its limits from opportunity, effectuation, bricolage, founder identity, SEW or institutional theory |
| 4 | [`etp-literature-positioning`](skills/etp-literature-positioning/SKILL.md) | Picks the entrepreneurship debate the paper joins and states whether it extends, qualifies, reconciles or overturns a belief |
| 5 | [`etp-methods`](skills/etp-methods/SKILL.md) | Matches the design to the question and deals with who founds, who survives and whether the process can be observed |
| 6 | [`etp-data-analysis`](skills/etp-data-analysis/SKILL.md) | Plans and defends the analysis: event history, structural equation models, endogeneity, or qualitative coding |
| 7 | [`etp-contribution-framing`](skills/etp-contribution-framing/SKILL.md) | Writes the contribution as two linked sentences: what changes in theory, and who should act differently |
| 8 | [`etp-tables-figures`](skills/etp-tables-figures/SKILL.md) | Designs APA tables and the mechanism figure; for inductive papers, a Gioia data structure and a process model |
| 9 | [`etp-writing-style`](skills/etp-writing-style/SKILL.md) | Revises the introduction, abstract and discussion so that the venture is visible and the 100 words go to the contribution |
| 10 | [`etp-submission`](skills/etp-submission/SKILL.md) | Checks the files before upload: pages, anonymity, APA, article type, declarations, dataset disclosure |
| 11 | [`etp-review-process`](skills/etp-review-process/SKILL.md) | Explains desk review, double-anonymized review and revision, and helps judge whether an R&R is worth full effort |
| 12 | [`etp-rebuttal`](skills/etp-rebuttal/SKILL.md) | Plans the revision and the point-by-point reply, starting with the editor's main concerns |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://journals.sagepub.com/home/etp
- https://journals.sagepub.com/author-instructions/ETP

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
