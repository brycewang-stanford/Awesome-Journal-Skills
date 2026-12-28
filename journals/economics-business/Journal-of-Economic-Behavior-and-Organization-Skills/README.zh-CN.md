# Journal of Economic Behavior and Organization Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Economic Behavior and Organization Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，给准备投 **Journal of Economic Behavior and Organization（JEBO）** 的人用。JEBO 是 Elsevier 的月刊，登行为、实验、组织与制度方面的经济学论文，关心现实中的人和组织怎样做决定，尤其是哪里偏离了完全理性的标准模型。它不挑方法，实验、观测数据、理论和模拟都收；它挑的是机制：论文要说清人为什么这样做，只报告一个显著的处理效应不够。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节；注意投稿费 175 美元，不退还）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JEBO 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 经济决策、组织、行为和经济变迁，理论和实证都收，鼓励受控的实验室实验。常见题目有有限理性、社会偏好、启发式与偏差、学习、制度与组织、演化和多主体模拟 |
| 什么题目合适 | 能写成一句“人们做 X，因为 Y，结果市场或组织出现 Z”，而且去掉数据集的名字这句话仍然成立。Y 必须是论文测到或建模的偏好、信念、经验法则或制度反应，不能只在讨论部分提一下 |
| 实验设计 | 报酬要让被试说真话、出真力；默认不欺骗被试；报告理解测试；说明结果不是被试在迎合实验者；处理组多时做多重检验校正 |
| 观测数据和模拟 | 观测数据除了识别因果，还要另拿证据把估计值和所说的行为渠道连起来。模拟要交代行为规则的依据，做参数扫描，报告随机种子 |
| 对重复研究的态度 | 比综合类顶刊更愿意登重复和小幅扩展，前提是引言里明说这是重复，并讲清新在哪里：换了人群、激励，还是找到了结果失效的条件 |
| 和相近期刊的区别 | 贡献在实验方法本身，投 Experimental Economics；贡献是均衡或机制设计的定理，投 Games and Economic Behavior（该刊编辑 2026 年 8 月辞职、11 月离任，投之前先看现在由谁处理稿件）；主要想给出一个政策效应的估计值，投 Journal of Public Economics；写的是管理学意义上的组织理论，投 Management Science；以心理学为主、经济决策只是陪衬，投 Journal of Economic Psychology |
| 审稿 | 单向匿名：审稿人看得到作者是谁，稿件不用隐去姓名。编辑先筛一遍，送审的一般至少有两位审稿人 |
| 投稿费 | 175 美元，新投稿都要交，交了才处理；不送审直接退稿也不退钱。走 Elsevier 转投服务过来的稿子不再收 |
| 格式 | 摘要不超过 250 词，关键词 1 到 7 个。Highlights 必须交：单独一个可编辑文件，3 到 5 条，每条不超过 85 个字符（含空格）。源文件用 Word 或 LaTeX，不收 PDF |
| 实验说明 | 2024 年 2 月版投稿须知要求把实验说明（原文加英文，附截图或记录表）做成单独一个文件，缺了就退回，不进入编辑评审。现行条文没能读到，待核实，请按仍然有效准备 |
| 数据 | 研究数据要存进合适的数据仓库并在文中引用，不能公开的要说明理由 |
| 什么稿子会被退 | 因果识别做得干净，行为解释却是结论里补上去的；只有一个实验室任务，说不出机制为什么能推广到别处；实验里欺骗被试又不解释；拿重复研究当全新发现 |

投稿费、审稿方式和格式是 2026-12-27 核对的。官网的投稿须知没能直接打开，这些内容读自搜索引擎显示的现行页面，付款前请再看一眼；出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。选题标准以及与其他期刊的比较是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Economic-Behavior-and-Organization-Skills
/plugin install jebo-skills
```

手动使用：先打开 [`skills/jebo-workflow/SKILL.md`](skills/jebo-workflow/SKILL.md)。

## 默认工作流

```text
jebo-workflow → jebo-topic-selection → jebo-literature-positioning → jebo-identification → jebo-theory-model → jebo-robustness → jebo-tables-figures → jebo-writing-style → jebo-replication-package → jebo-referee-strategy → jebo-submission → jebo-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`jebo-workflow`](skills/jebo-workflow/SKILL.md) | 看稿子属于实验、观测数据、理论还是模拟，眼下卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jebo-topic-selection`](skills/jebo-topic-selection/SKILL.md) | 判断行为机制是不是论文的主角，该投 JEBO 还是相近的期刊，并把贡献写成一句“谁、做什么、为什么” |
| 3 | [`jebo-literature-positioning`](skills/jebo-literature-positioning/SKILL.md) | 写清已有研究知道什么、缺什么、这篇补上什么；如果是重复或扩展，教你怎样如实定位 |
| 4 | [`jebo-identification`](skills/jebo-identification/SKILL.md) | 检查实验设计（激励、不欺骗、理解测试、迎合效应）或 DID、IV、RDD 等观测设计，看能不能把所说的行为机制单独识别出来 |
| 5 | [`jebo-theory-model`](skills/jebo-theory-model/SKILL.md) | 决定该用多重的模型，写出理性模型给不出、数据又能推翻的预测；多主体模型也在这里打磨 |
| 6 | [`jebo-robustness`](skills/jebo-robustness/SKILL.md) | 按对结论的威胁安排检验：迎合实验者、多重比较、被试没看懂、样本流失、模拟调参 |
| 7 | [`jebo-tables-figures`](skills/jebo-tables-figures/SKILL.md) | 做处理组对比图、逐轮变化图和分布图，让人不读正文也看得出行为差异 |
| 8 | [`jebo-writing-style`](skills/jebo-writing-style/SKILL.md) | 改引言和摘要，先讲人的行为和机制，再讲方法；让做实验的、做理论的、做组织的都读得懂 |
| 9 | [`jebo-replication-package`](skills/jebo-replication-package/SKILL.md) | 整理实验说明、z-Tree/oTree 程序、原始数据、分析代码和数据说明，让别人能把实验重做一遍 |
| 10 | [`jebo-referee-strategy`](skills/jebo-referee-strategy/SKILL.md) | 投稿前替审稿人挑错：迎合效应、替代机制、能不能推广、为什么投 JEBO，并分清哪些非改不可 |
| 11 | [`jebo-submission`](skills/jebo-submission/SKILL.md) | 投稿前逐项检查：175 美元投稿费、摘要和关键词、Highlights、利益冲突和 AI 使用声明、单独的实验说明文件 |
| 12 | [`jebo-rebuttal`](skills/jebo-rebuttal/SKILL.md) | 收到修改意见后先读编辑信，给意见分类，安排要补的处理组或场次，再写逐条回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 可用的数据库、方法和软件
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，包括 Thaler（1980）和最后通牒博弈实验 Güth 等（1982）；书目信息已按 DOI 记录核对，引用结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，适合用观测数据的稿子；不含 z-Tree/oTree 实验程序

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
