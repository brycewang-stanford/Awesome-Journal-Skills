# Financial Management Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Financial Management Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-fm-102a54)](https://onlinelibrary.wiley.com/journal/1755053x)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://onlinelibrary.wiley.com/journal/1755053x)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for submitting to **Financial Management (FM)**, the quarterly of the Financial Management Association (FMA), published by Wiley. FM is a general applied-finance journal: corporate finance, investments, banking and market institutions all belong. Its editors say they want a finance journal whose articles people actually read. Sound evidence is therefore not enough. A paper also has to say what a manager, an investor or a regulator would do differently because of it.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | What holds at FM |
|----------|------------------|
| What does it print? | Corporate finance, investments, market institutions and applied financial decisions. Samples from outside the United States are welcome when the mechanism is general |
| How does it judge? | The editors name five criteria: originality, rigor, timeliness, practical relevance and quality. A new idea that starts a debate counts for more than an exhaustive set of tests |
| What is the evidence bar? | Identification has to be credible, though not at the level of JF, JFE or RFS. Firm and year fixed effects do not solve endogeneity, and a policy adopted at different dates needs more than two-way fixed effects. Say how large the effect is in money or percentage points, not only whether it is significant |
| Which robustness checks? | The editors put less weight on trivial ones. Each check should answer one named alternative explanation. Tables that vary winsorization or swap controls go to the internet appendix or come out |
| Who reviews it? | Double-anonymized, so remove your names from the manuscript. The editors aim for a median turnaround of 6 to 8 weeks; that includes desk rejections, so a paper sent to referees may take longer. Editors: Michael Goldstein (Babson College) and Kathleen Kahle (Wake Forest University) |
| Costs | Submission fee: USD 250 for FMA members; for nonmembers USD 350 (professional) or USD 290 (PhD), with a year of membership included. After a desk rejection all but USD 100 of the submission fee is refunded; the membership fee is not. Optional open access costs USD 2,990 |
| How do you submit? | First the form and the fee on the FMA site, then the upload to Wiley's Research Exchange. Do not start at Wiley. Some official pages still say ScholarOne; follow the link you get after paying |
| Format | Word or PDF. APA references, 6th edition. Tables numbered in Roman numerals, figures in Arabic, all at the end. The pages checked state no limit on length or abstract and no rule on keywords or JEL codes |
| Data and code | Encouraged after acceptance, for the Financial Management Dataverse; not required |
| How do the neighbors differ? | A result only corporate-finance specialists would follow suits Journal of Corporate Finance. A contribution that is mainly a method suits JFQA. A finding about banks that does not travel suits Journal of Banking & Finance. A result that moves the frontier belongs at JF, JFE or RFS. FM takes solid work in between that readers from every part of finance can use |
| What gets turned away? | Careful work that nobody outside a subfield would read; "we extend a known result with more controls"; a correlation called a channel; a paper that names no manager, investor or regulator whose decision would change |

Fees, editors and policies were checked on 2026-11-24 (fees again on 2026-12-27, unchanged), format and review model on 2026-12-27 and 28; Wiley's author guidelines were read in an archived copy from June 2024. Sources are in [`resources/official-source-map.md`](resources/official-source-map.md). How far identification must go, what gets turned away and how the neighbors differ are this pack's judgment, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Financial-Management-Skills
/plugin install financial-management-skills
```

Manual use: start with [`skills/finman-workflow/SKILL.md`](skills/finman-workflow/SKILL.md).

## Default Workflow

```text
finman-workflow → finman-topic-selection → finman-literature-positioning → finman-identification → finman-empirical-design → finman-robustness → finman-tables-figures → finman-internet-appendix → finman-writing-style → finman-submission → finman-referee-strategy → finman-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`finman-workflow`](skills/finman-workflow/SKILL.md) | Finds the current bottleneck (topic, identification, exhibits or writing) and names the next skill |
| 2 | [`finman-topic-selection`](skills/finman-topic-selection/SKILL.md) | Judges whether the question interests readers across finance, is timely, and changes a decision somebody makes |
| 3 | [`finman-literature-positioning`](skills/finman-literature-positioning/SKILL.md) | States the contribution against the two or three closest papers, at its true size, and explains why FM |
| 4 | [`finman-identification`](skills/finman-identification/SKILL.md) | Tests the causal or economic claim: endogenous policy choices, staggered adoption, weak instruments, evidence for a channel |
| 5 | [`finman-empirical-design`](skills/finman-empirical-design/SKILL.md) | Checks sample screens, variable definitions, data merges, panel structure and the level of clustering |
| 6 | [`finman-robustness`](skills/finman-robustness/SKILL.md) | Keeps the checks that answer a real alternative explanation and cuts or moves the rest |
| 7 | [`finman-tables-figures`](skills/finman-tables-figures/SKILL.md) | Arranges exhibits so that a reader finds the main estimate in seconds and sees how large it is |
| 8 | [`finman-internet-appendix`](skills/finman-internet-appendix/SKILL.md) | Decides what leaves the main paper and ties every appendix table to a claim in the text |
| 9 | [`finman-writing-style`](skills/finman-writing-style/SKILL.md) | Revises the abstract, introduction and prose: the finding and whose decision it affects first, method and data after |
| 10 | [`finman-submission`](skills/finman-submission/SKILL.md) | Checks the fee category, the FMA-to-Wiley route, format and anonymity before you submit |
| 11 | [`finman-referee-strategy`](skills/finman-referee-strategy/SKILL.md) | Rehearses the four objections most likely to sink a paper here: not interesting, a specialist paper, weak identification, no practical use |
| 12 | [`finman-rebuttal`](skills/finman-rebuttal/SKILL.md) | Orders the editor's and referees' requests after an R&R or conditional acceptance, then drafts the revision plan and the letter |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://onlinelibrary.wiley.com/journal/1755053x
- https://www.fma.org/financial-management

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
