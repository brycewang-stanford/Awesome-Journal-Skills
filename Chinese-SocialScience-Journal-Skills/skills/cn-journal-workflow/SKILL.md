---
name: cn-journal-workflow
description: Use when deciding which Chinese social-science/economics/management journal skill to invoke next, comparing fit across the bundle's 102 venue profiles (the 100-journal Chinese roadmap plus 中国社会科学 and 社会学研究), checking whether a venue has been renamed or lacks a confirmed submission entry, or routing a manuscript before venue-specific rewriting.
---

# 中文经管社科期刊工作流（cn-journal-workflow）

## 作用

这是路由 skill。它不替代单刊 skill，而是先判断稿件的**学科、问题层级、方法形态和读者对象**，再转入对应期刊 skill。

## 需要时加载的资源

- 路由不清或用户只说“经管/社科中文期刊”时，先读 `../../resources/worked-examples/venue-routing.md`。
- 相近刊物容易混淆时，读 `../../resources/exemplars/selection-patterns.md`。
- 准备给出投稿前结论时，读 `../../resources/official-source-map.md` 并核验对应期刊的最新官方投稿须知。

## 先问四件事

1. 问题层级：国家/制度/理论命题，还是某行业、某政策、某企业行为？
2. 方法形态：理论、准实验、结构模型、测度预测、数理优化、问卷/案例、政策评论？
3. 学科读者：经济学、金融、财政税收、国际经济、三农、管理科学、工商管理、公共管理、会计审计、社会政策？
4. 投稿目标：冲顶刊，还是追求题刊匹配和审稿效率？

## 快速路由

覆盖本合集全部 102 个单刊 profile。先按稿件特征定行，再看“优先”，然后用“同方向可比较”的适配点选备选。标 † 的刊先看下面的“投稿状态提醒”。

### 综合经济与改革

| 稿件特征 | 优先 skill | 同方向可比较（适配点） |
|---|---|---|
| 中国经济理论贡献、完整实证生命周期 | `economic-research` 或完整 `er-workflow` | 见下面“综合经济”行 |
| 国际范式、识别或结构模型是核心贡献 | `china-economic-quarterly` | `world-economic-papers`《世界经济文汇》（实为综合经济刊，重理论建模与计量） |
| 综合经济：理论或规范实证 | `nankai-economic-studies`《南开经济研究》 / `economic-science`《经济科学》 / `economic-review-cn`《经济评论》 | `journal-of-finance-and-economics`《财经研究》（财政、金融、产业、企业实证）；`modern-economic-science`《当代经济科学》（金融市场、公司金融、制度经济）；`china-economic-studies`《中国经济问题》†（增长、改革、两岸经济）；`economist-cn`《经济学家》（理论深度、中国式现代化） |
| 前沿综述、争鸣、重大问题理论评论 | `economic-perspectives`《经济学动态》 | — |
| 政治经济学理论建构、制度分析 | `review-of-political-economy`《政治经济学评论》† | `journal-of-management`《管理学刊》（政治经济学视角的管理与发展问题） |
| 体制改革、国企改革、营商环境、区域试点 | `reform`《改革》 / `reform-of-economic-system`《经济体制改革》 | `comparative-economic-and-social-systems`《经济社会体制比较》（体制与福利制度的比较分析）；`modern-economic-research`《现代经济探讨》（改革、产业、区域现实问题） |
| 宏观运行、调控、预测预警 | `macroeconomics` † | `economic-aspects`《经济纵横》†（宏观形势与改革开放的学术化分析） |
| 区域发展、城市群、地方产业升级 | `shanghai-journal-of-economics`《上海经济研究》（长三角、城市） / `south-china-journal-of-economics`《南方经济》（大湾区、开放） | `east-china-economic-management`《华东经济管理》（长三角、企业管理）；`inquiry-into-economic-issues`《经济问题探索》（西南开放、边疆）；`economic-problems`《经济问题》（区域、能源资源；不收咨询报告）；`research-on-financial-and-economic-issues`《财经问题研究》（东北振兴、资源型地区） |

### 产业、开放、财税、三农

