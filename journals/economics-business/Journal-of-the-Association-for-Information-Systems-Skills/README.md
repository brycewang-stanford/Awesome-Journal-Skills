# Journal of the Association for Information Systems Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of the Association for Information Systems Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jais-102a54)](https://aisel.aisnet.org/jais/)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://aisel.aisnet.org/jais/)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing, submitting and revising a paper for the **Journal of the Association for Information Systems (JAIS)**, the flagship journal of the Association for Information Systems (AIS). JAIS takes behavioral, economic, design-science, qualitative and critical work. Whatever the method, the paper has to move information systems theory forward, and the technology has to do real work in the argument. The journal sorts manuscripts into seven categories. One of them, Theory, takes original theory on its own terms, which is the clearest difference from the nearest journals. Picking the right category is the first decision, and the pack starts there.

**Official basis checked 2026-12-28** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Topic | At JAIS |
|---|---------|
| The first test | Replace the technology in your paper with something that is not technology. If the conclusion still holds, the technology is only the setting, and this is not a JAIS topic |
| Seven categories | Research Articles (empirical, modeling or design work), Theory (a new construct or framework, or an integration of theories), Literature Reviews, Research Perspectives (questioning how the field works), Foundational Research on Novel Digital Phenomena (something nobody has studied yet), Policy and Impact, and Editorials (usually invited). You name the category in the cover letter; the submission system has no field for it. It decides who reads the paper and by what standard |
| Two exclusions that catch people | Research Articles that mainly develop and test constructs are not considered; a new construct may fit Theory. Literature Reviews that only summarize or map a field are not considered, nor are meta-analyses; a review has to open new research directions or develop theory |
| How much theory | More robustness checks do not repair a thin theoretical contribution. A theory borrowed from economics or psychology should come back changed by the information systems setting |
| Evidence, by tradition | Surveys and structural equation models: reliability, validity, common-method bias, and the full correlation or covariance matrix with descriptive statistics in an appendix. Economics of IS: a named source of outside variation, such as a platform rule change or a staggered system rollout. Design science: an evaluation against credible baselines, and design principles others can reuse. Qualitative work: a visible path from raw material to constructs |
| Length | Research Articles, Theory, Literature Reviews and Foundational Research over 15,000 words are very likely to get extra scrutiny and may be returned to be shortened. Research Perspectives run to about 10,000 words, Editorials 6,000 to 8,000, Policy and Impact 5,000 to 7,000 (talk to that section's Senior Editor first). Anything over 65 pages, everything included, is not sent for review |
| Cover letter | Required. It gives the category, the word count with references and appendices, two or three proposed Senior Editors, every Senior Editor with a conflict of interest, closely related research, and any earlier JAIS submissions. It must not suggest reviewers. A generative-AI transparency page goes with every new and revised submission |
| Review | Double-blind, run by a Senior Editor. A rejected paper cannot be submitted again; only papers invited to revise may return |
| Other rules | At least one author must be an AIS member. References follow APA 7th edition. Editors and reviewers may ask for the data. The official pages state no abstract limit or keyword count, and mention no publication charge |
| Nearest journals | An IT artifact with lighter theory: MIS Quarterly. A hard causal result with thin theory: Information Systems Research. Applied systems or economic modeling: JMIS. Not really about information systems: Management Science |
| What gets turned away | An industry report or machine-learning benchmark with no theory; an old construct under a new name; "theory X applied to setting Y"; "nobody has studied this" with no debate that the paper joins |

Rules checked 2026-12-28; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The advice on what a paper must show, the comparisons between journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-the-Association-for-Information-Systems-Skills
/plugin install jais-skills
```

Manual use: start with [`skills/jais-workflow/SKILL.md`](skills/jais-workflow/SKILL.md).

## Default Workflow

```text
jais-workflow → jais-topic-selection → jais-theory-development → jais-literature-positioning → jais-methods → jais-data-analysis → jais-contribution-framing → jais-tables-figures → jais-writing-style → jais-submission → jais-review-process → jais-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jais-workflow`](skills/jais-workflow/SKILL.md) | Settles which of the seven categories the paper belongs to, finds what is holding it back, and names the next skill |
| 2 | [`jais-topic-selection`](skills/jais-topic-selection/SKILL.md) | Tests whether the technology carries the argument, picks the category and unit of analysis, and answers "why not MIS Quarterly or ISR?" |
| 3 | [`jais-theory-development`](skills/jais-theory-development/SKILL.md) | Builds the theory in the form the category needs: a new construct, a behavioral or economic mechanism, a design theory, or a first account of a new phenomenon, with its limits |
| 4 | [`jais-literature-positioning`](skills/jais-literature-positioning/SKILL.md) | Finds the information systems debate the paper joins and shows how the setting changes a borrowed theory; for a review, sets the inclusion rules |
| 5 | [`jais-methods`](skills/jais-methods/SKILL.md) | Chooses and defends the design: survey or experiment, causal identification, building and evaluating an artifact, qualitative study, or review protocol |
| 6 | [`jais-data-analysis`](skills/jais-data-analysis/SKILL.md) | Runs and reports the analysis by the standards of its tradition, and prepares the matrix, descriptives and anonymized data JAIS can ask for |
| 7 | [`jais-contribution-framing`](skills/jais-contribution-framing/SKILL.md) | Puts what the field now knows into one sentence, checks it against the category, and makes it readable to someone from another IS tradition |
| 8 | [`jais-tables-figures`](skills/jais-tables-figures/SKILL.md) | Builds tables, the theory figure and the matrix appendix so the body can be read without links or multimedia |
| 9 | [`jais-writing-style`](skills/jais-writing-style/SKILL.md) | Edits the abstract, introduction and theory sections: contribution within two pages, constructs defined at first use, APA 7th references |
| 10 | [`jais-submission`](skills/jais-submission/SKILL.md) | Final check before upload: category and length, anonymity, every item in the cover letter, the AI transparency page, the matrix appendix |
| 11 | [`jais-review-process`](skills/jais-review-process/SKILL.md) | Explains how a Senior Editor runs the review and how standards differ by category, and helps you read the decision letter |
| 12 | [`jais-rebuttal`](skills/jais-rebuttal/SKILL.md) | Revises first and replies second: orders the work by the Senior Editor's letter, answers theory concerns with theory, and keeps length and anonymity in check |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://aisel.aisnet.org/jais/
- https://aisel.aisnet.org/jais/policies.html

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
