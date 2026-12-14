# Resources for 《计量经济学报》 / China Journal of Econometrics

Start with the [source map](official-source-map.md). **S1** is journal scope, **S2** the submission guide and **S3** the AIGC policy. Method-specific checks are the pack's recommendations, not additional editorial conditions.

| 资源 | 用途与边界 |
|---|---|
| [公开刊例](exemplars/library.md) | 由公开题录和摘要选取的不同研究路径；不含稿件全文 |
| [合成诊断案例](worked-examples/README.md) | 模拟失败与预测时间泄漏各一例，含对照输入、预期读数及作者自查问题 |
| [本地工具与测试](code/README.md) | 纯 Python 核对现有汇总数和发布时间，不读取、上传或撰写稿件 |
| [数据复现建议](shared/empirical-methods/replication-package.md) | 区分数据许可、派生文件和复核入口 |
| [模拟核查表](shared/econometrics-methods/simulation-and-replication-checklist.md) | 记录随机种子、失败率、有效分母与实验范围 |
| [执行手册](shared/empirical-methods/execution-with-mcp.md) | 仅供有权执行的非核心数据处理；不因具有外部工具接口就传送稿件 |

This pack does not vendor a generic estimator kit. A policy intervention, an asymptotic theorem and a literature survey do not share a valid regression template. Instead, the included [audit utility](code/audit.py) and [tests](code/test_audit.py) inspect two common, falsifiable accounting conditions. They do not generate key empirical findings, replace an author's proof, verify a claim of causation or clear a submission. Shared methods are optional references; **the journal’s restrictions prevail over any broader workflow in those documents.**

公共生成式 AI 平台上只使用公开来源、虚构案例或空白表。请作者按期刊要求留存非核心工具使用情况及相关截图，在投稿时如实书面说明。不要提交投审稿内容用于演示。