| 稿件特征 | 优先 skill | 同方向可比较（适配点） |
|---|---|---|
| 产业、企业、创新、数字经济、厚稳健性 | `china-industrial-economics` | `industrial-economics-research`《产业经济研究》（产业组织、竞争政策、规制专业刊） |
| 商业流通、消费、平台与服务业 | `journal-of-business-economics`《商业经济与管理》 | `finance-and-trade-economics`（国内贸易、流通体系、统一大市场） |
| 国际贸易、开放经济、GVC、汇率/FDI | `journal-of-world-economy` / `journal-of-international-trade` † | `world-economic-studies`《世界经济研究》†（开放战略、国别区域、跨国公司）；`international-economics-and-trade-research`《国际经贸探索》（跨境电商、大湾区开放） |
| 国际格局、国别与区域经济 | `international-economic-review-cn`《国际经济评论》（评论型，不放理论推导和实证检验） | `asia-pacific-economic-review`《亚太经济》（RCEP、亚太合作）；`contemporary-economy-of-japan`《现代日本经济》（日本经济、中日比较） |
| 财政、税收、预算、地方债 | `public-finance-research` / `tax-research` † / `finance-and-trade-economics` | 财经综合刊见下一组 |
| 三农、土地、乡村治理、农业政策 | `china-rural-economy` / `china-rural-survey` / `issues-in-agricultural-economy` | `journal-of-agrotechnical-economics`《农业技术经济》（技术采纳、效率与生产率）；`rural-economy`《农村经济》（县域、农村电商、返乡创业） |
| 测度、预测、IO/CGE、质量/效率 | `journal-of-quantitative-technological-economics` / `macroeconomics` † / `journal-of-macro-quality-research` † | — |

### 金融、会计与财经综合

| 稿件特征 | 优先 skill | 同方向可比较（适配点） |
|---|---|---|
| 金融、银行、货币政策、资本市场 | `journal-of-financial-research` / `studies-of-international-finance` | `chinese-review-of-financial-studies`《金融评论》（金融理论与政策、金融开放）；`studies-of-financial-economics`《金融经济学研究》†（资产定价、公司金融）；`modern-financial-research`《现代金融研究》†（商业银行、普惠与绿色金融） |
| 金融监管、证券市场制度 | `financial-regulation-research`《金融监管研究》 / `securities-market-herald`《证券市场导报》† | — |
| 会计、审计、披露、内控 | `accounting-research` / `auditing-research` | `china-accounting-review`《中国会计评论》（学术型档案实证、理论与实验）；`accounting-and-economics-research`《会计与经济研究》†（会计为主，兼金融财贸）；`auditing-and-economics-research`《审计与经济研究》（审计接经济后果与公司治理） |
| 财经综合：财政金融、产业、企业、会计兼有 | `contemporary-finance-and-economics`《当代财经》 / `finance-and-economics`《财经科学》†（金融特色，设“数智经管”） / `modern-finance-and-economics`《现代财经》 | `journal-of-central-university-of-finance-and-economics`《中央财经大学学报》（财税、金融、会计）；`journal-of-guangdong-university-of-finance-and-economics`《广东财经大学学报》（智能财经、金融监管、三农；不收对策短文）；`journal-of-shanxi-university-of-finance-and-economics`《山西财经大学学报》（只收规范实证，不收世界经济、地方经济、综述、案例）；`journal-of-zhongnan-university-of-economics-and-law`《中南财经政法大学学报》（只列经济管理类栏目：财政金融、会计、国际贸易、三农；官网未列法学栏目） |
| 财经跨学科：法经济学、经济史、经济哲学 | `journal-of-shanghai-university-of-finance-and-economics`《上海财经大学学报（哲学社会科学版）》（设经济法学、经济史学、经济哲学栏目） | `journal-of-jiangxi-university-of-finance-and-economics`《江西财经大学学报》（人文社科综合，设三农、法与经济、东南亚经济栏目） |

### 管理与科技政策

