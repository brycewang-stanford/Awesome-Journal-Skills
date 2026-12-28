# Financial Management Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Financial Management Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Financial Management（FM）** 投稿。FM 是 Financial Management Association（FMA）的季刊，由 Wiley 出版，公司金融、投资、银行和市场制度都收。它是综合性的应用金融期刊，编辑想办一本“大家真的会读”的学术刊物，所以除了证据可靠，还要看结论对企业、投资者或监管者有什么用。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 FM 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 公司金融、投资、市场制度和应用性的金融决策。美国以外的样本同样欢迎，只要讲的机制有一般意义 |
| 按什么评 | 编辑列了五条：原创、严谨、切合当下、对实务有用、质量。能引起讨论的新想法比面面俱到更受欢迎 |
| 证据标准 | 识别要可信，但不要求达到 JF、JFE、RFS 的门槛。只加企业和年份固定效应不算解决内生性；交错实施的政策不能只跑 TWFE。除了显著性，还要说清经济量级有多大 |
| 稳健性检验 | 编辑明说，琐碎的稳健性检验分量较轻。每个检验都要针对一种具体的其他解释；换缩尾比例、换控制变量这类表放网络附录，或者删掉 |
| 谁来审 | 双向匿名，稿件要隐去作者身份。编辑的目标是审稿时间中位数 6 到 8 周，直接拒稿的也算在内，所以送外审的稿子可能更久。现任主编是 Michael Goldstein（Babson College）和 Kathleen Kahle（Wake Forest University） |
| 费用 | 投稿费：FMA 会员 250 美元；非会员分两档，Professional 350 美元，PhD 290 美元，都含一年会员资格。编辑直接拒稿的，投稿费扣 100 美元，其余退还，会员费不退。开放获取自愿选择，另付 2,990 美元 |
| 投稿步骤 | 先在 FMA 网站填表付费，再到 Wiley 的 Research Exchange 上传稿件，不要直接去 Wiley。个别官方页面仍写 ScholarOne，以付费后给的链接为准 |
| 格式 | Word 或 PDF；参考文献用 APA 第 6 版；表用罗马数字编号，图用阿拉伯数字，都放在文末。查过的官方页面没有写篇幅、摘要字数、关键词或 JEL 代码 |
| 数据和代码 | 录用后鼓励上传到 Financial Management Dataverse，不强制 |
| 和相近期刊的区别 | 只有公司金融同行感兴趣的，投 Journal of Corporate Finance；贡献主要在方法的，投 JFQA；只讲银行、推不到别处的，投 Journal of Banking & Finance；足以改变领域前沿的，投 JF、JFE 或 RFS。FM 要的是介于其间、各方向都看得进去的扎实结果 |
| 什么稿子会被退 | 做得严谨，但出了小方向没人关心；只是“在已有结果上再加几个控制变量”；把相关关系说成机制；看不出哪个经理人、投资者或监管者会因此改变决定 |

投稿费、主编和政策于 2026-11-24 核对（费用 2026-12-27 复看未变），格式和审稿方式于 2026-12-27 至 28 日核对，其中 Wiley 作者指南读的是 2024 年 6 月的存档页，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。识别要做到什么程度、哪些稿子会被退，以及与其他期刊的比较，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Financial-Management-Skills
/plugin install financial-management-skills
```

手动使用：先打开 [`skills/finman-workflow/SKILL.md`](skills/finman-workflow/SKILL.md)。

## 默认工作流

```text
finman-workflow → finman-topic-selection → finman-literature-positioning → finman-identification → finman-empirical-design → finman-robustness → finman-tables-figures → finman-internet-appendix → finman-writing-style → finman-submission → finman-referee-strategy → finman-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`finman-workflow`](skills/finman-workflow/SKILL.md) | 判断稿子现在卡在选题、识别、图表还是写作上，告诉你下一步用哪个技能 |
| 2 | [`finman-topic-selection`](skills/finman-topic-selection/SKILL.md) | 判断题目是否各方向的金融学者都关心、是否够新，哪位决策者会用到结论 |
| 3 | [`finman-literature-positioning`](skills/finman-literature-positioning/SKILL.md) | 对着最接近的两三篇论文写清新在哪里，不夸大，并说明为什么投 FM |
| 4 | [`finman-identification`](skills/finman-identification/SKILL.md) | 检查因果或经济解释是否可信：企业政策的内生性、交错 DID、弱工具变量、机制证据 |
| 5 | [`finman-empirical-design`](skills/finman-empirical-design/SKILL.md) | 检查样本筛选、变量定义、数据合并、面板结构和标准误的聚类层级 |
| 6 | [`finman-robustness`](skills/finman-robustness/SKILL.md) | 挑出真正需要的稳健性检验，每个对应一种其他解释，其余删掉或放附录 |
| 7 | [`finman-tables-figures`](skills/finman-tables-figures/SKILL.md) | 整理图表，让人几秒钟找到主要结果，并看懂经济量级 |
| 8 | [`finman-internet-appendix`](skills/finman-internet-appendix/SKILL.md) | 决定哪些内容放网络附录，并让每张附表都对应正文的一个说法 |
| 9 | [`finman-writing-style`](skills/finman-writing-style/SKILL.md) | 改摘要、引言和行文：先说发现和它影响谁的决定，再讲方法和数据 |
| 10 | [`finman-submission`](skills/finman-submission/SKILL.md) | 投稿前逐项检查：投稿费档次、FMA 到 Wiley 的步骤、格式和匿名 |
| 11 | [`finman-referee-strategy`](skills/finman-referee-strategy/SKILL.md) | 投稿前替审稿人挑毛病，重点防四条：没意思、该投专业期刊、识别不可信、看不出用处 |
| 12 | [`finman-rebuttal`](skills/finman-rebuttal/SKILL.md) | 收到修改或有条件录用的决定后，先按主编的重点排序，再拟修改计划和回复信 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：复现说明、稳健性检验台账、数据字典和图表核对，以及要对照的 JCF、JBF、JFQA 等刊物
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码：DID、IV、RDD、稳健性检验和制表

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
