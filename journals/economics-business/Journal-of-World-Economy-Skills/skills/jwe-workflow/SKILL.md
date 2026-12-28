---
name: jwe-workflow
description: Use when deciding which jwe-* sub-skill to invoke next, or when sequencing manuscript work from open-economy positioning through rebuttal for 《世界经济》 (The Journal of World Economy). Routes — does not replace — the specialized skills, and cross-refers to economic-research / china-economic-quarterly / journal-of-financial-research / china-industrial-economics when a domestic paper may match them more closely.
---

# 《世界经济》工作流（jwe-workflow）

## 总览

这是路由器，不替代任何专用 skill。它告诉你**当前阶段该用哪个 jwe-* skill**。

默认假设：目标是侧重世界经济的经济学期刊《世界经济》（中国社会科学院主管，中国世界经济学会与世界经济与政治研究所 IWEP 共同主办，1978 年创刊，月刊；ISSN 1002-9621，CN 11-1138/F）。本包侧重**国际 / 开放维度 + 明确传导渠道**的稿件；本刊近年也刊出大量国内题（385 篇标题中约四分之三不含开放经济词语，见 `jwe-fit-positioning`），这类稿件按国内问题立论，不必"贴一句全球化"。基础事实见 `resources/journal-profile.md`，来源与「待核实」清单见 `resources/official-source-map.md`。

## 触发时机

- 用户问"这篇能不能投《世界经济》/ 下一步做什么"
- 手头有发现但讲不清"传导渠道"，或以开放经济立论却讲不清"国际 / 开放维度"
- 学科归属摇摆：到底投《世界经济》还是《金融研究》/《中国工业经济》
- 收到外审意见（R&R）需要回复

## 路由表

> 下文带"国际 / 开放 / 跨境"要求的条目，针对以开放经济立论的稿件。国内题走同样的顺序，把国际脉络、数据、渠道、切分和开放政策换成所属领域的对应要求。

| 当前症状 | 下一个 Skill |
|----------|-------------|
| 不确定开放维度立不立得住、该按开放经济还是国内问题立论 | `jwe-fit-positioning` |
| 以开放经济立论，却缺国际视角的因果问句 | `jwe-topic-international` |
| 文献只堆国内实证，没进国际贸易/金融（国内题：所属领域）脉络 | `jwe-literature-review` |
| 开放经济题却只用一般省级面板 | `jwe-data-sources` |
| 识别只有 OLS / shift-share 不讨论暴露外生性 | `jwe-identification` |
| 机制停在"促进了出口"，没说清渠道 | `jwe-transmission-channel` |
| 异质性只切东中西 / 维度太少 | `jwe-heterogeneity` |
| 主表列数过多 / 图表不规范 | `jwe-tables-figures` |
| 政策含义写成"加强完善推进"操作清单 | `jwe-policy-implication` |
| 准备投稿，需要体例与系统 checklist | `jwe-submission` |
| 收到 R&R，需要写回复 | `jwe-rebuttal` |

## 默认顺序

1. `jwe-fit-positioning` — 先判断按开放经济还是国内问题立论，别给国内稿硬贴国际标签
2. `jwe-topic-international` — 把"国际视角的因果问句"立住（国内题可跳过）
3. `jwe-literature-review` — 进入国际贸易/国际金融脉络对话
4. `jwe-data-sources` — 选对口数据（海关/跨国/GVC）
5. `jwe-identification` — 外部冲击 + shift-share/引力，含推断批评
6. `jwe-transmission-channel` — 讲清传导渠道
7. `jwe-heterogeneity` — 按暴露度/企业/国别/边际切分
8. `jwe-tables-figures` — 主表主图最终化
9. `jwe-policy-implication` — 开放经济题落在开放政策层，国内题落在本文所评估的政策上
10. `jwe-submission` — 投稿前 preflight（页下注、www.jweonline.cn）
11. `jwe-rebuttal` — 外审后

## 决策口诀

- "外部冲击/开放政策 + 传导渠道" → 开放经济题（`jwe-fit-positioning` 确认）
- "国际只是引言一句话" → `jwe-topic-international`（上移到开放维度），或去掉这句、按国内题立论
- "文献全是国内回归" → `jwe-literature-review`
- "机制只说促进了出口" → `jwe-transmission-channel`
- "政策建议是加强完善推进" → `jwe-policy-implication`

