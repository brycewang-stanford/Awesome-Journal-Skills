# 《统计研究》投稿与复现核查

[English](README.md) · [编辑部官网](https://tjyj.cbpt.cnki.net/portal/journal/portal/client/index) · [官方来源与核验日期](resources/official-source-map.md)

这套技能供**作者核查自己的稿件**。既看统计数字如何得出，也看匿名稿、复现材料和退修说明能否支撑作者准备提交的结论。它不代写论文，不为期刊外审专家生成评审意见。

## 怎么用

在 Awesome Journal Skills 的插件目录里选择 `statistical-research-skills`，或在本地保留整个包，直接打开下表的技能文件。拿不准先查什么时，从 [tjyj-workflow](skills/tjyj-workflow/SKILL.md) 开始。只提供有权使用的材料，优先使用去标识摘要、空白问卷或汇总表。

> 用 tjyj-measurement 核对表 1。旧口径基期是 100，按新口径回算为 112，本期为 119。正文所说“同口径增长 19%”对吗？

应先分开口径变动 12 和可比增量 7，再用 112 作分母，得到 **6.25%**。算对增速不代表回算依据已经核实。[合成算例](resources/worked-examples/bridge.md)提供有误与修正两份 CSV，可在包根目录离线复算：

```sh
python resources/code/check_bridge.py
python -m unittest discover -s resources/code -p "test_bridge.py" -v
```

## 12 个检查入口

| 技能 | 核查环节 | English |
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

## 三个不能混用的口径

1. **正文与全文。** 投稿指南约束正文，官网提供的基本版式还约束全文。分别计数。中文提要的建议区间不能当成硬性拒稿标准，英文对应项也要独立检查。
2. **初投、退修与拟录用。** [数据与程序公告](https://tjyj.cbpt.cnki.net/portal/journal/portal/client/news/f035b8e229d6c0603fc03f6936f5de56)及所附规范应一起读。先查初投时适用的资料要求；收到《论文拟录用通知》后，再核对 10 天内的材料或说明及证明。退修不触发这一时限。能在本地使用数据，不等于有权交给编辑部或对外公开。
3. **作者辅助与外审。** 按[生成式人工智能使用规范](https://tjyj.cbpt.cnki.net/portal/journal/portal/client/news/cf73b1e71b6643f77cf70a52fbe02488)，作者可以做语言润色、规范检查等辅助工作，须自己核实并如实披露。不得让 AI 直接生成选题、假设、框架、核心观点和主体内容，或改写既有研究成果。外审专家不得把审稿论文或外审意见上传公开 AI 平台，也不得直接使用 AI 生成外审意见。

[真实论文示例](resources/exemplars/library.md)用于理解证据类型；[模拟交接案例](resources/worked-examples/handoff.md)用于练习检查流程。期刊要求、工具能查的项目和本包方法建议分开列示，详见[资源说明](resources/README.md)。作者自行决定署名、签署和提交。

[MIT 许可](LICENSE)
