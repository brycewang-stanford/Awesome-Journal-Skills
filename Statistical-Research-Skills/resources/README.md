# 《统计研究》核查资源

| 入口 | 用途 |
|---|---|
| [官方来源与规则](official-source-map.md) | 核读编辑部指南、基本版式、AI 公告和数据规范，区分有效日期、投稿阶段与可自动检查项 |
| [真实论文示例](exemplars/library.md) | 三个编辑部公开摘要，各给一个判断视角；不是对已发表论文的评审 |
| [可比增速算例](worked-examples/bridge.md) | 用同一组基期数据区分范围调整与可比增长 |
| [交接演练](worked-examples/handoff.md) | 匿名初投、退修、拟录用与提供受限数据的差异 |
| [离线脚本与测试](code/README.md) | 只读 CSV，用十进制定点比较检查展示值，含故意写错分母的反例 |

## Why this code, not a generic model kit?

This pack does not vendor a generic causal-regression library. National accounts, design-based survey estimates and calibration each require a different unit, variance procedure and data-access model. Copying a default estimator would imply an identification strategy the author did not supply. The included Python demonstration checks a narrower, reproducible invariant: whether a displayed comparable growth rate uses the restated base. Its numbers are synthetic.

For a permitted empirical implementation, consult [execution-with-mcp](shared/empirical-methods/execution-with-mcp.md) and the [replication playbook](shared/empirical-methods/replication-package.md) for run logs and provenance. These references do not override journal policy, authorize access to restricted material or imply that an external service may process it. No extra software or online tool is required to run the demonstration.

## 规则的边界

源表末尾的 JSON 用于仓库统一预检。正文长度、中文提要建议上限、关键词数、参考文献数和匿名模式可供检查或提示；实际识别受稿件格式限制。字数下限、全文统计、中英文对应、附件权限、AI 使用真实性、提交与收到通知的日期仍须人工核对。公开文件与真实通知如有不同，记录差异并请作者在系统确认，不代签或操作投稿。
