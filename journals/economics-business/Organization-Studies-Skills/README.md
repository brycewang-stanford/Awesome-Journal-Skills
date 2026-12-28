# Organization Studies Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Organization Studies Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-os-102a54)](https://journals.sagepub.com/home/oss)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://journals.sagepub.com/home/oss)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing, submitting and revising a paper for **Organization Studies (OS)**, the journal of the European Group for Organizational Studies (EGOS), published by SAGE. OS is about how organizing unfolds and is fought over: institutions, practice, sensemaking, power. Ethnography, process studies and historical work are at home here. Quantitative papers appear too, but the numbers have to show how something in organizations works. The journal cares most about theory, yet it no longer takes theory alone: since June 2025 a research article must rest on empirical material.

**Official basis checked 2026-06**; article types and FT50 status read 2026-12-27 (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Topic | At OS |
|---|-------|
| Is there empirical material? | Since June 2025 OS does not accept conceptual, theoretical or review articles without empirical data, and points their authors to its sister journal *Organization Theory*. An older page on the EGOS site still welcomes conceptual papers; this pack follows SAGE's newer rule |
| Other article types | "X and Organization Studies" essays (at most 7,500 words) and Perspectives articles, which introduce a virtual special issue (at most 13,000), need the Editors-in-Chief's agreement before review. Agora opinion pieces (at most 2,000 words, one author) start with a note to the editors. Method/ology articles run to 13,000 words. Whether an essay may do without data is not spelled out, so ask |
| What counts as a contribution | A theoretical idea that others can use: a new mechanism, a process model, an old concept redrawn. "We found that this happens" is not enough, and "first study of this industry" is less |
| Qualitative evidence | Readers must be able to follow each step from raw material to theory: coding structure, evidence table, negative cases, and how the researcher's own position shaped what was seen. A process paper has to explain why one phase gives way to the next |
| Quantitative evidence | Identification is a means. A clean design that teaches nothing new about organizing does not fit |
| Prose | Theory runs through the whole paper, findings included. The writing can take its time, but concepts must stay exact. If you cite Bourdieu or Foucault, use their reasoning |
| Review | Double-anonymized. Author details and declarations go on a separate title page that reviewers do not see. A paper needs two independent reviews to reach a revise or accept decision. The cover letter does not summarize the paper: it says why the paper suits OS, who has already read it, who has a conflict of interest, and whether the data appear in other papers |
| Length and format | Research articles: at most 13,000 words with references and appendices. Abstract: unstructured, at most 300 words. Keywords: 5 to 7, four of them from the list in the submission system. APA 7th edition since 14 August 2025 |
| Cost | No fee to submit or publish. Optional open access is USD 4,170 or GBP 3,058 on the 2026 price list |
| Journal lists | The Financial Times took OS off its FT50 list in the revision published 29 April 2026. If your school counts FT50 papers, ask before you submit |
| Nearest journals | Hypothesis tests in the American sociology-of-organizations tradition: Administrative Science Quarterly. Modeling, or the causal effect of a practice: Organization Science. A broad question outside any one theoretical debate: Journal of Management Studies. Pure theory without data: Academy of Management Review or Organization Theory |
| What gets turned away | An interesting phenomenon with no theoretical idea; a vivid case whose route to its conclusions is hidden; managerial advice offered as the contribution; a fashionable concept used as a label |

Article types and FT50 status were read 2026-12-27; length, abstract, keywords and fees 2026-12-28. Sources are in [`resources/official-source-map.md`](resources/official-source-map.md). SAGE's site blocks automated reading, so these facts come from search renderings and archive copies: open the live page before you submit. The advice on what a paper must show, the comparisons between journals and the reasons for rejection are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Organization-Studies-Skills
/plugin install organization-studies-skills
```

Manual use: start with [`skills/orgstud-workflow/SKILL.md`](skills/orgstud-workflow/SKILL.md).

## Default Workflow

```text
orgstud-workflow → orgstud-topic-selection → orgstud-theory-development → orgstud-literature-positioning → orgstud-methods → orgstud-data-analysis → orgstud-contribution-framing → orgstud-tables-figures → orgstud-writing-style → orgstud-submission → orgstud-review-process → orgstud-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`orgstud-workflow`](skills/orgstud-workflow/SKILL.md) | Asks first whether the paper has empirical material, then finds what is holding it back and names the next skill; papers without data are sent elsewhere |
| 2 | [`orgstud-topic-selection`](skills/orgstud-topic-selection/SKILL.md) | Tests whether the phenomenon raises a theoretical question, picks the debate to join (institutions, process, practice, sensemaking, power), and checks the article type |
| 3 | [`orgstud-theory-development`](skills/orgstud-theory-development/SKILL.md) | Draws a mechanism or process model out of the material: who does what within which structure, why it moves on, and where it stops holding |
| 4 | [`orgstud-literature-positioning`](skills/orgstud-literature-positioning/SKILL.md) | Turns the literature review into an argument: what existing theory takes for granted, and why your material shows it cannot |
| 5 | [`orgstud-methods`](skills/orgstud-methods/SKILL.md) | Chooses and defends the design (qualitative, whether ethnographic, process or historical, or quantitative), including why these cases and how long in the field |
| 6 | [`orgstud-data-analysis`](skills/orgstud-data-analysis/SKILL.md) | Handles coding, process analysis or estimation so a reader can check each step from raw material to concept, and reports the cases that do not fit |
| 7 | [`orgstud-contribution-framing`](skills/orgstud-contribution-framing/SKILL.md) | States the contribution as one theoretical claim others can use, and makes abstract, introduction and discussion say the same thing |
| 8 | [`orgstud-tables-figures`](skills/orgstud-tables-figures/SKILL.md) | Builds the data structure, evidence table and process figure with labeled transitions; for quantitative papers, results tables with effect sizes |
| 9 | [`orgstud-writing-style`](skills/orgstud-writing-style/SKILL.md) | Edits the full text so theory runs through every section and a process is told as a process, not as variables |
| 10 | [`orgstud-submission`](skills/orgstud-submission/SKILL.md) | Final check before upload: article type, anonymity, the 13,000-word cap, the 300-word abstract, keywords, APA style, title-page declarations |
| 11 | [`orgstud-review-process`](skills/orgstud-review-process/SKILL.md) | Explains how OS reviews papers and helps you read the decision: what the editor really asks for, and whether to revise or go elsewhere |
| 12 | [`orgstud-rebuttal`](skills/orgstud-rebuttal/SKILL.md) | Plans the revision and the point-by-point reply: does the theory work first, and explains the choice when reviewers disagree |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://journals.sagepub.com/home/oss
- https://journals.sagepub.com/author-instructions/OSS

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
