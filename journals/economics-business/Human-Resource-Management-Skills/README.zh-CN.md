# Human Resource Management Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Human Resource Management Skills 封面"></p>

[English](README.md) | 简体中文

这里的 12 个技能（agent skills）用来准备投给 **Human Resource Management（HRM）** 的稿子。这本 Wiley 旗下的美国期刊研究企业怎样设计和执行人力资源管理，员工怎样感受它，对个人和组织又有什么结果。它最特别的一条是双重门槛：文章既要推进学术文献，又要说清楚对用工政策或人力资源实践的含义，缺哪一半都可能在主编那里就被退回。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 HRM 单独准备

先认准刊名。Human Resource Management Journal（HRMJ）是 Wiley 的另一本期刊，与英国 CIPD 有渊源，更重批判视角和雇佣关系，不要投错。

| 方面 | 具体情况 |
|------|----------|
| 选题 | 人力资源的做法、制度、雇佣关系、人才管理及其结果，个体、团队、企业或跨层都可以；定量、质性、元分析和批判性综述都收。动笔前先问：如果我是对的，谁的哪个人事决定会改变？ |
| 学术贡献 | 理论、实证或方法上至少推进一步。“首次在某国某行业研究”不够 |
| 实践含义 | 要具体到哪种做法、对谁有效、在什么条件下、效果多大。“管理者应当重视某某”这种套话，审稿人一眼就看得出来 |
| 问卷研究 | 自变量和结果最好来自不同的人、不同的时间；共同方法偏差要在设计时就防住，事后补一个 Harman 检验只能算补充，挡不住质疑 |
| 跨层研究 | 把个人评分汇总成单位变量，要报告 r_wg 和 ICC；员工嵌套在单位里，就不能直接用 OLS |
| 企业绩效研究 | 企业采用高绩效工作系统是自己选的，内生性必须处理，例如用面板固定效应、DID 或工具变量 |
| 常见的退稿 | 严谨但没有实践含义的微观心理研究；切题但没有学术推进的管理随笔；只有一次横截面自评数据，却写成因果结论 |
| 审稿方式 | 双盲，标题页单独上传。主编先判断值不值得送审 |
| 篇幅 | Original Article 约 10,000–12,000 词，参考文献、图表和附录不算；作者指南只列了这一种文章类型。摘要用非结构式，最多 200 词 |
| 必备材料 | 数据可得性声明、IRB 声明和 ORCID；数据集在别的研究里用过，另附数据透明度表。参考文献用 APA 格式 |
| 投稿与费用 | 走 Wiley Research Exchange，不是 ScholarOne。开放获取自愿选择，Wiley 2026 年 12 月 23 日价目表为 USD 4,360 / GBP 2,860 / EUR 3,650 |

上表的审稿、篇幅、材料和费用出自 Wiley 官方页面（作者指南读的是搜索引擎渲染的版本和 2024 年存档），从“选题”到“常见的退稿”这几行主要是本包的归纳。下面与邻近期刊的比较，也是本包的判断：

| 期刊 | 它的重心 | 想投 HRM，文章要补什么 |
|------|----------|------------------------|
| Human Resource Management Journal | 批判视角、欧洲传统、雇佣关系及其情境 | 落到人力资源制度的设计和可以测量的结果 |
| Personnel Psychology | 选拔、绩效、个体差异的微观研究 | 把个体效应连到人力资源制度、单位或企业 |
| Journal of Applied Psychology | 个体层面的心理机制 | 让人力资源做法成为原因，而不只是一种心理状态 |
| Academy of Management Journal | 更宽的管理理论检验 | 除了延伸理论，还要有对实践或政策的含义 |
| Journal of Management | 更宽的战略与组织行为研究，也发综述 | 始终以人力资源制度或雇佣关系为中心 |

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Human-Resource-Management-Skills
/plugin install human-resource-management-skills
```

手动使用：先打开 [`skills/hrm-workflow/SKILL.md`](skills/hrm-workflow/SKILL.md)。

## 默认工作流

```text
hrm-workflow → hrm-topic-selection → hrm-theory-development → hrm-literature-positioning → hrm-methods → hrm-data-analysis → hrm-contribution-framing → hrm-tables-figures → hrm-writing-style → hrm-submission → hrm-review-process → hrm-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`hrm-workflow`](skills/hrm-workflow/SKILL.md) | 判断稿子现在卡在哪一步，告诉你接下来用哪个技能 |
| 2 | [`hrm-topic-selection`](skills/hrm-topic-selection/SKILL.md) | 检查题目能不能同时过学术和实践两道门槛，并排除其实该投 HRMJ 或 Personnel Psychology 的情况 |
| 3 | [`hrm-theory-development`](skills/hrm-theory-development/SKILL.md) | 用 AMO、人力资源系统强度、社会交换等理论打开“人力资源到绩效”的黑箱，在看到结果之前写好假设 |
| 4 | [`hrm-literature-positioning`](skills/hrm-literature-positioning/SKILL.md) | 找准要加入的那场讨论和两到四篇关键文献，写清楚为什么投 HRM 而不是 HRMJ 或 JAP |
| 5 | [`hrm-methods`](skills/hrm-methods/SKILL.md) | 设计多来源、多时点、多层的研究，提前防住共同方法偏差和制度采用的内生性 |
| 6 | [`hrm-data-analysis`](skills/hrm-data-analysis/SKILL.md) | 跑多层模型、结构方程、中介与调节，交代数据聚合的依据；质性研究则整理编码过程 |
| 7 | [`hrm-contribution-framing`](skills/hrm-contribution-framing/SKILL.md) | 把贡献写成两句话：学术上推进了什么，哪个人事决定该怎么改 |
| 8 | [`hrm-tables-figures`](skills/hrm-tables-figures/SKILL.md) | 做带信度的相关系数表、逐步加入变量的回归表、交互作用图和理论模型图 |
| 9 | [`hrm-writing-style`](skills/hrm-writing-style/SKILL.md) | 让学者和从业者都读得懂，在头两页和摘要里把两重贡献都写出来 |
| 10 | [`hrm-submission`](skills/hrm-submission/SKILL.md) | 投稿前检查：匿名主文件与标题页、APA 格式、数据与 IRB 声明、ORCID、Research Exchange |
| 11 | [`hrm-review-process`](skills/hrm-review-process/SKILL.md) | 说明主编初筛、双盲外审和多轮修改是怎么回事，教你从决定信里读出编辑最在意的事 |
| 12 | [`hrm-rebuttal`](skills/hrm-rebuttal/SKILL.md) | 改完后逐条回复审稿人，应对共同方法偏差、内生性和“实践含义在哪”这类常见意见 |

## 资源

- [`resources/README.md`](resources/README.md)：资源目录，说明各文件的用途
- [`resources/official-source-map.md`](resources/official-source-map.md)：查过的官方页面、核验日期、确认的规则，以及仍未确认的事项
- [`resources/external_tools.md`](resources/external_tools.md)：准备稿件时用得上的工具和方法提示
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)：一段引言改写前后的对照（例子是虚构的）
- [`resources/exemplars/library.md`](resources/exemplars/library.md)：五篇已核对题录的 HRM 论文，按主题排列，引用前请自己读原文
- [`resources/code/`](resources/code/)：双重差分、工具变量、断点回归、DML 等 Stata 和 Python 代码模板，适合检验人力资源做法的因果效应

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
