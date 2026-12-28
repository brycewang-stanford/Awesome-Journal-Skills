# Journal of Health Economics Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Health Economics Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，给准备投 **Journal of Health Economics（JHE）** 的人用。JHE 是 Elsevier 的卫生经济学专业期刊，关心健康和医疗的价值、生产与分配，题目从医疗保险、医生和医院的激励，到吸烟肥胖、健康与人力资本。它既要干净的因果识别，也要作者真懂所研究的保险项目和支付制度。直接退稿的比例很高，约四分之三；用了健康数据、讲的却是税收或劳动供给的稿子，不必投这里。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 JHE 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 健康或医疗的价值、生产与分配：保险设计与需求、医疗机构的支付与激励、医疗市场竞争、药品与医疗技术、健康行为、健康与教育和收入的关系、卫生政策。结论要在一地一国之外也有意义 |
| 一般不登 | 评论、（系统）综述、疾病成本研究，常规的成本效果、效率或离散选择分析，时间序列分析，没有经济学内容的流行病学研究 |
| 什么题目合适 | 推动结果的必须是医疗体系里的机制。所得税变动影响买保险，是公共财政题目；价格变动改变了哪些人参保，从而改变风险池，才是 JHE 的题目 |
| 先处理选择问题 | 谁参保、谁就诊、谁留在样本里都不是随机的。参保效应里混着新参保、挤出原有保险和道德风险，要分开讲；分不开就给出上下界 |
| 政策变化不等于外生 | 同期有没有别的改革，有没有提前反应，各州执行有没有差别，都要在制度背景里交代。各州分批推行时要用允许异质效应的 DID；州的数目少，就用 wild cluster bootstrap |
| 结论的分寸 | 就诊多了或参保多了，不等于福利提高了；要谈福利，得有需求和成本的模型。医疗支出偏态严重、零值多，不能直接对取对数后的支出做 OLS 了事 |
| 审稿 | 单向匿名，审稿人看得到作者，稿件不必隐去姓名；送审的一般至少有两位审稿人 |
| 录用难度 | 每年约 1200 篇投稿，约 6% 发表，约 75% 直接退稿。被拒的稿子除非决定信列出条件，不能再投 |
| 篇幅与格式 | 长短不限，鼓励短文。摘要不超过 250 词，关键词 1 到 7 个。Highlights 是否必交、JEL 代码要几个：待核实，建议都备好 |
| 数据与代码 | 2026 年 5 月 6 日起要求提高：每篇投稿都要附数据可得性声明；实证论文录用后要交复现材料，代码必须公开，数据不能公开的要写明原因 |
| 和相近期刊的区别 | 偏美国卫生政策的描述和评估，看 American Journal of Health Economics，JHE 更愿意登保险和医疗机构的结构模型；机制是税收、转移支付，投 Journal of Public Economics；偏方法和测量，看 Health Economics；写给各领域的政策读者，看 AEJ: Economic Policy |
| 什么稿子会被退 | 换一份数据重估一个大家都知道的参保效应或道德风险；把使用量的变化说成福利；制度细节写错；健康只是众多结果变量中的一个 |

审稿方式、录用数据和数据政策是 2026-12-27 核对的，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。读到的官方页面没有提投稿费，但现行投稿须知没能打开确认。能不能申诉，官方文字前后不一，不要指望。选题标准以及与其他期刊的比较是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Health-Economics-Skills
/plugin install jhe-skills
```

手动使用：先打开 [`skills/jhe-workflow/SKILL.md`](skills/jhe-workflow/SKILL.md)。

## 默认工作流

```text
jhe-workflow → jhe-topic-selection → jhe-literature-positioning → jhe-identification → jhe-theory-model → jhe-robustness → jhe-tables-figures → jhe-writing-style → jhe-replication-package → jhe-referee-strategy → jhe-submission → jhe-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`jhe-workflow`](skills/jhe-workflow/SKILL.md) | 看稿子是参保扩面、支付改革、健康行为、保险需求模型还是医疗技术，眼下卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`jhe-topic-selection`](skills/jhe-topic-selection/SKILL.md) | 判断论文是不是真正的卫生经济学，还是公共财政或劳动经济学用了健康数据，并建议该投哪里 |
| 3 | [`jhe-literature-positioning`](skills/jhe-literature-positioning/SKILL.md) | 把贡献放到保险、医疗机构激励、健康行为等具体文献里去写，说清卫生经济学家还不知道什么 |
| 4 | [`jhe-identification`](skills/jhe-identification/SKILL.md) | 检查医保政策 DID、参保选择、资格断点（如 65 岁）、工具变量和结构模型，排除同期改革的干扰 |
| 5 | [`jhe-theory-model`](skills/jhe-theory-model/SKILL.md) | 选用保险需求与选择、道德风险或医疗机构激励的模型来解释估计值、做反事实，并核对模型合不合实际制度 |
| 6 | [`jhe-robustness`](skills/jhe-robustness/SKILL.md) | 按威胁安排检验：参保选择、同期改革、支出偏态、州数太少、多个健康结果，看估计值的大小动不动 |
| 7 | [`jhe-tables-figures`](skills/jhe-tables-figures/SKILL.md) | 做主结果表、制度背景表、支出分布图和事件研究图，让人很快找到政策效应 |
| 8 | [`jhe-writing-style`](skills/jhe-writing-style/SKILL.md) | 改摘要、引言和制度背景一节，先讲政策问题，再讲识别和数字，不把就诊增加写成福利改善 |
| 9 | [`jhe-replication-package`](skills/jhe-replication-package/SKILL.md) | 写数据可得性声明，整理代码；理赔、病历等受限数据写清怎样申请、多久、多少钱 |
| 10 | [`jhe-referee-strategy`](skills/jhe-referee-strategy/SKILL.md) | 投稿前预想卫生经济学审稿人的质疑：样本选择、同期改革、福利结论过头、为什么不投相近期刊 |
| 11 | [`jhe-submission`](skills/jhe-submission/SKILL.md) | 投稿前逐项检查：摘要和关键词、利益冲突和 AI 使用声明、必交的数据可得性声明，不必匿名 |
| 12 | [`jhe-rebuttal`](skills/jhe-rebuttal/SKILL.md) | 收到决定信后按编辑的重点给意见分类，补做选择或同期改革的检验，写逐条回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 可用的数据库、方法和软件
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，涉及医生的多任务激励、自付费用的表述方式、医疗机构挑选病人、替代支付模式、基因检测与保险；书目信息已按 DOI 记录核对，引用结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码，有 DID、IV、RDD 和少聚类推断等模板；不含处理医疗支出偏态的两部分模型

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
