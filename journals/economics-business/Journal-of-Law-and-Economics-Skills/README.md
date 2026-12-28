# The Journal of Law and Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="The Journal of Law and Economics Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jle-102a54)](https://www.journals.uchicago.edu/journals/jle/instruct)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.journals.uchicago.edu/journals/jle/instruct)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for papers going to **The Journal of Law and Economics (JLE)**, published since 1958 by the University of Chicago Press and sponsored by Chicago's business and law schools. Coase's "The Problem of Social Cost" appeared here. JLE applies price theory to law: whose behavior did a rule change, and by how much did prices, litigation, crime or competition move? Antitrust, regulation, deterrence, property and contract, corporate and securities law, litigation and intellectual property are its regular subjects. The skills help you get the rule right, defend the causal claim, and follow JLE's own submission rules.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack for JLE?

Expect referees who are economists and know the legal institution. They are likely to check whether you have the rule right before they look at the econometrics.

| Question | At JLE |
|----------|--------|
| Object of study | A real law, regulation or enforcement practice that the paper cannot do without. State whom it binds, from what date, who is exempt, and what would apply without it |
| Empirical bar | With laws adopted state by state, two-way fixed effects alone will not do. Date treatment from when the rule takes effect, not when it was signed. Find control states that changed their own law in the same years and drop them. Judge assignment needs balance tests, regulatory thresholds a manipulation test, antitrust events clean comparison markets |
| Inference | Legal variation is mostly at state or court level, so clusters are few. Report a wild cluster bootstrap or randomization inference; clustering by firm or case only makes the errors look smaller |
| Theory | Theory papers are welcome when the penalty, liability standard or enforcement probability is part of the model. Becker, Coase, Stigler and Peltzman are the starting point; deriving them again is no contribution |
| Against the Journal of Legal Studies | Both are Chicago journals. A mainly doctrinal or normative argument with some data fits better there; JLE wants the economic consequences of the rule |
| Against JLEO | JLEO asks why a governance structure or political institution looks as it does; JLE asks what a rule does to behavior and markets |
| Against other neighbors | Sound law-and-economics work with a modest advance suits the American Law and Economics Review. If readers would cite the paper without caring about the law, send it to a public, labor or industrial-organization journal, such as the Journal of Public Economics |
| What it turns away | Applied micro with a legal label; a pile of court data and no question; a rule treated as binding when it was not; Becker again with newer data |
| Review | Single-blind. The title page gives every author's name, e-mail address and affiliation; do not anonymize. The cover letter is built into the PDF that referees see, so keep reviewer suggestions out of it. Suggest at least five reviewers or the list is ignored |
| Fee and statements | US$100 for each paper submitted from 1 May 2026, not refunded, and review waits for payment. Each coauthor uploads JLE's own disclosure form, even with nothing to disclose, and again with revisions; without it there is no review. If a large language model substantially shaped the text or code, say so in the acknowledgment footnote and give details in the text or an appendix |
| Format | Abstract: strict limit of 150 words. Any reasonable citation style at submission, Chicago author-date after acceptance. Stars follow an unusual scale: `+ P < .10`, `* P < .05`, `** P < .01` (instructions archived December 2024). The instructions we read state no length limit |
| Data | Data, programs and computation details are due after acceptance and before publication, and go on the journal's website. Flag proprietary data in the cover letter at submission |

The evidence bar, the comparison with other journals and the list of poor fits are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Law-and-Economics-Skills
/plugin install jle-skills
```

Manual use: start with [`skills/jle-workflow/SKILL.md`](skills/jle-workflow/SKILL.md).

## Default Workflow

```text
jle-workflow → jle-topic-selection → jle-literature-positioning → jle-identification → jle-theory-model → jle-robustness → jle-tables-figures → jle-writing-style → jle-replication-package → jle-referee-strategy → jle-submission → jle-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jle-workflow`](skills/jle-workflow/SKILL.md) | Tells a law change from a judge-assignment design, a regulatory threshold, an antitrust event or a model of a rule, finds the first gap, and names the next skill |
| 2 | [`jle-topic-selection`](skills/jle-topic-selection/SKILL.md) | Decides between JLE, the Journal of Legal Studies, JLEO and the American Law and Economics Review, and states the rule and the outcome in one sentence |
| 3 | [`jle-literature-positioning`](skills/jle-literature-positioning/SKILL.md) | Finds the three closest papers and says what this one adds to them and to classics such as Becker and Coase |
| 4 | [`jle-identification`](skills/jle-identification/SKILL.md) | Tests staggered law changes, judge assignment, regulatory cutoffs and antitrust event studies, starting with when the rule really took effect |
| 5 | [`jle-theory-model`](skills/jle-theory-model/SKILL.md) | Fits the rule with just enough model (deterrence, liability, contract or regulation) to interpret a coefficient or make a prediction |
| 6 | [`jle-robustness`](skills/jle-robustness/SKILL.md) | Changes the treatment date, the control states and the inference method, and adds placebos on areas of law the rule does not reach |
| 7 | [`jle-tables-figures`](skills/jle-tables-figures/SKILL.md) | Shows the effect of the rule in one figure or table, following the University of Chicago Press style |
| 8 | [`jle-writing-style`](skills/jle-writing-style/SKILL.md) | Rewrites the abstract, introduction and institutions section so an economist who does not know the law follows from the first paragraph |
| 9 | [`jle-replication-package`](skills/jle-replication-package/SKILL.md) | Prepares data, programs and the Readme under JLE's data policy, with a plan for sealed or proprietary records |
| 10 | [`jle-referee-strategy`](skills/jle-referee-strategy/SKILL.md) | Prepares for referees who know the law (is the rule described correctly, when did it bind, are the control states clean) and who can see your name |
| 11 | [`jle-submission`](skills/jle-submission/SKILL.md) | Checks the title page, US$100 fee, abstract length and one disclosure form per coauthor before Editorial Manager |
| 12 | [`jle-rebuttal`](skills/jle-rebuttal/SKILL.md) | Puts the editor's concerns about the institution and the identification first, then answers point by point |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.journals.uchicago.edu/journals/jle/instruct
- https://www.journals.uchicago.edu/toc/jle/current

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
