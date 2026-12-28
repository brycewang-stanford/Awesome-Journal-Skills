# The World Bank Economic Review Skills

<p align="center"><img src="assets/cover.svg" width="200" alt="The World Bank Economic Review Skills 封面"></p>

[English](README.md) | 简体中文

这个包有 12 个 agent skills，帮你为 **The World Bank Economic Review（WBER）** 写稿。WBER 是世界银行的发展经济学期刊，由 Oxford University Press 出版，一年四期。稿子要同时过两关：识别要经得起应用微观学者挑剔，结果还要让发展中国家的政策部门用得上。只过一关是投这本刊最常见的失误。要注意，“对政策有用”不等于替世行说话，官网写明世行的政策立场不影响选稿。

**官方依据核验日期：2026-12-28**（投稿前需复核易变细节）：见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 为什么 WBER 要单独准备？

| 方面 | 具体情况 |
|------|----------|
| 登什么 | 中低收入国家的发展问题，看是什么推动或阻碍了发展，理论和实证都收：项目与改革评估、贫困测量、制度、贸易、劳动、农业 |
| 识别这一关 | 随机试验要交代估计的是谁的效应、样本流失多少、有没有外溢到对照组；分批推行的改革不能只跑双向固定效应的 DID；按贫困线或资格分数做的 RDD，要查分数有没有被人为操纵 |
| 政策这一关 | 从一个地方的估计走到政策建议，中间要论证：换一批人还成立吗，推到全国后工资和价格会不会变，财政要花多少钱。同类期刊往往放过这一步，WBER 不会 |
| 数据 | 住户调查、行政记录都有误差和遗漏，要正面检验。只要伦理上允许，公开数据和代码是发表条件；不能公开的，投稿时就在投稿信里说明 |
| 审稿 | 单向匿名，题名页写作者姓名和单位，不必隐名。至少两位审稿人，可能来自世行，也可能来自外部。一般一到两周内决定是否送审，首轮最长 3 个月，修改稿 6 个月内交回 |
| 长文 | 全文不超过 40 页，图表、参考文献、脚注和附录都算在内。放不下的内容另交网络附录，不计页数 |
| 短文（Short Paper） | 正文不到 7,000 词（不含摘要、参考文献和图表），摘要最多 150 词，图表最多 5 个，争取 6 周内给出首轮决定。适合只有一个干净结果的稿子 |
| 其他规定 | 投稿时给出 JEL 代码；参考文献用芝加哥格式（作者—年份）；用过生成式 AI 的要在投稿信和致谢里说明。作者指南没有写长文的摘要字数，也没有提投稿费，这两项 待核实 |
| 和相近期刊的区别 | Journal of Development Economics 同样讲究方法，但不那么要求政策落点；World Development 跨学科，定性研究也收；Economic Development and Cultural Change 偏长期、文化和制度；AEJ: Applied 不限发展问题。综述应投 World Bank Research Observer |
| 什么稿子会被退 | 用发达国家数据的研究；文献综述；只评估了一个项目、像结项报告的稿子；“首次研究某国某问题”而说不出一般道理的稿子；拿发展数据当例子的方法论文 |

审稿、篇幅和数据规定于 2026-12-28 核对。主编是 Eric Edmonds（Dartmouth College）。开放获取可选，标价 4,185 美元，不含税（读自 2026 年 5 月的网页存档）。识别和政策两关的具体要求、什么稿子会被退、与其他期刊的比较，是本包根据期刊范围作的判断，不是官方说法。

## 快速开始

```text
/plugin marketplace add ./journals/economics-business/World-Bank-Economic-Review-Skills
/plugin install wber-skills
```

手动使用：先打开 [`skills/wber-workflow/SKILL.md`](skills/wber-workflow/SKILL.md)。

## 默认工作流

```text
wber-workflow → wber-topic-selection → wber-literature-positioning → wber-identification → wber-theory-model → wber-robustness → wber-tables-figures → wber-writing-style → wber-replication-package → wber-referee-strategy → wber-submission → wber-rebuttal
```

## 技能列表

| # | 技能 | 作用 |
|---|-------|------|
| 1 | [`wber-workflow`](skills/wber-workflow/SKILL.md) | 按稿子类型（随机试验、改革评估、贫困测量、结构模型、短文）判断卡在哪里，告诉你下一步用哪个技能 |
| 2 | [`wber-topic-selection`](skills/wber-topic-selection/SKILL.md) | 检查题目能不能同时过识别和政策两关，把项目评估改写成关于机制的问题，并决定写长文还是短文 |
| 3 | [`wber-literature-positioning`](skills/wber-literature-positioning/SKILL.md) | 把“首次研究某国”改成一个可以检验的主张，并用一句话说明为什么不投 JDE 或 World Development |
| 4 | [`wber-identification`](skills/wber-identification/SKILL.md) | 检查随机试验、DID、RDD 或 IV 的漏洞，再检查从局部估计推到政策结论是否站得住 |
| 5 | [`wber-theory-model`](skills/wber-theory-model/SKILL.md) | 先判断要不要模型；要的话，让每个参数都有数据依据，再做政策模拟 |
| 6 | [`wber-robustness`](skills/wber-robustness/SKILL.md) | 按质疑逐条安排检验，包括发展中国家数据特有的问题：回忆误差、漏掉非正规部门、购买力折算、季节性 |
| 7 | [`wber-tables-figures`](skills/wber-tables-figures/SKILL.md) | 让计量学者能核对设计，让政策人员能读出多少人入学、花了多少钱，同时守住 40 页 |
| 8 | [`wber-writing-style`](skills/wber-writing-style/SKILL.md) | 改摘要和引言，早点交代发展问题和结果大小，补上从估计到政策含义的那一步 |
| 9 | [`wber-replication-package`](skills/wber-replication-package/SKILL.md) | 整理要公开的数据、代码和数据可得性声明；普查、DHS 等受限数据写明怎样申请 |
| 10 | [`wber-referee-strategy`](skills/wber-referee-strategy/SKILL.md) | 投稿前模拟两种审稿人，一位盯识别，一位盯政策，并帮你写投稿信 |
| 11 | [`wber-submission`](skills/wber-submission/SKILL.md) | 上传 ScholarOne 前逐项检查：40 页总长、题名页、JEL 代码、数据声明、短文的各项上限 |
| 12 | [`wber-rebuttal`](skills/wber-rebuttal/SKILL.md) | 收到意见后分清哪些非改不可，安排新分析的先后，对两类审稿人分别作答 |

## 资源

- [`resources/README.md`](resources/README.md) — 参考资料目录
- [`resources/official-source-map.md`](resources/official-source-map.md) — 官方网页出处、核对日期和容易变动的规定
- [`resources/external_tools.md`](resources/external_tools.md) — 备稿清单：复现说明、稳健性记录、数据字典、分版本的脚本，以及要翻查的本刊往期论文
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) — 一段虚构引言的改写前后对照
- [`resources/exemplars/library.md`](resources/exemplars/library.md) — 五篇本刊真实论文，书目信息已按 DOI 记录核对；引用其结论前请读原文
- [`resources/code/`](resources/code/) — Stata 和 Python 实证代码：DID、IV、RDD、DML、稳健性检验和制表

## 许可

MIT (c) 2026 Bryce Wang。见 [LICENSE](LICENSE)。
