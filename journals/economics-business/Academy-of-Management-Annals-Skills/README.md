# Academy of Management Annals Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Academy of Management Annals Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-annals-102a54)](https://journals.aom.org/journal/annals)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://journals.aom.org/journal/annals)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing a review for **Academy of Management Annals (Annals)**, the Academy of Management's review journal. Annals prints reviews of management and organization research. It does not print new data, and it does not print new theory that stands apart from a literature. It does not commission articles, and it does not take a full manuscript sent cold: you submit a proposal of at most five pages, and only an accepted proposal leads to an invitation to write the review. In this pack's reading, the editors look above all for a framework that changes how the field is seen. A complete list of papers, one paragraph each, will not get through.

**Official basis checked 2026-06** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

**FT50:** on the list since the Financial Times revised it in April 2026 ([USC Libraries](https://libguides.usc.edu/blogs/marshall/financial-times-50), [McMaster University Library](https://libguides.mcmaster.ca/ft-top50); read 2026-12-27).

## Why a separate stack?

| Question | What holds at Annals |
|----------|----------------------|
| What does it print? | Reviews only, and reviews that take a position ("reviews with an attitude"): what the field got wrong, what it has studied too much, what it has left alone, and what to study next |
| Which literatures fit? | Mature ones, of interest across management, whose findings are scattered or contradict each other, and that one article can cover. A field with only a few recent studies should wait two or three years. A whole discipline has to be cut down first |
| What matters most? | The organizing framework. A typology, a process model or an integrating construct will do if it explains why past studies disagree and shows where nobody has looked. Sorting papers into antecedents, outcomes and moderators does not count |
| What is the evidence bar? | The review has no data of its own; it judges other people's. Conflicts are settled by design, measurement and setting, not by counting positive and negative results. Each rival school is stated at its strongest first. Your own papers get the space their weight in the field earns |
| The proposal | Two deadlines a year, April 1 and October 1; decisions about six weeks later (an older FAQ page says about 75 days). At most 5 single-spaced pages, not counting references, tables and figures. Four fixed headings: Focus of the review, Related reviews, Review scope and process, New insights. It must rest on work already done, not on plans. No CV |
| The full review | First draft usually due 3 months after acceptance. About 50 pages of text is typical; there is no fixed limit. Abstract up to 200 words. Any AI use is disclosed in the cover letter and the acknowledgements. An accepted proposal does not guarantee publication |
| Who reads it? | The editors screen a proposal, then two associate editors review it double-blind. The invited review is no longer blind and is read only by the associate editor and the editor, with no outside referees. Editors through 2027: Gary A. Ballinger (University of Virginia) and Cristina Gibson (Pepperdine University) |
| Costs | No submission fee. No author-paid open access, so no APC. Retraction Watch's Hijacked Journal Checker lists `aomannals.com` as a copy of this journal; submit only at `https://mc.manuscriptcentral.com/aomannals` |
| How do the neighbors differ? | New theory of your own goes to Academy of Management Review. New data and hypothesis tests go to Academy of Management Journal. A mature literature that only specialists follow suits a field journal's review section or Journal of Management |
| What gets turned away? | A full manuscript sent without a proposal; a proposal that promises "comprehensive coverage" and has no framework under New insights; "nobody has reviewed this yet" as the only reason; a review that promotes its author's own work |

Process, editors, length and fees were checked in November and December 2026; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The comparisons with other journals, and the account of what gets turned away, are this pack's judgment, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Academy-of-Management-Annals-Skills
/plugin install academy-of-management-annals-skills
```

Manual use: start with [`skills/amann-workflow/SKILL.md`](skills/amann-workflow/SKILL.md).

## Default Workflow

```text
amann-workflow → amann-topic-selection → amann-proposal-framing → amann-literature-synthesis → amann-organizing-framework → amann-evidence-standards → amann-tables-figures → amann-writing-style → amann-editor-strategy → amann-submission → amann-review-process → amann-revision
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`amann-workflow`](skills/amann-workflow/SKILL.md) | Finds out how far the review has got and what is blocking it, then names the next skill |
| 2 | [`amann-topic-selection`](skills/amann-topic-selection/SKILL.md) | Tests a literature on five points (maturity, importance, fragmentation, whether it can be integrated, scope) and states the problem the review will solve |
| 3 | [`amann-proposal-framing`](skills/amann-proposal-framing/SKILL.md) | Builds the five-page proposal under its four required headings, section by section |
| 4 | [`amann-literature-synthesis`](skills/amann-literature-synthesis/SKILL.md) | Sets search terms, databases and inclusion rules, follows citations until nothing important is new, and codes the papers in a matrix. Start it before the proposal |
| 5 | [`amann-organizing-framework`](skills/amann-organizing-framework/SKILL.md) | Builds the framework the review argues for and tests it on the papers that are hardest to place |
| 6 | [`amann-evidence-standards`](skills/amann-evidence-standards/SKILL.md) | Weighs studies by credibility, sorts out conflicting findings, and checks for tilt toward one school or toward yourself |
| 7 | [`amann-tables-figures`](skills/amann-tables-figures/SKILL.md) | Designs the framework figure, the who-studied-what tables, the search record and the agenda matrix; no regression tables |
| 8 | [`amann-writing-style`](skills/amann-writing-style/SKILL.md) | Revises the prose: opens on the field's problem, puts the framework and the position early, and makes the abstract say what the review adds |
| 9 | [`amann-editor-strategy`](skills/amann-editor-strategy/SKILL.md) | Plans how to settle scope with the associate editor and editor once invited, and what they will question |
| 10 | [`amann-submission`](skills/amann-submission/SKILL.md) | Checks a proposal or an invited review before upload: deadline, pages, headings, anonymity, AI disclosure, the right portal |
| 11 | [`amann-review-process`](skills/amann-review-process/SKILL.md) | Explains who reads the proposal and who reads the full review, what is blind, how long each takes, and how to plan back from a deadline |
| 12 | [`amann-revision`](skills/amann-revision/SKILL.md) | Sorts the comments in a proposal decision or an editor letter and drafts the revision plan and the reply |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://journals.aom.org/journal/annals
- https://aom.org/research/publishing-with-aom/author-resources

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
