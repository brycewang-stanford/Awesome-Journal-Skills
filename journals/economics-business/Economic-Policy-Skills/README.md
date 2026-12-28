# Economic Policy Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Economic Policy Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-economic%20policy-102a54)](https://academic.oup.com/economicpolicy)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://academic.oup.com/economicpolicy)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for writing a paper for **Economic Policy**. One fact comes before all others: the journal does not take unsolicited papers. The Managing Editor invites every article. Economic Policy is owned jointly by CEPR, CESifo and Sciences Po and published by Oxford University Press. Since 2026 it has appeared online only, twice a year, under the subtitle *Papers on European and Global Issues*. An invited paper is debated by two discussants at a summer or winter conference and is then published together with their comments. The pack helps you judge whether a question is one the editor might commission, write it so that a ministry can read it, and prepare the replication files, the conference and the final version.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | What holds at Economic Policy |
|----------|-------------------------------|
| What does it print? | Policy research on macro stability, trade, capital flows, money, public finance, labor, climate and technology, from a European perspective and with global reach |
| How do you get in? | By invitation only. No official page describes a way to pitch. The pack's advice (do the related work, be visible around CEPR, CESifo and Sciences Po) is advice, not a journal procedure |
| Which questions fit? | A decision is being made now, the stakes are large enough for a finance ministry or central bank to care, and credible evidence can answer it. Test: can you say in one sentence what the policy changed, by how much, and what the decision-maker should do? |
| What matters most? | The policy question and the size of the effect come first, identification second. An official who does no econometrics should be able to read the main text to the end. Equations, derivations and full sets of estimates go in the appendix; the standard of proof does not drop |
| Who reviews it? | Nobody is anonymous. The Editorial Board and appointed discussants evaluate the paper (the journal's own site also mentions external referees). Two invited discussants then act as referees at the conference, from academic and policy perspectives. Paper and comments appear within six months of the conference |
| Timing and embargo | A first draft is typically due 8 to 12 weeks after the invitation. No working draft may be circulated or posted before the conference |
| Data and code | Required once a paper is accepted: data, programs and a full list of sources. The journal replicates the results and checks facts before publication, and may refuse a paper that withholds them without good reason |
| Format and costs | The public pages give no word, abstract, keyword or JEL rule; follow the template sent with the commission. Declare conflicts when you submit and name funding in the manuscript. Disclose AI use in the cover letter and in the Methods or Acknowledgements. No page or color charges. Open access is optional; its price is 待核实, and authors covered by a Read and Publish agreement pay nothing themselves |
| How do the neighbors differ? | AEJ: Economic Policy referees anonymously and is written more technically. Journal of Public Economics is a field journal with no conference discussion. IMF Economic Review and World Bank Economic Review are each tied to an institution. The closest relative is Brookings Papers on Economic Activity, which also has a conference and discussants but looks mainly at the United States |
| What is unlikely to be commissioned? | A clean estimate that corresponds to no policy; a debate that closed years ago; a study of one country with "European" added to the title; prose only economists can read |

Commissioning, review and data rules were checked on 2026-12-27, the draft timing and embargo on 2026-12-28; sources are in [`resources/official-source-map.md`](resources/official-source-map.md). The Managing Editor is Şebnem Kalemli-Özcan (Brown University). The comparisons with other journals, and the account of what is unlikely to be commissioned, are this pack's judgment, not statements by the journal.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/Economic-Policy-Skills
/plugin install economic-policy-skills
```

Manual use: start with [`skills/ecopol-workflow/SKILL.md`](skills/ecopol-workflow/SKILL.md).

## Default Workflow

```text
ecopol-workflow → ecopol-topic-selection → ecopol-literature-positioning → ecopol-identification → ecopol-theory-model → ecopol-robustness → ecopol-tables-figures → ecopol-writing-style → ecopol-replication-package → ecopol-referee-strategy → ecopol-submission → ecopol-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`ecopol-workflow`](skills/ecopol-workflow/SKILL.md) | Finds the current bottleneck (question, identification, prose or conference) and names the next skill |
| 2 | [`ecopol-topic-selection`](skills/ecopol-topic-selection/SKILL.md) | Judges whether the question is a live policy decision, whether the Managing Editor might commission it, and whether a conference room could argue about it |
| 3 | [`ecopol-literature-positioning`](skills/ecopol-literature-positioning/SKILL.md) | States what the paper adds both to research and to the policy debate under way, and why it is not an AEJ: Economic Policy paper |
| 4 | [`ecopol-identification`](skills/ecopol-identification/SKILL.md) | Tests what identifies the policy effect or the model parameters, and puts it in one plain sentence for the policy reader |
| 5 | [`ecopol-theory-model`](skills/ecopol-theory-model/SKILL.md) | Builds the smallest model that turns estimates into welfare, fiscal cost or a policy simulation, and shows which assumption drives the answer |
| 6 | [`ecopol-robustness`](skills/ecopol-robustness/SKILL.md) | Chooses checks by the objection each one answers, with the size of the effect and its confidence interval at the center |
| 7 | [`ecopol-tables-figures`](skills/ecopol-tables-figures/SKILL.md) | Turns the main results into figures an official can read, in euros, jobs or share of GDP with the baseline marked; full tables go to the appendix |
| 8 | [`ecopol-writing-style`](skills/ecopol-writing-style/SKILL.md) | Rewrites a technical report as a policy paper: question, magnitude and implication first, machinery in the appendix |
| 9 | [`ecopol-replication-package`](skills/ecopol-replication-package/SKILL.md) | Assembles the data, code and documentation the journal uses to replicate the paper before publication |
| 10 | [`ecopol-referee-strategy`](skills/ecopol-referee-strategy/SKILL.md) | Rehearses an academic and a policy discussant before the conference, and decides what to fix and what to answer in the room |
| 11 | [`ecopol-submission`](skills/ecopol-submission/SKILL.md) | Checks the paper at three stages (commission, conference draft, final version): embargo, files, conflicts, funding, AI disclosure |
| 12 | [`ecopol-rebuttal`](skills/ecopol-rebuttal/SKILL.md) | Plans the revision after the conference; because the comments are printed beside the paper, each point is fixed, conceded or answered in the text |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — real-paper slots with source discipline
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://academic.oup.com/economicpolicy
- https://academic.oup.com/economicpolicy/pages/author-guidelines
- https://economic-policy.org/author-guidelines/

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
