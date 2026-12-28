# Entrepreneurship Theory and Practice Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Entrepreneurship Theory and Practice Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你给 **Entrepreneurship Theory and Practice（ETP）** 投稿。ETP 是 SAGE 出版的创业研究双月刊，收定量、定性和概念性论文，也收短篇的 Research Briefs。它要的是创业理论上的贡献：论文讲的机制必须是创业活动特有的。样本里全是初创企业，讲的却是一般管理或公司金融的道理，在这里很难过初审。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 ETP 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 创业机会、新企业创建、创始团队、创业融资、创业生态和家族企业。家族企业是本刊的老强项，写这个题目绕不开社会情感财富（SEW）的文献 |
| 理论要求 | 作者指南要求发展、检验或拓展创业理论。可以这样自查：把“创始人、新企业”换成“经理、成熟企业”，研究问题如果照样成立，就还不是创业研究 |
| 要不要写实践启示 | 作者指南没有要求。本包建议写，但要从机制里推出来，说清创始人、投资人或家族企业接班人该改变什么做法；套话不如不写 |
| 证据标准 | 不偏好某一种方法，但审稿人会追问创业研究的老问题：谁会选择创业（选择偏差）、失败的企业在不在样本里（幸存者偏差）、先后顺序能否支持因果或过程的说法、效果逻辑（effectuation）和 SEW 这类构念量得准不准 |
| 审稿 | 双向匿名。编辑部自己找审稿人，不接受作者推荐；至少有两份独立意见才会给修改或录用。作者指南称录用率不到 10%（2025 年 6 月存档页） |
| 篇幅和格式 | 研究论文一般不超过 40 页，表格和参考文献都算在内，双倍行距、12 号 Times New Roman。摘要 100 词，不合要求不予考虑；关键词 2 到 5 个；参考文献用 APA。Research Briefs 的页数，官方页面有 20 页（不含表格和参考文献）和 25 页两种说法。伦理、利益冲突、资助、数据可得性等声明写在标题页上，不适用的写 Not applicable，不能删掉小标题；投稿作者要有 ORCID |
| 同一数据集多篇论文 | 要在投稿信里交代用同一数据做过和正在做的所有文章，并附表比较研究问题、理论、变量和样本 |
| 费用 | 投稿和发表都不收费；自愿选择 Sage Choice 开放获取才付费，本刊的具体金额没有查到 |
| 主编 | SAGE 编委会页面仍列 Johan Wiklund（Syracuse University），但他已在 2026 年 7 月号的社论里告别，继任者尚未查到。写投稿信前先看编委会页面 |
| 和相近期刊的区别 | Journal of Business Venturing 在方法和写法上放得更宽，跨学科色彩更浓；Strategic Entrepreneurship Journal 讲创业企业的战略和竞争优势；创业只是背景、理论属于一般管理的，投 Academy of Management Journal；以创新体系、研发和政策为主的，投 Research Policy |
| 什么稿子会被退 | 只拿初创企业当样本的战略或金融论文；只会说“现有研究很少关注”的稿子；用一次横截面问卷谈创业过程；作者身份没有隐去 |

审稿规则、篇幅格式、费用和主编情况于 2026-12-27 核对，其中作者指南全文读的是 2025 年 6 月的存档页，出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。审稿人爱追问什么、哪些稿子会被退，以及与其他期刊的比较，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Entrepreneurship-Theory-and-Practice-Skills
/plugin install entrepreneurship-theory-and-practice-skills
```

手动使用：先打开 [`skills/etp-workflow/SKILL.md`](skills/etp-workflow/SKILL.md)。

## 默认工作流

```text
etp-workflow → etp-topic-selection → etp-theory-development → etp-literature-positioning → etp-methods → etp-data-analysis → etp-contribution-framing → etp-tables-figures → etp-writing-style → etp-submission → etp-review-process → etp-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`etp-workflow`](skills/etp-workflow/SKILL.md) | 判断稿子现在卡在理论、设计、分析还是写作上，告诉你下一步用哪个技能 |
| 2 | [`etp-topic-selection`](skills/etp-topic-selection/SKILL.md) | 判断问题是不是真正的创业问题，适合 ETP，还是该投 JBV、SEJ 或 AMJ |
| 3 | [`etp-theory-development`](skills/etp-theory-development/SKILL.md) | 从创业机会、效果逻辑、拼凑（bricolage）、创业者身份、SEW 等理论出发，建立创业特有的机制和边界条件 |
| 4 | [`etp-literature-positioning`](skills/etp-literature-positioning/SKILL.md) | 找准要加入的那场创业研究讨论，说明你是拓展、限定、调和还是推翻已有看法 |
| 5 | [`etp-methods`](skills/etp-methods/SKILL.md) | 按研究问题选设计，处理谁会创业、谁活了下来、创业过程能否观察到这几个问题 |
| 6 | [`etp-data-analysis`](skills/etp-data-analysis/SKILL.md) | 做估计并为它辩护：事件史、结构方程、内生性处理，以及定性编码的严谨性 |
| 7 | [`etp-contribution-framing`](skills/etp-contribution-framing/SKILL.md) | 把贡献写成两句互相对应的话：理论上改变了什么，实践上谁该怎么做 |
| 8 | [`etp-tables-figures`](skills/etp-tables-figures/SKILL.md) | 按 APA 格式做结果表和机制图；定性论文做 Gioia 数据结构图 |
| 9 | [`etp-writing-style`](skills/etp-writing-style/SKILL.md) | 改引言、摘要和正文，让创业现象具体可见，把 100 词的摘要用在贡献上 |
| 10 | [`etp-submission`](skills/etp-submission/SKILL.md) | 投稿前逐项检查：页数、匿名、APA、文章类型、声明和同一数据集的说明 |
| 11 | [`etp-review-process`](skills/etp-review-process/SKILL.md) | 讲清初审、双向匿名外审和修改的常态，帮你判断一份 R&R 值不值得全力去改 |
| 12 | [`etp-rebuttal`](skills/etp-rebuttal/SKILL.md) | 收到 R&R 后拟逐条回复，先解决主编点名的问题，守住理论贡献 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：复现说明、变量与构念说明、脚本和图表核对，以及要对照的 JBV、SEJ 等刊物
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码：DID、IV、RDD、机制和稳健性检验；定性和概念性论文用不上

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
