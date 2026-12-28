# The Econometrics Journal Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="The Econometrics Journal Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **The Econometrics Journal（EctJ）** 写稿。EctJ 是英国皇家经济学会（Royal Economic Society，RES）的计量经济学期刊，1998 年创刊，由 Oxford University Press（OUP）出版。它要短而新的方法论文：抓住一个关键情形（leading case）讲透，不求面面俱到，而且要让做应用的人用得上。连含印刷附录在内，一般不超过 20 页；纯理论稿也必须有实证应用。主编一周内就决定直接退稿还是分给编辑处理，格式不合规定的稿子照例直接退回。

官方依据核验日期：2026-06-01。已核验 OUP 作者须知、RES 期刊主页、RES 投稿说明、Editorial Express 投稿系统、RES 审稿流程、投稿费政策与复现政策。精确来源、后续复核记录，以及官方页面未说明的事项见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 EctJ 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 对应用有直接或潜在价值的原创计量方法：估计量、检验、识别结果、推断或计算方法 |
| 怎样算对口 | 两头都不能少。去掉应用，论文价值不变，说明应用是摆设；去掉定理，论文价值不变，说明它其实是应用论文 |
| 实证应用 | 必须有，理论稿也不例外。最好用别人拿得到的数据，并且用了新方法之后，某个判断或区间确实变了 |
| 模拟 | 正文里用一页左右概括，细节放网络附录。每个渐近结论都应有对应的有限样本证据，至少一组模拟参数贴着应用数据来设 |
| 证明放哪里 | 主要结果的证明放正文或印刷附录，不能放网络附录 |
| 篇幅 | 一般不超过 20 页，含印刷附录；摘要（summary）最多 150 词；必须用期刊的 LaTeX 模板 |
| 审稿 | 主编先看，一周内退稿或分给编辑，三个月内给决定。修改稿通常一个月内交，有时可到三个月。官方页面没有说明是否匿名，本包也不替它下结论 |
| 投稿费 | 每篇新投稿 75 英镑，另加 20% 增值税，学会会员也不打折，直接退稿不退费；修改稿不再收 |
| 数据和代码 | 录用以交齐复现材料为条件：README、软件版本、数据说明、全部代码和随机种子，由数据编辑检查。鼓励初投时就附上；数据不能公开的，初投时必须说明 |
| 投稿信（cover letter） | 只在披露利益关系、说明与编辑的冲突、申请豁免或提供以前的审稿报告时才写；用过生成式 AI 的，OUP 政策要求在这里和致谢里说明 |
| 和相近期刊的区别 | 定理需要长篇展开、一般性本身就是贡献的，投 Econometric Theory；内容铺得开、要讲全一类方法的，投 Journal of Econometrics；经济结论比方法重要的，投专业领域期刊 |
| 什么稿子会被退 | 开头就说“提供一个一般框架”的长文；没有应用，或应用只是走过场；证明藏在网络附录；只比预测精度的机器学习论文；单纯比较或重做已有方法 |

审稿、篇幅和费用规定于 2026-11-24 和 2026-12-28 又核对过。主编是 Dennis Kristensen（University College London），2026 年 4 月 13 日上任；数据编辑是 Damian Clarke。怎样算对口、应用和模拟怎样做才够分量、什么稿子会被退、与其他期刊的比较，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills
/plugin install ectj-skills
/reload-plugins
```

手动使用：先打开 [`skills/ectj-workflow/SKILL.md`](skills/ectj-workflow/SKILL.md)。

## 默认工作流

```text
ectj-workflow → ectj-topic-selection → ectj-literature-positioning → ectj-identification-strategy → ectj-data-analysis → ectj-tables-figures → ectj-contribution-framing → ectj-writing-style → ectj-replication-and-data-policy → ectj-review-process → ectj-submission → ectj-rebuttal
```

先补应用，再压篇幅，最后才管投稿系统：应用本身要占页数，过早压缩等于白压。

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`ectj-workflow`](skills/ectj-workflow/SKILL.md) | 依次检查选题、理论、证据、篇幅和格式五关，哪一关没过就转到对应的技能 |
| 2 | [`ectj-topic-selection`](skills/ectj-topic-selection/SKILL.md) | 判断方法是否够新、够集中、有应用价值；不合适时说明该投 Econometric Theory、Journal of Econometrics 还是别处 |
| 3 | [`ectj-literature-positioning`](skills/ectj-literature-positioning/SKILL.md) | 用很短的篇幅说清比最近的两三篇方法论文多了什么，以及谁会用；与统计、机器学习重叠时讲明计量上新在哪里 |
| 4 | [`ectj-identification-strategy`](skills/ectj-identification-strategy/SKILL.md) | 检查识别条件、正则条件、渐近结论和证明，每个假设都要对得上数据或模拟，并核对证明放的位置 |
| 5 | [`ectj-data-analysis`](skills/ectj-data-analysis/SKILL.md) | 设计蒙特卡洛和实证应用，和最强的现有方法比，专门试最容易失效的情形 |
| 6 | [`ectj-tables-figures`](skills/ectj-tables-figures/SKILL.md) | 压缩图表，一个论点只留一张；多余的参数网格移到网络附录，省出页数 |
| 7 | [`ectj-contribution-framing`](skills/ectj-contribution-framing/SKILL.md) | 用四句话写清贡献：现有方法在哪里失灵、关键情形是什么、应用者得到什么、哪些情况不适用 |
| 8 | [`ectj-writing-style`](skills/ectj-writing-style/SKILL.md) | 把摘要压到 150 词、全文压到 20 页左右，让定理好读，并符合模板 |
| 9 | [`ectj-replication-and-data-policy`](skills/ectj-replication-and-data-policy/SKILL.md) | 准备复现材料：README、软件版本、数据说明、随机种子，以及数据不能公开时的说明 |
| 10 | [`ectj-review-process`](skills/ectj-review-process/SKILL.md) | 按一周初审、三个月决定、一个月修改的节奏安排时间，并找出可能当场被退的地方 |
| 11 | [`ectj-submission`](skills/ectj-submission/SKILL.md) | 上传 Editorial Express 前检查模板、页数、摘要、证明位置、投稿费、投稿信和数据限制说明 |
| 12 | [`ectj-rebuttal`](skills/ectj-rebuttal/SKILL.md) | 收到意见后，分别处理假设、证明、模拟、应用和复现方面的问题，同时不让修改稿超篇幅 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录和使用顺序
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和官方没有说明的事项
- [`resources/external_tools.md`](resources/external_tools.md) — OUP 和 RES 的官方链接，以及投稿前的自查工具
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一篇虚构的方法论文，引言改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 六篇本刊真实论文，涉及聚类推断、弱工具变量、面板分位数回归等，书目信息已核对
- [`resources/code/README.md`](resources/code/README.md) — 模拟和复现材料的检查工具；本包不附通用的因果推断代码

## 维护说明

- 给出投稿建议之前，必须重新打开 RES 和 OUP 的官方页面。
- 不要断言审稿是否匿名：RES 与 OUP 的期刊页面均未说明（2026-12-28 查阅）。这些页面也没有本刊自己的 AI 规则，但 OUP 面向旗下全部期刊的 AI 披露政策适用。
- 编辑名单、费用、页数的措辞、模板文件和复现政策的细节都可能变化。

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