| 稿件特征 | 优先 skill | 同方向可比较（适配点） |
|---|---|---|
| 管理实践、中国制度背景、可操作政策建议 | `management-world` 或完整 `mw-workflow` | — |
| 战略、组织、营销、问卷/案例理论 | `nankai-business-review` / `management-review` / `chinese-journal-of-management` | `business-management-journal`《经济管理》†（企业改革、战略、人力、营销、旅游）；`foreign-economics-and-management`《外国经济与管理》（工商管理前沿与热点的综述性评论，兼收原创理论、实证和案例）；`organization-and-management`《组织与管理》†（组织理论与行为、理论建构） |
| 经济学与管理学交叉 | `research-on-economics-and-management`《经济与管理研究》（企业、产业、城市；一般不收综述） / `economic-theory-and-business-management`《经济理论与经济管理》（理论解释接管理实践） | `journal-of-management`《管理学刊》（制度经济、城乡发展与治理） |
| 数理管理、优化、系统工程、算法 | `journal-of-management-sciences-china` / `systems-engineering-theory-and-practice` | `chinese-journal-of-management-science`《中国管理科学》（运筹、供应链、金融工程）；`management-science-cn`《管理科学》（信息系统、运营、工商管理量化实证）；`journal-of-industrial-engineering-and-engineering-management`《管理工程学报》（制造、供应链；模型与实证都收）；`frontiers-of-engineering-management-science-and-technology`《工程管理科技前沿》†（重大工程、项目治理）；`scientific-decision-making`《科学决策》†（决策模型、风险评估） |
| 科技政策、创新管理、科研评价 | `china-soft-science` / `studies-in-science-of-science` / `science-research-management` | `science-of-science-and-management-of-st`《科学学与科学技术管理》（知识网络、科技管理机制）；`research-and-development-management`《研究与发展管理》（企业研发、开放式创新）；`science-and-technology-progress-and-policy`《科技进步与对策》（产业与区域创新、知识产权）；`forum-on-science-and-technology-in-china`《中国科技论坛》（科技战略、政策对策）；`soft-science`《软科学》（评价、政策模拟、区域产业）；`scientific-management-research`《科学管理研究》†（区域科技、成果转化） |
| 国家科技战略、智库型决策研究 | `bulletin-of-chinese-academy-of-sciences`《中国科学院院刊》† | `china-soft-science`（软科学方法、政策评估） |

### 公共管理、社会与跨学科

| 稿件特征 | 优先 skill | 同方向可比较（适配点） |
|---|---|---|
| 公共管理、行政、数字政府、治理 | `journal-of-public-management` † / `chinese-public-administration` / `e-government` | `china-public-administration-review`《公共管理评论》（治理理论、案例比较、述评）；`public-administration-and-policy-review`《公共管理与政策评论》（政策设计、执行、评估）；`governance-studies`《治理研究》†（基层、城市、数字治理） |
| 劳动、就业、社保、社会政策 | `studies-in-labor-economics` / `social-security-studies` | `comparative-economic-and-social-systems`（福利制度比较） |
| 跨学科综合社科刊、原创理论命题 | `social-sciences-in-china` | — |
| 社会学问题意识、定量/定性社会学 | `sociological-studies` | — |
| 体育学（运动训练、运动人体科学、体育人文社会学等） | 转中文体育学期刊合集 `Chinese-Sport-Science-Journal-Skills`（`cn-sport-journal-workflow`） | 体育只是案例的经管稿仍回经管刊 |

## 投稿状态提醒（†，据官方源图 2026-12-27 复核）

源图未把任何一本标为仅约稿、合并或停刊；以下各刊推荐时须同时说明状态。

| 状态 | 期刊 skill |
|---|---|
| 投稿入口未确认 | `macroeconomics`（未找到公开投稿须知，先电话问编辑部） |
| 现行投稿须知未读到 | `tax-research`、`scientific-management-research`（指南页建设中）；`modern-financial-research`；`economic-aspects`（全文只有 2021 年存档，现行须知仅见搜索摘录） |
| 须知已读到，但未写篇幅、摘要、费用和审稿周期 | `journal-of-macro-quality-research` |
| 近年更名 | `modern-financial-research`（2024 年前为《金融论坛》）；`frontiers-of-engineering-management-science-and-technology`（2022 年前为《预测》）；`governance-studies`（2018 年前为《中共浙江省委党校学报》） |
| 较早更名，查旧文献时注意 | `accounting-and-economics-research`（原《上海立信会计学院学报》）；`studies-of-financial-economics`（2013 年前为《广东金融学院学报》） |
| 投稿系统或方式已更换 | `tax-research`（2026-12-01 迁至知网，旧账号失效）；`journal-of-international-trade`（2026-08-18）；`world-economic-studies`（2026-09-01，网址不变）；`finance-and-economics`（2026-03-31，定位同年调整）；`securities-market-herald`（2026 年起不收邮件投稿）；`journal-of-public-management`（邮箱改为在线系统）；`scientific-decision-making`（旧站 www.kxjcm.com 已打不开，现用 www.qkkxjc.cn，版式要求随之更换）；`accounting-and-economics-research` |
| 其他风险 | `organization-and-management`（核实到的是台湾学会半年刊，未确认大陆同名刊）；`review-of-political-economy`（官网目录停在 2025 年第 4 期，刊期说法不一）；`china-economic-studies`（系统故障致部分近期来稿丢失，受影响者须重投）；`bulletin-of-chinese-academy-of-sciences`（官网疑遭脚本注入，投稿走 manuscripts.com.cn/zgkxyyk）；`business-management-journal`（2022 年指南所印旧投稿网址已打不开） |

