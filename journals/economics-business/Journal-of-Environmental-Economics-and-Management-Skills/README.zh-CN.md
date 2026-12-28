# Journal of Environmental Economics and Management Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Environmental Economics and Management Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，给准备投 **Journal of Environmental Economics and Management（JEEM）** 的人用。JEEM 是 Elsevier 的环境与资源经济学专业期刊，登污染与气候、能源、水、渔业和森林、环境管制以及环境价值评估方面的理论和实证论文。它最看重监管者能直接拿去用的数字：一吨排放造成多少损失，居民愿意为干净空气付多少钱，减排要花多少成本。数据碰巧来自环保或新能源行业、讲的却是就业或企业补贴的稿子，应该投别处。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JEEM 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 自然资源和环境的理论与实证论文。不登书评、文献综述和政策简报，也很少登重复研究，或把现成方法套到新案例上的稿子 |
| 什么题目合适 | 把题目里的“环境”“气候”“污染”删掉，论文就立不住，才算 JEEM 的题目。还要有福利或政策上的数字，例如边际损害、支付意愿、减排成本、最优税率 |
| 政策评估 | 管制分批推行时不能只用双向固定效应，要用允许异质效应的估计并画出事件前趋势；评估碳市场等排放权交易，要考虑排放转移到没有管到的地方 |
| 价值评估 | 在 JEEM 和政策评估一样是主流。从房价推算环境价值，要处理人们按环境好坏选择住处和遗漏的周边条件；问卷法（CV、离散选择实验）要做范围检验，并处理假想偏差 |
| 气候研究的分寸 | 用天气波动估出来的是短期冲击，不等于长期气候损害；要谈长期损害，得先讲清人们怎样适应 |
| 标准误 | 污染、天气、土地和房价都有空间相关。审稿人会找 Conley 标准误，而且希望在正文里看到，换几个截断距离结果不变 |
| 审稿 | 双向匿名，作者信息页和匿名稿分开上传；送审的一般至少有两位审稿人。被拒的稿子除非决定信允许，不能再投 |
| 投稿费 | 100 美元，全日制学生 50 美元，直接退稿也不退钱；不收版面费 |
| 篇幅与格式 | 普通论文没有写明字数上限。短文不超过 6000 词（不含图表和附录），图表合计最多 5 个。摘要不超过 250 词，关键词 1 到 7 个，JEL 代码最多 6 个 |
| 数据 | 研究数据要存进合适的数据仓库并在文中引用，不能公开的要说明理由 |
| 和相近期刊的区别 | 最接近的是 JAERE，领域相同，引言里要说清贡献，不要比名气。JAERE 和 Review of Environmental Economics and Policy 是 AERE 的期刊，JEEM 现在不是。其他几家：贡献在一般政策或公共财政，投 AEJ: Economic Policy 或 Journal of Public Economics；只有气候影响的估计、没有经济学分析，更像 Nature Climate Change 的稿子；跨学科、方法多元的研究，投 Ecological Economics |
| 什么稿子会被退 | 同一套做法换一种污染物、换一项管制再跑一遍，说不出前人错在哪里；数据很新，却没有要回答的问题；只估出相关关系就谈福利；环境只是背景 |

投稿费、审稿方式和篇幅是 2026-12-27 核对的，投稿须知读的是 2026 年 3 月的存档，投稿前请看官网现行版本；出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。选题标准以及与其他期刊的比较是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Environmental-Economics-and-Management-Skills
/plugin install jeem-skills
```

手动使用：先打开 [`skills/jeem-workflow/SKILL.md`](skills/jeem-workflow/SKILL.md)。

## 默认工作流

```text
jeem-workflow → jeem-topic-selection → jeem-literature-positioning → jeem-identification → jeem-theory-model → jeem-robustness → jeem-tables-figures → jeem-writing-style → jeem-replication-package → jeem-referee-strategy → jeem-submission → jeem-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`jeem-workflow`](skills/jeem-workflow/SKILL.md) | 看稿子是政策评估、价值评估、气候损害还是资源理论，眼下卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jeem-topic-selection`](skills/jeem-topic-selection/SKILL.md) | 判断环境机制是不是非有不可、有没有监管者能用的数字，也判断适不适合写成 6000 词以内的短文 |
| 3 | [`jeem-literature-positioning`](skills/jeem-literature-positioning/SKILL.md) | 点名最接近的两三篇论文，说清它们哪里有偏差或做不到，这篇怎样改正，避免写成换数据的重复研究 |
| 4 | [`jeem-identification`](skills/jeem-identification/SKILL.md) | 检查管制 DID、排放权市场、天气冲击、房价法、旅行成本法和问卷法，看估出来的是不是福利意义上的量 |
| 5 | [`jeem-theory-model`](skills/jeem-theory-model/SKILL.md) | 写污染控制或资源开采模型，推出可以检验的预测或最优税率、配额；模型没有用处时建议删掉 |
| 6 | [`jeem-robustness`](skills/jeem-robustness/SKILL.md) | 换空间标准误的距离、缓冲区半径、房地产市场范围和天气数据的汇总方式，看损害或支付意愿的估计稳不稳 |
| 7 | [`jeem-tables-figures`](skills/jeem-tables-figures/SKILL.md) | 做处理地区地图、事件研究图、剂量反应曲线和支付意愿分布图，把系数换算成钱 |
| 8 | [`jeem-writing-style`](skills/jeem-writing-style/SKILL.md) | 改开头和摘要，让环境问题、识别办法、福利数字和政策含义一页之内讲清楚，不写成环保宣传 |
| 9 | [`jeem-replication-package`](skills/jeem-replication-package/SKILL.md) | 整理数据和代码，写明卫星、监测站和气象数据的版本，以及地块、水电账单等不能公开的数据怎样申请 |
| 10 | [`jeem-referee-strategy`](skills/jeem-referee-strategy/SKILL.md) | 投稿前预想审稿人会追问什么：居民自选住处、空间相关、排放转移、假想偏差、福利结论说过头，并安排好答复放在哪里 |
| 11 | [`jeem-submission`](skills/jeem-submission/SKILL.md) | 投稿前逐项检查：研究范围、匿名稿和作者信息页、投稿费、摘要和短文限制、数据说明、各项声明 |
| 12 | [`jeem-rebuttal`](skills/jeem-rebuttal/SKILL.md) | 收到决定信后按编辑的重点给意见排序，安排补做的空间、估值或 DID 检验，再写逐条回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 可用的数据库、方法和软件
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，涉及雾霾信息公开与规避行为、可交易许可证、清洁空气的房价估值、气候预期与地价、受管制的开放式资源利用；书目信息已按 DOI 记录核对，引用结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，适合 DID、IV、RDD 类稿子；不含价值评估模型和 Conley 标准误，需要自己补

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
