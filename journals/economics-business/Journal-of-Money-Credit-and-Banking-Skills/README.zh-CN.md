# Journal of Money, Credit and Banking Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="Journal of Money, Credit and Banking Skills 封面"></p>

[English](README.md) | 简体中文

面向 **Journal of Money, Credit and Banking（JMCB）** 投稿的 12 个 agent skills。JMCB 1969 年创刊，编辑部设在俄亥俄州立大学经济系，由 Wiley-Blackwell 出版，一年七期。它研究货币、信贷和银行，读者里有不少人从政策角度看文章：央行加息怎样传到贷款，资本监管会不会收紧信贷，央行扩表影响了什么。DSGE 等结构模型、SVAR、局部投影和银行微观数据都可以用。这套技能帮你说清货币或信贷机制，把冲击、时点和制度交代明白，再完成投稿和返修。

**官方依据核验日期：2026-06**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么要为 JMCB 单独做一套技能？

可以先用一句话检验题目：研究的是货币、信贷、银行还是政策工具，通过什么渠道起作用，央行或监管者能拿它做什么决定。三问里有一问答不上来，题目就还没想好。

| 看哪一点 | JMCB 的情况 |
|----------|-------------|
| 研究对象 | 货币、信贷、银行资产负债表或央行政策本身是主角，不能只作控制变量。常见题目有银行贷款渠道、存款渠道、流动性监管、量化宽松、主权与银行风险联动、支付与货币需求 |
| 宏观识别 | 货币政策冲击要干净。加息消息往往也透露了央行对经济的看法，这种信息效应必须处理。SVAR 的排序和符号约束要讲出理由，并报告换一种会怎样 |
| 银行微观数据 | 先证明看到的是信贷供给，不是企业需求，通常要靠企业×时间固定效应。标准误要考虑银行和时间两个方向的相关 |
| 结构模型 | 说明每个参数由哪项数据识别，并用模型做一个有政策意义的反事实；还要说明政策变了，这些参数为什么不变 |
| 数据交代 | 银行并购怎样处理、监管口径何时变过、用实时数据还是修订数据，都要写到别人能重做。1986 年和 2006 年两项有名的复现研究查的就是这本刊，审稿人对此很敏感 |
| 与 Journal of Monetary Economics、Review of Economic Dynamics 的区别 | 前者更重货币与宏观理论的深度，后者更重动态一般均衡的方法；这里要求模型回答具体的货币或银行政策问题 |
| 与 Journal of Finance、Journal of Financial Intermediation 的区别 | 若重点是资产定价、公司融资或金融中介本身，去那边；若重点是政策怎样经由银行传到贷款和经济，来这里 |
| 与 Journal of Banking & Finance 的区别 | 只谈银行自身的风险或绩效、没有联系到政策传导或信贷供给的，更适合那边 |
| 容易被退的稿子 | 只有相关关系、没有传导机制的银行数据文章；只有技术改进的货币模型；摘要里说“有政策意义”，正文却找不到对应政策工具的文章 |
| 篇幅 | 官网强烈建议不超过 40 页，1.5 倍行距，参考文献和图表算在内，在线附录不算。过长的可能直接退稿 |
| 投稿费 | 订阅者 150 美元，非订阅者 200 美元。编辑未送审就退稿的，扣 50 美元后退还其余；受邀修改稿不收 |
| 投稿与审稿 | 走 Editorial Express，不走 Wiley 的系统。单向匿名，标题页写全部作者的姓名、职称和单位。官网没有规定摘要字数 |
| 数据 | 数据不能公开的，投稿时就要附一份标明 “Data Waiver Request” 的说明，申请豁免。录用后把最终文件、数据和代码交给编辑部 |

费用、页数和投稿规则在 2026-12-27 重新核对过，审稿方式在 2026-12-28 核对。对证据的要求、与邻刊的区别、哪些稿子容易被退，是本包的判断，不是期刊的官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/Journal-of-Money-Credit-and-Banking-Skills
/plugin install jmcb-skills
```

手动使用：先打开 [`skills/jmcb-workflow/SKILL.md`](skills/jmcb-workflow/SKILL.md)。

## 默认工作流

```text
jmcb-workflow → jmcb-topic-selection → jmcb-literature-positioning → jmcb-identification → jmcb-empirical-design → jmcb-robustness → jmcb-tables-figures → jmcb-internet-appendix → jmcb-writing-style → jmcb-submission → jmcb-referee-strategy → jmcb-rebuttal
```

## 技能列表

| # | Skill | 作用 |
|---|-------|------|
| 1 | [`jmcb-workflow`](skills/jmcb-workflow/SKILL.md) | 分清是结构模型、宏观冲击识别、银行微观数据还是政策评估，找出最先要补的一步，转到对应的技能 |
| 2 | [`jmcb-topic-selection`](skills/jmcb-topic-selection/SKILL.md) | 判断题目该投 JMCB 还是货币、宏观或金融类邻刊，并写明对哪项政策有用 |
| 3 | [`jmcb-literature-positioning`](skills/jmcb-literature-positioning/SKILL.md) | 对照银行贷款渠道、金融加速器、存款渠道等经典机制，说清文章改动了哪一处 |
| 4 | [`jmcb-identification`](skills/jmcb-identification/SKILL.md) | 检查货币冲击、SVAR 约束、模型参数和银行面板的因果识别是否可信 |
| 5 | [`jmcb-empirical-design`](skills/jmcb-empirical-design/SKILL.md) | 把银行和央行数据的来源、口径、并购处理、样本区间和时点对齐写清楚 |
| 6 | [`jmcb-robustness`](skills/jmcb-robustness/SKILL.md) | 针对冲击不干净、滞后阶数、危机时期、标准误偏小等具体疑点安排检验 |
| 7 | [`jmcb-tables-figures`](skills/jmcb-tables-figures/SKILL.md) | 改脉冲响应图、事件研究图和回归表，标明冲击大小、单位、期限和经济含义 |
| 8 | [`jmcb-internet-appendix`](skills/jmcb-internet-appendix/SKILL.md) | 决定哪些留在 40 页正文、哪些进在线附录，并安排受限数据的复现办法 |
| 9 | [`jmcb-writing-style`](skills/jmcb-writing-style/SKILL.md) | 改摘要和引言，开头就给出问题、带数字的结论和政策含义 |
| 10 | [`jmcb-submission`](skills/jmcb-submission/SKILL.md) | 上传 Editorial Express 前核对页数、费用、标题页、引文和数据豁免申请 |
| 11 | [`jmcb-referee-strategy`](skills/jmcb-referee-strategy/SKILL.md) | 投稿前预想宏观、银行、模型和政策几类审稿人会问什么，先在正文里答掉 |
| 12 | [`jmcb-rebuttal`](skills/jmcb-rebuttal/SKILL.md) | 收到决定信后按编辑看重的顺序安排修改，尤其是冲击不干净、供需没分开这两类意见，再逐条写回复 |

## 资源

- [`resources/README.md`](resources/README.md) — 资源目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 投稿规则的官方出处、核验日期和尚未查实的事项
- [`resources/external_tools.md`](resources/external_tools.md) — 写作和复现时用得上的工具清单
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 引言改写前后对照（虚构例子）
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 本刊真实论文，如 Lanne 和 Lütkepohl（2008）用波动率变化识别货币政策冲击，书目信息已核对
- [`resources/code/`](resources/code/) — Stata 与 Python 实证代码模板，适合银行面板的 DID、IV 和断点回归；不含 SVAR、局部投影和 DSGE

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