## 相近刊物区分

| 容易混淆 | 区分规则 |
|---|---|
| 《经济研究》 vs 《中国工业经济》 | 前者要求能进入一般经济理论或重大政策机制；后者更适合产业、企业、创新、数字经济与厚实机制。 |
| 《金融研究》 vs 经管综合刊 | 金融渠道必须是核心问题；若金融变量只是机制或控制变量，转向产业、财政、区域或综合经管刊。 |
| 《管理世界》 vs 管理学专业刊 | 前者强调中国制度情境、管理实践和政策含义；纯构念/问卷/案例理论常先看南开管理评论、管理评论、管理学报。 |
| 《中国行政管理》 vs 《电子政务》 | 行政改革与治理理论优先前者；数字政府平台、数据治理和公共服务数字化优先后者。 |
| 《世界经济》《世界经济研究》 vs 《世界经济文汇》 | 前两本须以开放经济或国际问题为核心；《世界经济文汇》是综合经济刊，国内议题也对口。 |
| 《经济管理》《经济与管理研究》《外国经济与管理》 | 依次为工商管理为主（社科院工经所）、经管交叉（首经贸）、管理学前沿综述性评论为主、兼收原创研究（上财）。 |
| 《管理学报》《管理学刊》《管理科学》《管理科学学报》《中国管理科学》 | 依次对应 `chinese-journal-of-management`、`journal-of-management`、`management-science-cn`、`journal-of-management-sciences-china`、`chinese-journal-of-management-science`；报 slug 前核对刊名。 |
| 《中国农村经济》 vs 《农村经济》 | 前者为社科院农发所主办；后者为四川省社科院主办，偏农村经济、乡村产业与县域发展；投稿系统不同。 |
| 《农业经济问题》 vs 《农业技术经济》 | 共用投稿须知；综合农经政策优先前者，技术采纳与效率测度优先后者。 |
| 《财经研究》 vs 《上海财经大学学报》；《当代财经》 vs 《江西财经大学学报》 | 每组前者偏经济或经管专业研究；后者为跨学科或人文社科综合刊。 |
| 《中国软科学》 vs 《软科学》 | 前者偏国家战略与重大政策；后者由四川省科学技术发展战略研究院主办，覆盖创新政策、区域发展与产业管理。 |

## 决策规则

- 只有相关性、没有理论机制：先补问题意识，不要急着选顶刊。
- 有干净政策冲击但题目偏行业企业：优先《中国工业经济》，不是自动投《经济研究》。
- 金融变量只是控制变量：不要投《金融研究》；只有金融渠道是核心机制才对口。
- 问卷/SEM/案例理论建构：优先《南开管理评论》《管理评论》《管理学报》等管理学专业刊（不是《管理学刊》），不要用经济学政策评估的口吻。
- 数理模型/算法是贡献：优先管理科学类；回归系数不是《管理科学学报》的核心产出。
- 投稿前必须进入单刊 skill 的“官方核验清单”，不要凭旧模板提交。
- 推荐带 † 的刊时，一并说明更名、入口或须知未确认等状态；入口未确认的刊不作唯一首选。

## 输出格式

```text
【首选期刊 skill】<skill-name>
【备选 1】<skill-name>（理由）
【备选 2】<skill-name>（理由）
【不建议投】<期刊>（一句话说明错位）
【投稿状态】正常 / 已更名 / 入口或须知未确认 / 系统已更换
【当前最大短板】选题 / 理论 / 识别 / 机制 / 格式 / 官方要求
【下一步】调用 <skill-name> 做单刊定位与改写
```
