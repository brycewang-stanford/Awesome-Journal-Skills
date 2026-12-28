# Journal of Law, Economics, and Organization Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Law, Economics, and Organization Skills 封面"></p>

[English](README.md) | 简体中文

面向 **Journal of Law, Economics, and Organization（JLEO）** 投稿的 12 个 agent skills。JLEO 由 Oliver Williamson 和 Jerry Mashaw 于 1985 年创办，牛津大学出版社出版，一年三期。它研究制度和组织：企业边界划在哪里，合同为什么这样写，法院、议会和监管机构怎样运转。交易成本经济学、企业理论和实证政治经济学（positive political economy）是它的老本行，理论文章和实证文章都发。这套技能帮你判断稿子有没有真正讲清一个组织或制度，再一路做到投稿和返修。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 JLEO 单独做一套技能？

最容易投错的，是“某项法律影响了某个市场结果”这一类文章。JLEO 的审稿人会追问：你解释的是哪个组织或制度，它为什么是这个样子？

| 看哪一点 | JLEO 的情况 |
|----------|-------------|
| 研究对象 | 必须有一个具体的组织或制度，如企业边界、合同形式、层级、委员会、法院、官僚机构。官网对“组织”理解得很宽，政治学、心理学和社会学的角度也收 |
| 机制 | 要能一句话说清是哪一种：节约交易成本、敲竹杠（hold-up）、剩余控制权、代理问题、可信承诺，还是分权制衡。只说“X 影响 Y”不够 |
| 实证的难处 | 治理形式往往是当事人自己选的。直接拿一体化企业和市场交易相比，测出来的可能只是哪类交易会选一体化。改革往往是形势变了才推出的，时点要证明外生；靠法官分案识别的，要拿平衡性检验说明分案近似随机 |
| 理论的要求 | 假设要能从所写的制度里找到理由，比较静态要给出光凭直觉想不到的预测。只多了一套符号的模型，审稿人会直接指出来 |
| 与 Journal of Law and Economics 的区别 | 那边看规则对价格、竞争、犯罪等结果的影响；这边看治理结构和制度本身。同一份法院改革数据，写“投资增加了多少”更像那边的文章，写“专门法庭省下了哪类纠纷的交易成本”才像这边的 |
| 与其他邻刊的区别 | Journal of Legal Studies 更容得下法理讨论；American Law and Economics Review 的法经济学题目更杂；Organization Science 走管理学和社会学路子，讲身份、文化和行为，这里讲激励、合同和交易成本 |
| 容易被退的稿子 | 贴着“法经济学”标签的一般应用微观文章；没有对应任何真实机构的政治经济学模型；只有“首次研究某国某行业”这一条贡献的文章 |
| 审稿、费用与声明 | 双向匿名。投稿页没讲怎么匿名，作者名、致谢和会暴露身份的自引要自己删。新稿收 100 美元，不退；受邀修改不收；作者全部来自牛津大学出版社 A、B 类名单国家的免交。用了生成式 AI 的，按出版社的统一规定，初次投稿时就要在投稿信和致谢里说明；只改拼写语法、只整理参考文献格式的不用 |
| 格式 | 走 Editorial Express，只收 PDF。摘要不超过 150 词，要给 JEL 代码。看过的官方页面没有写篇幅上限 |
| 数据 | 公开数据、程序和日志是定量论文的发表条件。官网两段话对时限说法不一：一段说发表后 3 年内，一段说发表之前。按严的准备，并向编辑部问清楚。数据涉密或专有的，投稿时就要告诉编辑，理由充分可以申请豁免 |

对证据的要求、与邻刊的区别、哪些稿子容易被退，是本包的判断，不是期刊的官方说法。可选的开放获取要另外收费，金额待核实。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Law-Economics-and-Organization-Skills
/plugin install jleo-skills
```

手动使用：先打开 [`skills/jleo-workflow/SKILL.md`](skills/jleo-workflow/SKILL.md)。

## 默认工作流

```text
jleo-workflow → jleo-topic-selection → jleo-literature-positioning → jleo-identification → jleo-theory-model → jleo-robustness → jleo-tables-figures → jleo-writing-style → jleo-replication-package → jleo-referee-strategy → jleo-submission → jleo-rebuttal
```

## 技能列表

| # | Skill | 作用 |
|---|-------|------|
| 1 | [`jleo-workflow`](skills/jleo-workflow/SKILL.md) | 分清是政治经济学模型、治理形式实证、合同理论还是制度改革，找出最先要补的一步，转到对应的技能 |
| 2 | [`jleo-topic-selection`](skills/jleo-topic-selection/SKILL.md) | 检查题目里有没有真正的组织或制度；没有的，指出该改投 JLE、Organization Science 还是别的刊 |
| 3 | [`jleo-literature-positioning`](skills/jleo-literature-positioning/SKILL.md) | 说清文章接的是交易成本、企业理论、政治经济学还是制度与增长的哪场讨论，比最近的几篇多了什么 |
| 4 | [`jleo-identification`](skills/jleo-identification/SKILL.md) | 处理治理形式自选、改革时点内生、案件和法官分配是否随机等识别问题 |
| 5 | [`jleo-theory-model`](skills/jleo-theory-model/SKILL.md) | 搭建或精简交易成本、不完全合同、委托代理和政治代理模型，让它给出可检验的预测 |
| 6 | [`jleo-robustness`](skills/jleo-robustness/SKILL.md) | 按威胁安排稳健性检验：选择偏误、制度变量测不准、别的机制也能解释、聚类太少 |
| 7 | [`jleo-tables-figures`](skills/jleo-tables-figures/SKILL.md) | 改图表，让读者不看正文也能看出两种治理形式或制度的差别 |
| 8 | [`jleo-writing-style`](skills/jleo-writing-style/SKILL.md) | 改引言和摘要：开头先提出这个制度让人不解的地方，前两段点明机制 |
| 9 | [`jleo-replication-package`](skills/jleo-replication-package/SKILL.md) | 整理数据和代码，重点写明法院记录、合同、立法资料是怎样手工编码的 |
| 10 | [`jleo-referee-strategy`](skills/jleo-referee-strategy/SKILL.md) | 投稿前先按制度经济学审稿人的眼光挑一遍毛病，如治理形式自选、模型没有新预测，能补的先补 |
| 11 | [`jleo-submission`](skills/jleo-submission/SKILL.md) | 上传 Editorial Express 前核对匿名、摘要、费用、声明和数据要求 |
| 12 | [`jleo-rebuttal`](skills/jleo-rebuttal/SKILL.md) | 收到审稿意见后，先解决机制和内生性这类要害问题，再逐条写回复信 |

## 资源

- [`resources/README.md`](resources/README.md) — 资源目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 投稿规则的官方出处、核验日期和尚未查实的事项
- [`resources/external_tools.md`](resources/external_tools.md) — 写作和复现时用得上的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 引言改写前后对照（虚构例子）
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 本刊真实论文，如 Holmstrom 和 Milgrom（1991）的多任务代理模型，书目信息已核对
- [`resources/code/`](resources/code/) — Stata 与 Python 实证代码模板，含 DID、IV、断点回归和稳健性检验；纯理论稿用不上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
