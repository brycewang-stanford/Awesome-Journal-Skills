# INFORMS Journal on Computing Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="INFORMS Journal on Computing Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-ijoc-102a54)](https://pubsonline.informs.org/journal/ijoc)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://pubsonline.informs.org/journal/ijoc)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for a manuscript aimed at **INFORMS Journal on Computing (IJOC)**, the INFORMS journal where operations research meets computer science: algorithms, optimization, simulation, machine learning for OR problems, and software. What has to be new is the computing. A paper earns its place by solving larger instances, proving tighter bounds or finding better solutions in the same time. Solving a practical problem with an off-the-shelf solver, however important the problem, is usually a paper for somewhere else.

**Official basis checked 2026-12-27** from archived copies and search renderings of the official pages (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | What holds at IJOC |
|----------|--------------------|
| What counts as a contribution? | Take the application away. Is there still something new in the algorithm, the formulation or the computational method? If not, this is the wrong journal |
| Which instances? | Public benchmark sets wherever they exist, with the instances you lose or time out on reported too. If you generate your own, give the generator, the parameter ranges and the seeds |
| Compared with what? | The best published method and a current solver, not a textbook algorithm. Give both sides the same tuning budget, and never tune on the test instances |
| How are results shown? | Hardware, threads and time limit stated; several seeds and their spread for randomized methods; performance profiles and paired nonparametric tests in place of "ours is fastest" |
| What theory is expected? | Exact methods: proofs that cuts or columns are valid and that the algorithm stops. Heuristics: pseudocode. Learned policies: a way to guarantee feasible solutions |
| What gets turned away? | An application solved with CPLEX or the like; "faster" without saying on which instances and against whom; an area chosen for the application when the method belongs to another |
| Code and data | If computational experiments are the main contribution, releasing the software with instructions to reproduce the results is a condition of final acceptance. It is kept in the journal's GitHub organization. Simulated data may stand in for proprietary data, and papers that are mainly theorems are probably exempt |
| Choosing an area | You pick one technical area and its editor screens the paper first. A 2025 editor's note says about 40% are rejected at that point. The area page (snapshot of 4 March 2026) lists nine areas, while the guidelines still say ten; go by what ScholarOne shows |
| Blinding | 待核实. The journal's ethics page announces double-anonymous review from 1 January 2026; the submission guidelines (snapshot of 26 February 2026) still say single-blind. Prepare an anonymized main file and a separate title page |
| Review | The guidelines say reports come back within two months on average. Authors are not told who the associate editor is. A rejected paper may not come back without written permission |
| Length and format | At most 25 pages, counting abstract, references, tables and figures, plus up to 10 pages of appendices. Single column, 1.5 spacing, 12-point, no footnotes; the LaTeX template is strongly preferred. Abstract up to 300 words, with no formulas |
| Cover letter | Required. Say why IJOC and why this area, and disclose any earlier conference version |
| Costs | Subscription publication is free of charge; the INFORMS Open Option is US$3,150. The submission page mentions no submission fee |

The nearest outlets, sorted by where the news is:

| What is new in the paper | Where it fits better |
|--------------------------|----------------------|
| The OR model or its theory | Operations Research |
| A general result about management, with computing as the means | Management Science |
| An operations problem in manufacturing or services | Manufacturing & Service Operations Management |
| Computation and software for mathematical programming only | Mathematical Programming Computation |
| Optimization theory | INFORMS Journal on Optimization |
| Computer systems or machine-learning theory with no OR problem | ACM or IEEE journals and conferences |

The rows from "Code and data" down come from official pages, read as archive copies or search renderings; see [`resources/official-source-map.md`](resources/official-source-map.md). The rows above them and the comparison with other outlets are mainly this pack's reading.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/INFORMS-Journal-on-Computing-Skills
/plugin install informs-journal-on-computing-skills
```

Manual use: start with [`skills/ijoc-workflow/SKILL.md`](skills/ijoc-workflow/SKILL.md).

## Default Workflow

```text
ijoc-workflow → ijoc-topic-selection → ijoc-theory-development → ijoc-literature-positioning → ijoc-methods → ijoc-data-analysis → ijoc-contribution-framing → ijoc-tables-figures → ijoc-writing-style → ijoc-submission → ijoc-review-process → ijoc-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`ijoc-workflow`](skills/ijoc-workflow/SKILL.md) | Finds the step your draft is stuck on and names the skill to open next |
| 2 | [`ijoc-topic-selection`](skills/ijoc-topic-selection/SKILL.md) | Decides whether the news is in the computing or in the application, and picks the technical area to submit under |
| 3 | [`ijoc-theory-development`](skills/ijoc-theory-development/SKILL.md) | Makes the model and algorithm rigorous: validity, complexity, termination, or the properties of a simulation estimator |
| 4 | [`ijoc-literature-positioning`](skills/ijoc-literature-positioning/SKILL.md) | Places the paper in both the OR and the computing literature, and names the method it has to beat |
| 5 | [`ijoc-methods`](skills/ijoc-methods/SKILL.md) | Fixes instances, competitors, tuning budget, time limits and statistical tests before the large runs start |
| 6 | [`ijoc-data-analysis`](skills/ijoc-data-analysis/SKILL.md) | Reports multiple seeds, performance profiles and scaling, and lays out the GitHub repository on the journal's template |
| 7 | [`ijoc-contribution-framing`](skills/ijoc-contribution-framing/SKILL.md) | States in one sentence which method is better than which, on which instances, and by how much |
| 8 | [`ijoc-tables-figures`](skills/ijoc-tables-figures/SKILL.md) | Replaces long lists of run times with performance profiles, log-scale scaling plots and distributions across seeds |
| 9 | [`ijoc-writing-style`](skills/ijoc-writing-style/SKILL.md) | Writes the 300-word, formula-free abstract and an introduction that shows the advance to OR and computing readers on page one |
| 10 | [`ijoc-submission`](skills/ijoc-submission/SKILL.md) | Last check before upload: 25-page limit, LaTeX template, area, blinding, cover letter, code repository |
| 11 | [`ijoc-review-process`](skills/ijoc-review-process/SKILL.md) | Explains the area editor's screen, the unnamed associate editor and refereeing, and when another journal is the better move |
| 12 | [`ijoc-rebuttal`](skills/ijoc-rebuttal/SKILL.md) | Answers referees with new runs, not with argument, and updates the paper and the repository together |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — five Crossref-checked IJOC papers with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://pubsonline.informs.org/journal/ijoc
- https://pubsonline.informs.org/page/ijoc/submission-guidelines
- https://informsjoc.github.io/ (IJOC software and data repositories)

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
