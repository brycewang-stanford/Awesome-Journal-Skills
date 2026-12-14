---
name: tjyj-fit
description: "Use when assessing whether an existing question, draft or abstract fits 《统计研究》 (Statistical Research). Identify the statistical object, source of error and evidence of improvement without inventing a research topic, hypothesis or empirical result for the author."
---

# 《统计研究》 · 刊物定位 | Venue fit

Read the author’s own statement of the contribution before judging fit. Do not propose a topic, research hypothesis, framework or core argument on the author's behalf. This boundary follows [the AI notice](../../resources/official-source-map.md), not a preference for a particular method.

## What is the statistical work?

The journal’s [scope](../../resources/official-source-map.md) covers official statistics, national accounting, new methods, innovative uses of statistics, economic and social applications, and historical or disciplinary work. A new estimator is not a universal admission requirement. Neither is an application valuable here simply because it includes a regression.

Extract answers already present in the manuscript:

1. **Object.** What is counted, estimated or interpreted? Name the statistical unit, target population, period and quantity. For a history paper identify the classification, institution or statistical practice and the records used.
2. **Difficulty.** What makes the old number, interpretation or comparison inadequate? Locate evidence of a measurement change, coverage gap, inferential limitation or unresolved conceptual distinction. Do not fill in missing evidence from the paper’s motivation.
3. **Contribution.** What changes for a user of the statistic? Distinguish a new economic finding from a new way to construct or interpret a series. Either may be supportable. Look for a comparison on the same data basis.
4. **Test.** Where can a skeptical reader see the change and its limits? A worked reconciliation can do more for a conceptual accounts paper than an unrelated significance test.

## Match checks to the evidence offered

- **National accounts.** Read the definition and a borderline transaction together. Look for treatment of own-account production, valuation, overlap and consequences for reported totals. Route to [measurement](../tjyj-measurement/SKILL.md) if the aggregate cannot be reconciled.
- **Survey indicator.** Ask whether observed response categories measure the object the paper names. Locate evidence on differences between respondents and the frame; an apparent gain in fitting the same survey scores is not external validation. See [survey](../tjyj-survey/SKILL.md).
- **Methods paper.** Identify the condition under which the claimed improvement holds. A proof for independent sampling does not establish performance in a clustered design. Use [simulation](../tjyj-simulation/SKILL.md) for finite-sample checks.
- **Application.** Identify whether the reported statistic describes a distribution, predicts an outcome or attributes an effect. Test the conclusion against the available comparison using [inference](../tjyj-inference/SKILL.md).
- **Institutional or historical study.** Inspect contemporaneous definitions and provenance. Do not impose Monte Carlo tables or modern classification categories retrospectively.

## Calibrate the judgment

Compare at most two [published examples](../../resources/exemplars/library.md) by the role of the evidence, not title similarity. If a draft uses an industry index as an unexamined control, contrast that role with a paper that checks how an index measures its construct. This difference describes the submission; it cannot predict rejection. Do not present a selected example, an annual call or this checklist as an editorial rule.

Return **fit supported**, **fit depends on missing evidence**, or **different readership worth considering**, with two pinpoint references to the author’s material and one fact that could change the judgment. Example: “已有表 1 界定调查对象，但预测比较只见样本内拟合；无法据此确认对未来监测的价值。” If only an abstract is available, say what cannot be judged. Never turn a missing justification into an invented result.

## Worked screen: evidence beats a title match

```text
Synthetic submission: a monthly monitoring dashboard.
Evidence supplied: five years of final revised data and one fitted line.
Claim supplied: the dashboard gave earlier warnings than the public series.
Check: locate dated first releases for both series and the warning criterion.
Decision: the monitoring problem fits the scope; the claimed lead is unverified.
Next input: an archive of release dates, not another fitted chart.
If archived data exist, compare like-for-like dates. If not, flag the timing
claim even if the dashboard tracks the revised series almost perfectly.
```
