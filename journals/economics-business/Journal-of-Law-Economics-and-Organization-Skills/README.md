# Journal of Law, Economics, and Organization Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Law, Economics, and Organization Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jleo-102a54)](https://academic.oup.com/jleo)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://academic.oup.com/jleo)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for papers going to **The Journal of Law, Economics, and Organization (JLEO)**, founded in 1985 by Oliver Williamson and Jerry Mashaw and published three times a year by Oxford University Press. JLEO studies institutions from the inside: where a firm's boundary lies, why a contract is written as it is, how courts, legislatures and agencies work. Its home ground is transaction-cost economics, the theory of the firm and positive political economy, and it prints both formal theory and empirical work. The skills test whether your paper really explains an organization or institution, then take it through submission and revision.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack for JLEO?

The usual misfire is a paper showing that a law changed a market outcome. A JLEO referee will ask which organization or institution you are explaining, and why it takes the form it does.

| Question | At JLEO |
|----------|---------|
| Object of study | A particular organization or institution: a firm boundary, a contract form, a hierarchy, a committee, a court, an agency. The journal reads "organization" broadly and includes political science, psychology and sociology |
| Mechanism | One you can state in a sentence: saving transaction costs, hold-up, residual control, agency, credible commitment, separation of powers. "X affects Y" is not enough |
| The empirical trap | The parties choose their own governance form. Comparing integrated firms with arm's-length trades may only show which trades get integrated. Reforms tend to follow changed conditions, so defend their timing; if you rely on judge assignment, show balance |
| What theory must do | Take its assumptions from the institution it describes and predict something intuition alone would not. Referees will say so when a model adds only notation |
| Against the Journal of Law and Economics | JLE asks what a rule does to prices, competition or crime; JLEO asks about the governance structure itself. From one court reform, "investment rose by this much" is the JLE paper and "specialized courts save transaction costs in these disputes" is the JLEO paper |
| Against other neighbors | The Journal of Legal Studies has more room for doctrine. The American Law and Economics Review takes a wider mix of law-and-economics topics. Organization Science works from management and sociology (identity, culture, behavior); JLEO works from incentives, contracts and transaction costs |
| What it turns away | General applied micro with a law-and-economics label; a political-economy model that matches no real institution; a paper whose only claim is to be first for some country or industry |
| Review, fee and statements | Double-anonymized. The submission page does not say how to anonymize, so remove names, acknowledgments and revealing self-citations yourself. New papers pay US$100, not refunded; invited revisions pay nothing, and papers whose authors are all from countries on Oxford's lists A and B are exempt. Under the publisher's policy, generative-AI use is disclosed at first submission in the cover letter and the acknowledgments; spelling and grammar correction and reference formatting are exempt |
| Format | Editorial Express, PDF only. Abstract up to 150 words, with JEL codes. The official pages we read state no length limit |
| Data | Releasing data, programs and logs is a condition of publication for quantitative papers. The same page gives two deadlines, within three years of publication and before publication; plan for the stricter one and ask the office. Tell the editor at submission if data are proprietary or confidential; an exemption needs good cause |

The evidence bar, the comparison with other journals and the list of poor fits are this pack's reading, not statements by the journal. Open access is optional and costs extra; the amount is 待核实 (unconfirmed).

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Law-Economics-and-Organization-Skills
/plugin install jleo-skills
```

Manual use: start with [`skills/jleo-workflow/SKILL.md`](skills/jleo-workflow/SKILL.md).

## Default Workflow

```text
jleo-workflow → jleo-topic-selection → jleo-literature-positioning → jleo-identification → jleo-theory-model → jleo-robustness → jleo-tables-figures → jleo-writing-style → jleo-replication-package → jleo-referee-strategy → jleo-submission → jleo-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jleo-workflow`](skills/jleo-workflow/SKILL.md) | Tells a political-economy model from a governance study, a contract-theory paper or a reform evaluation, finds the first gap, and names the next skill |
| 2 | [`jleo-topic-selection`](skills/jleo-topic-selection/SKILL.md) | Checks that the topic contains a real organization or institution; if not, says whether JLE, Organization Science or another journal suits it better |
| 3 | [`jleo-literature-positioning`](skills/jleo-literature-positioning/SKILL.md) | Says which conversation the paper joins (transaction costs, theory of the firm, political economy, institutions and growth) and what it adds to the two or three closest papers |
| 4 | [`jleo-identification`](skills/jleo-identification/SKILL.md) | Deals with governance forms the parties chose, reforms that were not random in time, and case or judge assignment that must be shown to be random |
| 5 | [`jleo-theory-model`](skills/jleo-theory-model/SKILL.md) | Builds or trims a transaction-cost, incomplete-contract, agency or political-agency model until it yields predictions that can be tested |
| 6 | [`jleo-robustness`](skills/jleo-robustness/SKILL.md) | Orders the checks by threat: selection into the governance form, a badly measured institution, a rival mechanism, too few clusters |
| 7 | [`jleo-tables-figures`](skills/jleo-tables-figures/SKILL.md) | Reworks exhibits so that a reader sees the contrast between two governance forms or institutions without the text |
| 8 | [`jleo-writing-style`](skills/jleo-writing-style/SKILL.md) | Rewrites the introduction and abstract to open on what is puzzling about the institution and name the mechanism within two paragraphs |
| 9 | [`jleo-replication-package`](skills/jleo-replication-package/SKILL.md) | Packages data and code, above all the record of how court files, contracts and legislative material were coded by hand |
| 10 | [`jleo-referee-strategy`](skills/jleo-referee-strategy/SKILL.md) | Reads the draft as an institutional economist would (self-selected governance, a model with no new prediction) and fixes what can be fixed before submission |
| 11 | [`jleo-submission`](skills/jleo-submission/SKILL.md) | Checks anonymity, abstract, fee, statements and data rules before the Editorial Express upload |
| 12 | [`jleo-rebuttal`](skills/jleo-rebuttal/SKILL.md) | Settles the challenges to mechanism and endogeneity first, then writes the point-by-point reply |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://academic.oup.com/jleo
- https://academic.oup.com/jleo/pages/Submission_Online (the substantive author instructions)
- https://academic.oup.com/jleo/pages/General_Instructions

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
