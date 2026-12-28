# IMF Economic Review Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="IMF Economic Review Skills cover"></p>

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Journal](https://img.shields.io/badge/journal-imfer-102a54)](https://link.springer.com/journal/41308)
[![Claude Code](https://img.shields.io/badge/agent-Claude%20Code-cc785c)](https://link.springer.com/journal/41308)

English | [简体中文](README.zh-CN.md)

Twelve agent skills for a manuscript aimed at **IMF Economic Review (IMFER)**, the official research journal of the International Monetary Fund and successor to *IMF Staff Papers*. Palgrave Macmillan / Springer Nature publishes it, and outside authors may submit. It prints open-economy macroeconomics, rigorous and with an empirical bent: exchange rates, capital flows, sovereign debt, financial crises, spillovers between countries. The pack writes for two readers, one who will take the identification apart and one who wants to know what a government could do with the result.

**Official basis checked 2026-12-27** (re-check volatile details before submission): see [`resources/official-source-map.md`](resources/official-source-map.md).

## Why a separate stack?

| Question | What holds at IMFER |
|----------|---------------------|
| What is it about? | Something has to cross a border: money, prices, policy spillovers, contagion. Work that comes at this from finance, trade, political economy, labor, economic history or development is welcome |
| What is the policy use? | Name the decision the paper informs, such as a capital-flow measure, a debt restructuring, an intervention in the currency market or a program condition. Claim no more than the evidence carries; "capital controls are optimal" is the kind of sentence that draws fire |
| Cross-country panels | State the countries and the years. The first question is whether the result survives without one large country, so put the leave-one-country-out results in the main text |
| Identification | Separate the effect from the global financial cycle. Countries adopt controls and turn to the Fund because conditions are bad, so face that directly. Errors are correlated across countries and countries are few; the standard errors must reflect both |
| Models | Say which parameters are calibrated, which are estimated and which are free. Give welfare results as a range, and explain why the parameters would not move with the policy |
| What gets turned away? | Closed-economy or US-only macro; trade papers about tariffs or gravity with no macro-financial side; single-country studies with no wider lesson; methods papers with an international example attached |
| Review | Double-blind. A main file or exhibit file that identifies the authors is returned for correction. The home page (snapshot of 13 March 2026) gives a median of 21 days from submission to first decision |
| Format | The guidelines set no limit on pages, words or abstract, and ask for no keywords. Italicized abstract followed by JEL codes; American spelling; style largely Chicago. Contact details and biographies (80 words each at most) go in a separate file |
| Word or LaTeX | Word is preferred. With LaTeX, send the PDF and a zipped folder of the source; a PDF alone is returned before review |
| Data and code | A data availability statement is due at submission, and one sentence is enough. After acceptance and before publication, data, code and a PDF readme go into an open repository such as Harvard Dataverse, Open ICPSR or Zenodo. The policy also names OSF, which has taken no new projects since 16 November 2026. Tell the editor at submission if data are proprietary; the programs are still required |
| Costs | No submission fee. The home page describes a subscription journal and lists no open-access charge |

The nearest journals, and where the difference lies:

| Journal | Where its weight lies | What is different at IMFER |
|---------|-----------------------|----------------------------|
| Journal of International Economics | International trade and finance, at the methods frontier, with less policy framing | The policy implication belongs near the front |
| Journal of International Money and Finance | Open-economy money and finance, broadly | More weight on what the result means for policy |
| Journal of Money, Credit and Banking | Monetary economics, often in a closed economy | An international or open-economy side is required |
| Economic Policy | Policy economics with a European leaning; commissioned papers only | Anyone may submit, without a commission, and the readers are central banks and international institutions worldwide |
| AEJ: Macroeconomics | General macro, US-only work included | Both an international dimension and a use for policy |

Review, format, data rules and costs come from the journal's pages, read as archive copies from December 2025 and March 2026; see [`resources/official-source-map.md`](resources/official-source-map.md). The rows from "What is it about?" to "What gets turned away?" and the comparison with other journals are mainly this pack's reading.

## Quick Start

```text
/plugin marketplace add ./journals/economics-business/IMF-Economic-Review-Skills
/plugin install imf-economic-review-skills
```

Manual use: start with [`skills/imfer-workflow/SKILL.md`](skills/imfer-workflow/SKILL.md).

## Default Workflow

```text
imfer-workflow → imfer-topic-selection → imfer-literature-positioning → imfer-identification → imfer-theory-model → imfer-robustness → imfer-tables-figures → imfer-writing-style → imfer-replication-package → imfer-referee-strategy → imfer-submission → imfer-rebuttal
```

## Skills

| # | Skill | What it does |
|---|-------|--------------|
| 1 | [`imfer-workflow`](skills/imfer-workflow/SKILL.md) | Finds the step your draft is stuck on and names the skill to open next |
| 2 | [`imfer-topic-selection`](skills/imfer-topic-selection/SKILL.md) | Checks that something in the question crosses a border and that it serves a policy decision, or suggests another journal |
| 3 | [`imfer-literature-positioning`](skills/imfer-literature-positioning/SKILL.md) | Compares the paper with the two or three closest ones and writes the added contribution in one sentence, separate from JIE and JIMF |
| 4 | [`imfer-identification`](skills/imfer-identification/SKILL.md) | Tests cross-country panels, high-frequency policy surprises, crisis event studies and structural models, with the global financial cycle and policy endogeneity in mind |
| 5 | [`imfer-theory-model`](skills/imfer-theory-model/SKILL.md) | Decides how much open-economy model the paper needs, ties parameters to data, and produces a counterfactual a policymaker could use |
| 6 | [`imfer-robustness`](skills/imfer-robustness/SKILL.md) | Drops countries one at a time, leaves out crisis years, and varies definitions and standard errors to see whether the main estimate holds |
| 7 | [`imfer-tables-figures`](skills/imfer-tables-figures/SKILL.md) | Makes the country and year coverage, the confidence intervals and the effect in percent of GDP or basis points visible at a glance |
| 8 | [`imfer-writing-style`](skills/imfer-writing-style/SKILL.md) | Reworks the introduction and the italicized abstract so page one gives question, answer and policy meaning without overclaiming |
| 9 | [`imfer-replication-package`](skills/imfer-replication-package/SKILL.md) | Assembles data, code and the PDF readme, records the source and vintage of each series, and says how to obtain restricted data |
| 10 | [`imfer-referee-strategy`](skills/imfer-referee-strategy/SKILL.md) | Works out what an academic and a policy-minded referee would each ask, and moves the decisive checks into the main text |
| 11 | [`imfer-submission`](skills/imfer-submission/SKILL.md) | Last check before upload: blinding, italicized abstract with JEL codes, separate author file, LaTeX source, data statement |
| 12 | [`imfer-rebuttal`](skills/imfer-rebuttal/SKILL.md) | Plans the revision in the editor's order of priority and closes both the identification and the policy comments |

## Resources

- [`resources/README.md`](resources/README.md) — resource index
- [`resources/official-source-map.md`](resources/official-source-map.md) — official URLs and volatile checks
- [`resources/external_tools.md`](resources/external_tools.md) — databases, methods, and software aids
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — fictional before/after introduction
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — five verified IMFER papers by theme
- [`resources/code/`](resources/code/) — empirical code kit where applicable

## Related Links

- https://link.springer.com/journal/41308
- https://link.springer.com/journal/41308/submission-guidelines

## License

MIT (c) 2026 Bryce Wang. See [LICENSE](LICENSE).