## 与本仓库其它期刊包的差异（国内题可比较，不必因此改投）

- 落点在**银行 / 货币政策 / 资本市场 / 公司金融** → 可比较 **journal-of-financial-research**（《金融研究》）
- 落点在**国内产业 / 企业行为 / 产业政策** → 可比较 **china-industrial-economics**（《中国工业经济》）
- **纯国内干净因果 + 一般均衡理论** → 可比较 **economic-research / china-economic-quarterly**（《经济研究》/《经济学季刊》）
- 以上题材《世界经济》近年都有刊出；本包着力的是**开放经济中的因果 + 传导渠道 + 国际对话**

## 反模式

- **不要**跳过 `jwe-fit-positioning` 就动笔——它最常救稿（避免立论方式选错）
- **不要**在立论方式没定、开放维度（若以此立论）没立住时就抠摘要、美化表格
- **不要**让 `jwe-rebuttal` 在正文未修订前生成回复

## 《世界经济》全流程把关期待表

本刊（中国社会科学院 IWEP 与中国世界经济学会主办的 CSSCI 来源期刊）中以开放经济立论的稿件，从选题到外审可用一条主线串起：开放经济视角 + 现代因果识别 + 跨境机制传导。下表列出这类稿件各阶段的关卡（本包归纳），作为路由时的体检表；国内题只有投稿一行直接适用，其余各行换成所属领域的要求。

| 阶段 | 开放经济题的关卡 | 关卡未过的信号 | 对应 Skill |
|------|------------|----------------|------------|
| 定位 | 去掉开放维度文章不成立 | 国际仅作背景、处理是国内政策，却以开放经济立论 | `jwe-fit-positioning` |
| 选题 | 暴露度由国际结构度量 | "研究 XX 影响"式无反事实 | `jwe-topic-international` |
| 数据 | 带贸易/跨境/GVC 维度 | 一般省级/上市公司面板冒充 | `jwe-data-sources` |
| 识别 | 外生性锚国际冲击+现代推断 | shift-share 当普通 IV 用 | `jwe-identification` |
| 机制 | 一条可检验跨境渠道 | 停在"促进了出口" | `jwe-transmission-channel` |
| 政策 | 落开放政策工具层 | 国内"加强完善推进"清单 | `jwe-policy-implication` |
| 投稿 | 页下注+文末参考文献+匿名 | 凭记忆套体例、第三方代投 | `jwe-submission` |

## 微型走查：一篇稿件的路由全程（示意）

设用户拿来"汇改对出口企业的影响"初稿，问"能不能投《世界经济》、下一步做什么"。按路由器走一遍：

```
入口诊断 → 有发现但讲不清开放维度与渠道
路由序列（示意）：
  1 fit-positioning → 去掉汇改后还成立吗？否（高敞口企业定价依赖汇改）→ 开放经济题
  2 topic-international → 立准问句：汇改后高外汇敞口企业的加成与定价如何调整
  3 literature-review → 进入主导货币定价（Gopinath）+ 汇率传递脉络
  4 data-sources → 海关库×工业企业库，构造企业外币敞口（示意均值 0.34）
  5 identification → "8·11"汇改作准外生冲击 + 事件研究，画平行趋势
  6 transmission-channel → 金融渠道（外汇敞口）为主，排除融资约束竞争渠道
  7 heterogeneity → 高 vs 低敞口、加工 vs 一般贸易，报交互检验
  8 tables-figures → 主表 ≤6 列 + 事件研究图含 CI
  9 policy-implication → 汇率弹性配套敞口对冲工具，有边界表述
  10 submission → 页下注、www.jweonline.cn、匿名 hygiene
  11 rebuttal → 外审后逐条回应，方法质疑用现代规范
```

> 走查中的敞口均值为示意占位，仅演示路由顺序，非真实数据；各阶段体例与口径以编辑部最新稿约为准。

## 校准锚点（除注明官网要求外，为本包经验归纳，未附统计依据）

本刊开放经济类实证论文沿"开放定位—国际选题—文献对话—对口数据—现代识别—跨境机制—开放政策"组织，外审聚焦开放维度、识别推断与机制三条主线；具体节点与编辑部要求以最新稿约为准。本路由器只做指引，不替代任何专用 jwe-* skill。
