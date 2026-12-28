# Statistical Research · 《统计研究》

[简体中文](README.zh-CN.md) · [Official journal site](https://tjyj.cbpt.cnki.net/portal/journal/portal/client/index) · [Dated source map](resources/official-source-map.md)

Twelve author-side skills for China's **Statistical Research** (《统计研究》). Check an existing manuscript from the statistical definition behind a number to the files needed to reproduce it. The pack focuses on official statistics, national accounts, sample surveys, inference and numerical studies. It is not a general-purpose drafting assistant or a tool for external referees.

## Start with a decision

Open [tjyj-workflow](skills/tjyj-workflow/SKILL.md) or name one skill directly. For a plugin installation, select `statistical-research-skills` from the Awesome Journal Skills marketplace. In a checkout, open the linked `SKILL.md` and retain the adjacent `resources` tree. Use only material you are authorized to process.

> Use tjyj-measurement on my table. The baseline is 100 in the old classification and 112 after restatement. The current value is 119. Is “19% comparable growth” supported?

The response should distinguish a **12-unit scope change** from a **7-unit increase** on the new basis. Comparable growth is **6.25%**, conditional on the restatement. The [worked example](resources/worked-examples/bridge.md) includes two replayable CSVs and a deliberately wrong calculation. No research data or network connection is needed.

```sh
python resources/code/check_bridge.py
python -m unittest discover -s resources/code -p "test_bridge.py" -v
```

## Choose a skill

| Skill | 中文 | Decision |
|---|---|---|
| [tjyj-workflow](skills/tjyj-workflow/SKILL.md) | 稿件分流 | Stage and role routing |
| [tjyj-fit](skills/tjyj-fit/SKILL.md) | 刊物定位 | Venue fit |
| [tjyj-measurement](skills/tjyj-measurement/SKILL.md) | 核算口径 | Accounting and measurement |
| [tjyj-survey](skills/tjyj-survey/SKILL.md) | 调查与权重 | Survey evidence |
| [tjyj-inference](skills/tjyj-inference/SKILL.md) | 结论与推断 | Claim and inference audit |
| [tjyj-simulation](skills/tjyj-simulation/SKILL.md) | 模拟与校准 | Simulation and calibration |
| [tjyj-display](skills/tjyj-display/SKILL.md) | 图表与附件 | Exhibits and supplements |
| [tjyj-anonymity](skills/tjyj-anonymity/SKILL.md) | 匿名初投 | Blind submission |
| [tjyj-submission](skills/tjyj-submission/SKILL.md) | 版式与投稿 | Style and submission |
| [tjyj-ai-disclosure](skills/tjyj-ai-disclosure/SKILL.md) | AI 使用边界 | AI rules and disclosure |
| [tjyj-replication](skills/tjyj-replication/SKILL.md) | 复现材料 | Replication handoff |
| [tjyj-revision](skills/tjyj-revision/SKILL.md) | 退修与拟录用 | Revision and provisional acceptance |

## What the pack will not infer

- The submission guide caps body length while the linked layout file also caps the complete article. Count both. Automated preflight cannot resolve this distinction or compare both languages.
- The [data announcement](https://tjyj.cbpt.cnki.net/portal/journal/portal/client/news/f035b8e229d6c0603fc03f6936f5de56) and its specification require a stage-aware check. Inspect applicable **initial** attachment requirements, then the **ten-day response after receipt of a proposed-acceptance notice**. A revision request is not that notice. A license to analyze data need not permit sharing it.
- The [AI policy](https://tjyj.cbpt.cnki.net/portal/journal/portal/client/news/cf73b1e71b6643f77cf70a52fbe02488) permits assistance such as language and standards checks subject to verification and disclosure. Do not use these skills to generate the research topic, hypotheses, framework, central arguments or main text, or to generate external review opinions. Do not submit confidential review materials.
- Examples are teaching aids, not acceptance predictions. [Published exemplars](resources/exemplars/library.md) are distinct from the [synthetic workflow](resources/worked-examples/handoff.md). The author controls decisions, declarations and any uploads.

[Resources](resources/README.md) · [MIT license](LICENSE)
