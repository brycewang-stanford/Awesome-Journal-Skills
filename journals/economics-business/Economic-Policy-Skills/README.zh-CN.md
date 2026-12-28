# Economic Policy Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Economic Policy Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **Economic Policy** 写稿。先说清楚一件事：这本刊物现在不收自由投稿，所有文章都由执行主编（Managing Editor）约稿。它由 CEPR、CESifo 和 Sciences Po 共同所有，Oxford University Press 出版，2026 年起以新副题 *Papers on European and Global Issues* 出刊，只出网络版，一年两期。受邀论文先在夏季或冬季会议上由两位评论人当场讨论，之后连同评论一起发表。本包先帮你判断题目会不会有人约、怎样写得让政策部门也读得懂，再帮你准备复现材料、会议和终稿。

**官方依据核验日期：2026-12-27**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 Economic Policy 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 宏观稳定、贸易、资本流动、货币、公共财政、劳动、气候和技术方面的政策研究，立足欧洲，也看全球 |
| 怎样才能登 | 只能受邀，官网没有写自荐的办法。本包关于让编辑注意到你的建议（把相关研究做出来，在 CEPR、CESifo、Sciences Po 的圈子里露面），只是建议，不是期刊规定的程序 |
| 什么题目合适 | 眼下正有政策要定，利害够大，财政部或央行会在意答案，又有可信的证据能回答。最好一句话就能说完：某政策让某指标变了多少，所以决策者该怎么办 |
| 最看重什么 | 先讲政策问题和量级，再讲识别。正文要让不做计量的官员从头读到尾，公式、推导和全套估计放附录；严谨程度不能因此降低 |
| 谁来审 | 不匿名。编委会和指定的评论人先审（期刊网站说还会请外部审稿人），会上再由两位受邀评论人当审稿人，从学术和政策两方面提意见。评论与论文一起刊出，论文会后六个月内发表 |
| 时间和保密 | 初稿一般在受邀后 8 到 12 周内交。开会之前不得传阅或公开工作论文 |
| 数据和代码 | 录用后必须交数据、程序和完整的资料来源，由期刊自己复现并核查事实；没有正当理由而不交，编辑可以拒绝发表 |
| 格式和费用 | 公开页面没有写字数、摘要、关键词或 JEL 的规定，按约稿时给的模板来。交稿时申报利益冲突，正文写明资助来源；用过 AI 的，投稿信和方法（或致谢）部分都要说明。不收版面费和彩图费；开放获取可选，费用 待核实，所在机构有 Read and Publish 协议的个人不用付 |
| 和相近期刊的区别 | AEJ: Economic Policy 匿名审稿，写法更偏技术；Journal of Public Economics 是公共经济学的专业期刊，没有会议讨论；IMF Economic Review 和 World Bank Economic Review 各依托一家国际机构。最像的是 Brookings Papers on Economic Activity，也开会、也有评论人，但主要谈美国 |
| 什么题目约不到稿 | 估计做得干净，却说不出对应哪项政策；争论早已结束的老问题；只研究一国，硬贴上“欧洲”标签；只有经济学家能读懂的写法 |

约稿、审稿和数据规定于 2026-12-27 核对（交稿时间和保密要求于 2026-12-28 核对），出处见 [`resources/official-source-map.md`](resources/official-source-map.md)。执行主编是 Şebnem Kalemli-Özcan（Brown University）。与其他期刊的比较是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Economic-Policy-Skills
/plugin install economic-policy-skills
```

手动使用：先打开 [`skills/ecopol-workflow/SKILL.md`](skills/ecopol-workflow/SKILL.md)。

## 默认工作流

```text
ecopol-workflow → ecopol-topic-selection → ecopol-literature-positioning → ecopol-identification → ecopol-theory-model → ecopol-robustness → ecopol-tables-figures → ecopol-writing-style → ecopol-replication-package → ecopol-referee-strategy → ecopol-submission → ecopol-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`ecopol-workflow`](skills/ecopol-workflow/SKILL.md) | 判断稿子现在卡在题目、识别、写法还是会议准备上，告诉你下一步用哪个技能 |
| 2 | [`ecopol-topic-selection`](skills/ecopol-topic-selection/SKILL.md) | 判断题目是不是当下重要的政策问题，执行主编会不会约，会上有没有得谈 |
| 3 | [`ecopol-literature-positioning`](skills/ecopol-literature-positioning/SKILL.md) | 同时对学术文献和正在进行的政策争论说明贡献，并讲清为什么不是 AEJ: Economic Policy 的稿子 |
| 4 | [`ecopol-identification`](skills/ecopol-identification/SKILL.md) | 检查政策效应或模型参数靠什么识别，既经得起学术评论人追问，又能用一句白话向政策读者讲清楚 |
| 5 | [`ecopol-theory-model`](skills/ecopol-theory-model/SKILL.md) | 用尽量小的模型把估计换算成福利、财政成本或政策模拟，并说明结论取决于哪个假设 |
| 6 | [`ecopol-robustness`](skills/ecopol-robustness/SKILL.md) | 按评论人会提的质疑逐条安排检验，重点守住政策量级和置信区间 |
| 7 | [`ecopol-tables-figures`](skills/ecopol-tables-figures/SKILL.md) | 把主要结果画成官员看得懂的图：用欧元、就业人数、占 GDP 的比重表示，标出基准值；大表放附录 |
| 8 | [`ecopol-writing-style`](skills/ecopol-writing-style/SKILL.md) | 把技术报告改成政策论文：先讲政策问题、量级和含义，技术细节移到附录 |
| 9 | [`ecopol-replication-package`](skills/ecopol-replication-package/SKILL.md) | 整理数据、代码和说明文件，供期刊在发表前复现 |
| 10 | [`ecopol-referee-strategy`](skills/ecopol-referee-strategy/SKILL.md) | 会前模拟学术和政策两方面的评论，决定哪些先改、哪些准备当场回答 |
| 11 | [`ecopol-submission`](skills/ecopol-submission/SKILL.md) | 约稿、会议稿、终稿三个阶段各查一遍：保密要求、文件格式、利益冲突、资助和 AI 使用说明 |
| 12 | [`ecopol-rebuttal`](skills/ecopol-rebuttal/SKILL.md) | 会后修改终稿。评论会与论文并排刊出，所以逐条决定改、认还是在正文里答辩 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：复现说明、稳健性检验台账、数据字典和图表核对，以及要对照的 AEJ: Economic Policy 等刊物
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码：DID、IV、RDD、稳健性检验和制表

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
