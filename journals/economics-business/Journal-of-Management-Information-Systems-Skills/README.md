# Journal of Management Information Systems Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Management Information Systems Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jmis-102a54)](https://www.tandfonline.com/journals/mmis20)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://www.tandfonline.com/journals/mmis20)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for papers going to the **Journal of Management Information Systems (JMIS)**, a Taylor & Francis quarterly founded in 1984 and edited since then by Vladimir Zwass. JMIS asks how information technology is managed, what it is worth, and how it changes firms and markets: returns to IT investment, digital platforms, electronic commerce, the economics of security and privacy, business analytics. Econometrics, surveys, experiments, analytical models and design science all appear. The skills help you put the technology inside the mechanism, spell out the managerial or economic stake, and send the paper the way JMIS takes it: by e-mail to the editor.

**Official basis re-verified 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack for JMIS?

Try one test first. Delete the technology from the paper. If the question still makes sense, the technology was only the setting, and the paper is probably not for JMIS.

| Question | At JMIS |
|----------|---------|
| Object of study | The meeting point of technology, organization and economics, with an answer that would change what a manager, firm, platform or regulator does. "Which sellers will leave" is a computer-science question. "Why marginal sellers leave after the ranking algorithm changes, and what that does to platform revenue" is a JMIS question |
| IT value and platforms | Firms choose how much IT to buy and whether to join a platform, so control variables are not enough. Look for outside variation: a policy, a staged rollout, a platform redesign, a data breach |
| Surveys and experiments | Design against common-method bias, for example by collecting predictor and outcome at different times or from different sources; a Harman single-factor test will not persuade referees. One more test of the technology acceptance model is not news |
| Models and systems | An analytical model is judged by the insight it gives and whether it survives other assumptions. A design-science or machine-learning paper must beat credible baselines and show which managerial decision it improves |
| Against MIS Quarterly | If the contribution is a design theory, MISQ suits it better; JMIS puts more weight on what the technology means for management and economics |
| Against Information Systems Research | ISR prizes work that joins behavioral and economic research and covers the social and the technical side; at JMIS a purely economic approach is fine |
| Against other neighbors | The Journal of the AIS takes information-systems theory of every kind. Management Science addresses the whole of management and does not ask for a lesson aimed at IS readers. A better algorithm and nothing more belongs in a computer-science venue |
| What it turns away | Technology acceptance retested on a new sample; an economics paper that merely uses IS data; a description of a platform that bears on no decision; a paper that ignores earlier IS research |
| How to submit | There is no submission site. E-mail `jmis@fdu.edu` with the subject "JMIS Submission" and attach the paper and the cover letter as two files. The cover letter carries the title page with author names, affiliations, contact details, short biographies and funding sources |
| Review and statements | Double-blind: no trace of the authors in the text or the file properties, though self-references may stay in the reference list. The editor looks first, then associate editors and referees. If you used generative AI, the article must name the tool and version and say how and why it was used (publisher policy) |
| Format | The complete manuscript, with figures, tables and references, may not exceed 50 pages, 12-point and double-spaced; promising to shorten it later is not accepted. Abstract up to 150 words, no citations. References are alphabetized and cited by number, as in [9] |
| Not found | The contributor page mentions no submission fee, and neither page we read gives review times or an acceptance rate. The data and code policy is 待核实 (unconfirmed): the publisher's instructions page could not be opened |

The evidence bar, the comparison with other journals and the list of poor fits are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Management-Information-Systems-Skills
/plugin install jmis-skills
```

Manual use: start with [`skills/jmis-workflow/SKILL.md`](skills/jmis-workflow/SKILL.md).

## Default Workflow

```text
jmis-workflow → jmis-topic-selection → jmis-theory-development → jmis-literature-positioning → jmis-methods → jmis-data-analysis → jmis-contribution-framing → jmis-tables-figures → jmis-writing-style → jmis-submission → jmis-review-process → jmis-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jmis-workflow`](skills/jmis-workflow/SKILL.md) | Tells an IT-value study from a platform paper, a survey or experiment, an analytical model or a built system, finds the first gap, and names the next skill |
| 2 | [`jmis-topic-selection`](skills/jmis-topic-selection/SKILL.md) | Decides whether the question is about managing or valuing information systems, or belongs at MISQ, ISR or a computer-science venue |
| 3 | [`jmis-theory-development`](skills/jmis-theory-development/SKILL.md) | Writes out how IT creates value, how network effects work on the platform, or why one feature of a system changes behavior |
| 4 | [`jmis-literature-positioning`](skills/jmis-literature-positioning/SKILL.md) | Finds the IS debate the paper joins and what it moves, so it does not read as economics with IT data |
| 5 | [`jmis-methods`](skills/jmis-methods/SKILL.md) | Picks the design the claim needs (econometrics, survey, experiment, model or system evaluation) and keeps the 50-page limit in view |
| 6 | [`jmis-data-analysis`](skills/jmis-data-analysis/SKILL.md) | Runs the estimates and checks: endogeneity, scale validity, SEM or PLS, proofs, machine-learning baselines |
| 7 | [`jmis-contribution-framing`](skills/jmis-contribution-framing/SKILL.md) | Turns results into one theoretical claim and one managerial claim that match in the introduction and the discussion |
| 8 | [`jmis-tables-figures`](skills/jmis-tables-figures/SKILL.md) | Prepares regression tables, measurement models, platform-effect figures and evaluation charts that tell the story within 50 pages |
| 9 | [`jmis-writing-style`](skills/jmis-writing-style/SKILL.md) | Polishes the introduction and the 150-word abstract so technology, question and finding are on page one |
| 10 | [`jmis-submission`](skills/jmis-submission/SKILL.md) | Checks anonymity, page count, numbered citations, cover letter and attachments before the e-mail to the editor |
| 11 | [`jmis-review-process`](skills/jmis-review-process/SKILL.md) | Explains what the editor-in-chief, associate editors and referees each decide, and how to read the letter |
| 12 | [`jmis-rebuttal`](skills/jmis-rebuttal/SKILL.md) | Plans a major or minor revision and drafts the replies to the editor, associate editor and referees |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://www.tandfonline.com/journals/mmis20
- https://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=mmis20

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
