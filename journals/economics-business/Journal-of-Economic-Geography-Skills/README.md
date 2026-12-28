# Journal of Economic Geography Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Economic Geography Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-jeg-102a54)](https://academic.oup.com/joeg)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://academic.oup.com/joeg)

English | [简体中文](README.zh-CN.md)

These twelve agent skills help you prepare a manuscript for the **Journal of Economic Geography (JEG)**, published by Oxford University Press. Its editors and board are drawn equally from economics and geography, and it welcomes quantitative, qualitative and conceptual work. A JEG paper has to survive both readers: the economist who asks what identifies the effect, and the geographer who asks what place has to do with it.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| What to know | JEG in practice |
|--------------|-----------------|
| Topics | Economic geography in a broad sense: agglomeration and clusters, regional growth and divergence, place-based policy, innovation and knowledge spillovers, the location of trade and value chains, evolutionary and institutional accounts of regions |
| A question that fits | One whose answer changes when space is taken out. It also needs a mechanism: "firms cluster here" is a pattern; "firms cluster here because useful knowledge fades within a few kilometres" is a reason |
| Two literatures | New economic geography and quantitative spatial models on one side; evolutionary, institutional and production-network geography on the other. A reference list drawn from one side tells a referee from the other that you do not know the field |
| Spatial evidence | Face spatial correlation and spillovers directly: Conley standard errors, a second spatial scale, other weight matrices, control areas the treatment cannot reach. With a Bartik instrument, say whether the shares or the shocks are exogenous. A qualitative paper states how it infers and why it chose its cases |
| Maps | Often the central exhibit. A map should show the variation the paper uses, not only where the sample lies, and should state how its classes were cut |
| Section | You choose Economics or Geography when you submit, by the paper's main contribution. The editors have the final say, and clearly Economics work sent to Geography is rejected |
| Submission fee | USD 75 for the Economics section, whether or not the paper is reviewed or accepted, with no refund. The text read mentions no fee for Geography; confirm it in the portal |
| Review | Double anonymous: remove the authors' names from the manuscript |
| Length and format | At most 8,000 words, excluding references. The abstract has at most 100 words, followed by four keywords and JEL codes. Emerging Voices papers have at most 5,000 words (excluding references, tables and figures) and 4 tables or figures, with priority for early-career authors |
| Data | Sharing is strongly encouraged, not required. Authors are asked about data after acceptance |
| What gets turned away | Data that happen to have locations while space changes nothing; a spatial model that fits but cannot say why firms or people move; a rich case with no claim that travels; a result that vanishes at another spatial scale |

The nearest journals, and where the line falls:

| If the paper mainly offers… | Consider |
|-----------------------------|----------|
| a clean urban-economics mechanism, with place as a control | Journal of Urban Economics |
| a humanistic or mainly qualitative account that does not engage the economics | Economic Geography or Regional Studies |
| aggregate trade flows, with no change in where activity happens within or across regions | Journal of International Economics |
| spatial econometric method | Regional Science and Urban Economics |

Section, fee, length and review were checked on 2026-12-27. The section choice and the fee were seen only in search-engine copies of the current page, so confirm them when you submit. The open-access charge is 待核实 (to be verified). What makes a question fit, the advice on literatures, spatial evidence and maps, what gets turned away and the comparison of journals are this pack's reading, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Economic-Geography-Skills
/plugin install journal-of-economic-geography-skills
```

Manual use: start with [`skills/jegeo-workflow/SKILL.md`](skills/jegeo-workflow/SKILL.md).

## Default Workflow

```text
jegeo-workflow → jegeo-topic-selection → jegeo-literature-positioning → jegeo-identification → jegeo-theory-model → jegeo-robustness → jegeo-tables-figures → jegeo-writing-style → jegeo-replication-package → jegeo-referee-strategy → jegeo-submission → jegeo-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`jegeo-workflow`](skills/jegeo-workflow/SKILL.md) | Sorts the paper into spatial model, regional policy, agglomeration measurement or evolutionary/institutional work, finds the bottleneck and names the next skill |
| 2 | [`jegeo-topic-selection`](skills/jegeo-topic-selection/SKILL.md) | Tests the question as an economist and as a geographer would, checks that space is essential, and settles the Economics or Geography section |
| 3 | [`jegeo-literature-positioning`](skills/jegeo-literature-positioning/SKILL.md) | Places the contribution in both literatures and finds the question that neither has answered |
| 4 | [`jegeo-identification`](skills/jegeo-identification/SKILL.md) | Checks spatial DiD, border designs, Bartik instruments, spatial-model parameters and case inference, with spillovers in view |
| 5 | [`jegeo-theory-model`](skills/jegeo-theory-model/SKILL.md) | Makes a formal model tell a geographic story, or draws a testable claim out of a conceptual framework |
| 6 | [`jegeo-robustness`](skills/jegeo-robustness/SKILL.md) | Re-runs results at other spatial scales, weight matrices and Conley cutoffs, drops large regions, and names the threat each check answers |
| 7 | [`jegeo-tables-figures`](skills/jegeo-tables-figures/SKILL.md) | Builds maps that argue, distance-decay plots and event studies, with spatial unit, weights and standard errors in the notes |
| 8 | [`jegeo-writing-style`](skills/jegeo-writing-style/SKILL.md) | Writes an opening and a 100-word abstract that an economist and a geographer both understand by the end of the first paragraph |
| 9 | [`jegeo-replication-package`](skills/jegeo-replication-package/SKILL.md) | Documents boundary-file years, projections, geocoding and spatial joins, and offers a substitute for confidential locations |
| 10 | [`jegeo-referee-strategy`](skills/jegeo-referee-strategy/SKILL.md) | Anticipates the economist's and the geographer's objections, decides what to fix now, and plans reviewer suggestions |
| 11 | [`jegeo-submission`](skills/jegeo-submission/SKILL.md) | Checks section and fee, the 8,000- and 100-word limits, anonymity, ORCID, keywords and JEL codes before upload |
| 12 | [`jegeo-rebuttal`](skills/jegeo-rebuttal/SKILL.md) | Works out which discipline each comment comes from and what it really asks, then writes a reply that serves both |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://academic.oup.com/joeg
- https://academic.oup.com/joeg/pages/General_Instructions

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
