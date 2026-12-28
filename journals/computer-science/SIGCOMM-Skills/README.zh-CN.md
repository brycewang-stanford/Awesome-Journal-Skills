# SIGCOMM Skills

面向 **ACM SIGCOMM** 论文的 12 个 agent skills。SIGCOMM 是 **ACM 数据通信专业组（ACM
Special Interest Group on Data Communication）的旗舰会议**，是计算机网络与通信系统设计、
测量、分析领域的顶级年度会场。本包围绕 SIGCOMM 投稿的真实节奏组织，而这一节奏与它的网络类
兄弟会场差别很大——从 USENIX 或 SIGMOBILE 转来的作者常常低估这一点：**每年只有一个正会
截稿**，喂给 **一场** 8 月的会议；**SIGCOMM 2027** 起评审改为 **协作式评审、只给一份共识
评审意见，不设作者回复期**；录用论文发表于 **PACMNET**，需要大修（major revision）的论文另有
**仅期刊发表（journal-only）选项**；每篇录用论文都由 **shepherd** 陪跑；投稿采用 ACM 双栏排版；
证据门槛用 **真实流量、真实拓扑、尾延迟与可复现的“runnable”artifact** 的语言书写。

官方依据于 **2026-12-27 重新核验**（直接抓取）：`conferences.sigcomm.org` 上的 ACM SIGCOMM
2027 主页、Call for Papers、Submission Instructions、Organizing Committee 与 camera-ready 页，
以及 `sigcomm27.hotcrp.com` 站点与官方 LaTeX 模板。CFP 正文在我们 2026-11-24 读取之后
**有改动**（改为 PACMNET，取消 CCR 结果）。SIGCOMM 2025 Call for Artifacts（最新已发布的一版）与
`sigcomm.org` 的 Test-of-Time、Best-Paper 奖项页最近一次读取为 2026-11-24。最初 2026-07-09 的核验（SIGCOMM 2026 各页、`sigcomm26.hotcrp.com` 截稿
时钟、dblp / ACM DL 范例）因上述站点当时返回 **HTTP 403**，是通过搜索引擎对精确官方 URL 的
渲染读取的。完整轨迹（含尚未公布的条目）见
[`resources/official-source-map.md`](resources/official-source-map.md)。

## SIGCOMM 与兄弟会场的不同

以下机制按 2027 版核验（2026-12-27 重新核验），驱动着 skills 中的大部分建议，也是双截稿会场作者最常踩的坑：

- **一个截稿、一场会议、一年一次机会。** SIGCOMM 2027（**第 41 届**，2027 年 8 月 8-12 日，
  泰国曼谷 Queen Sirikit National Convention Center）论文截稿 **2027-02-02（AoE）**——硬截稿、
  不延期。没有 fall 补投口——被拒的论文要等整整一年，这让单次投稿的赌注远高于 spring/fall 会场。
- **一个截稿、两条赛道。** 投稿在 **research** 与 **experience** 两条赛道中择一；2027 年
  experience 赛道按部署/运营中 **经验教训的深度** 评判，而非部署规模，标题须以
  “Experience:” 开头。
- **2027 年没有回复窗口。** 至少三位 PC 审稿人从一开始就共同讨论，决定后只返回 **一份简短的
  共识评审**；**不设作者回复期**（SIGCOMM 2026 曾有 early-reject、rebuttal 与 shepherd 主持的
  one-shot revision）。论文必须自己预先回答所有可预见的质疑，并通过新的
  **general accessibility（普遍可读性）** 标准。
- **发表于 PACMNET，另有 journal-only 通道。** 小修（minor revision）后录用的论文进入 PACMNET 的
  SIGCOMM 专辑，并受邀到会议报告。获得 PC 支持但需 **大修** 的论文可选择改在某期刊发表，不进入
  会议；该期刊尚未公布（CFP 预计 1 月给出细节）。作者可以不接受报告邀请；接受者须提交 **视频**，
  并在现场小规模讨论环节汇报，其中一小部分另有 plenary 报告。
- **录用以 shepherd 批准为条件。** 每篇录用论文都有 shepherd 监督修改，并 **必须批准任何
  appendix 的必要性**。
- **12 个单倍行距页、含图表。** 正文（references 之前的全部内容）上限为 **12 个单倍行距页，
  含图与表**；references 与可选 appendix 不计入上限；references 之前超过 12 页的稿件
  **不予评审**；审稿人不必阅读 appendix；摘要不超过 **200 词**。
- **HotCRP 双盲、全程 ACM 模板。** 投稿在 `sigcomm27.hotcrp.com`（2026-12-27 站点已上线，但尚未开放投稿）上
  匿名；表单需填 ORCID、伦理说明与一名 reciprocal reviewer；每位作者最多 8 篇投稿；投稿推荐
  `\documentclass[sigplan,review]{acmart}`，并提供官方模板。
- **终稿流程尚未公布。** 2027 camera-ready 页仍是 SIGCOMM 2026 会议论文集的规则（TAPS、
  `sigconf`、2026-07-03）；PACMNET SIGCOMM 专刊的终稿格式与 2027 截止日尚未公布（2026-12-28 核对）。
- **可复现文化，而不只是一个 badge。** SIGCOMM 是网络领域 artifact evaluation 的先行者；
  录用论文可通过独立委员会获得 **ACM badges**（最新已发布的 SIGCOMM 2025 征集只设
  Artifacts Available 与 Artifacts Evaluated - Functional 两枚），“runnable papers”的传统对公开代码、trace、拓扑设了很高的门槛。
- **Test-of-Time 与 Best-Paper 谱系锚定经典**——Chord、DCTCP、pFabric、VL2 等 SIGCOMM
  经典——也提醒作者：本领域最被引用的成果，也最常被误挂到 NSDI、MobiCom、CoNEXT、IMC。

## Skills

| Skill | 作用 |
| --- | --- |
| [`sigcomm-topic-selection`](skills/sigcomm-topic-selection/SKILL.md) | 检验网络栈贡献是否契合 SIGCOMM 的宽度，选 research 还是 experience 赛道，并把不合适的路由到 NSDI、MobiCom、CoNEXT、IMC 或 SIGMETRICS。 |
| [`sigcomm-workflow`](skills/sigcomm-workflow/SKILL.md) | 规划单截稿年度：倒排到 2 月的时间表、评审到 shepherd 的时间线、以及面向下一届的前向规划。 |
| [`sigcomm-writing-style`](skills/sigcomm-writing-style/SKILL.md) | 在 12 个含图页内构建 已测量的痛点 → 设计原则 → 尾部证据 的弧线，用百分位替代夸张形容词。 |
| [`sigcomm-related-work`](skills/sigcomm-related-work/SKILL.md) | 跨会场梳理网络文献，用 dblp/ACM DL 核实归属，区分正会与 CCR editorial，处理双盲安全的自引。 |
| [`sigcomm-experiments`](skills/sigcomm-experiments/SKILL.md) | 攀登证据阶梯（micro → testbed/trace → deployment），选会反击的 baseline，报告尾部、方差与失效点。 |
| [`sigcomm-reproducibility`](skills/sigcomm-reproducibility/SKILL.md) | 维护拓扑、流量、配置与运行台账；刻画方差；尽早决定哪些数据与代码可合法发布。 |
| [`sigcomm-supplementary`](skills/sigcomm-supplementary/SKILL.md) | 在正文、references 与经 shepherd 批准的 appendix 之间安排内容，在 12 页上限下保持正文自足。 |
| [`sigcomm-artifact-evaluation`](skills/sigcomm-artifact-evaluation/SKILL.md) | 为 AEC 打包：把 ACM badge 选择当作声明校准，缩比拓扑、trace 替身与快速 smoke 路径。 |
| [`sigcomm-submission`](skills/sigcomm-submission/SKILL.md) | 终审：HotCRP 时钟与表单字段、references 前 12 页与 200 词摘要检查、双盲扫查与赛道选择。 |
| [`sigcomm-review-process`](skills/sigcomm-review-process/SKILL.md) | 读懂 2027 协作式评审与结果空间（shepherd 监督下录用到 PACMNET / 大修后 journal-only / 拒稿），以及与 2026 early-reject/rebuttal/one-shot 流程的差别。 |
| [`sigcomm-author-response`](skills/sigcomm-author-response/SKILL.md) | 2027 年无 rebuttal：在论文中预先回应质疑、执行 shepherd 修改、决定是否接受 journal-only；保留 2026 的 rebuttal/one-shot 打法。 |
| [`sigcomm-camera-ready`](skills/sigcomm-camera-ready/SKILL.md) | 取得 shepherd 签署、去匿名，准备 PACMNET 终稿（2027 格式与日期待公布），并在 badge 截止前发布公开 artifact。 |

## Resources

| 路径 | 内容 |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | 16 个现行官方来源加 5 行 SIGCOMM 2026 历史来源（URL 与访问日期）、已核验事实清单、访问方法说明与尚未公布事项清单。 |
| [`resources/external_tools.md`](resources/external_tools.md) | 官方现场入口，加上五道作者侧核验（时钟、格式、双盲、赛道、状态）。 |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | 6 篇经会场核实的 SIGCOMM 论文（2001-2015），覆盖六个系统类别，每篇附自检，并有 OpenFlow-CCR / Hedera-NSDI / RED-期刊 / BBR-CACM 误挂防护。 |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | 一个虚构的 flowlet-steering 系统的摘要与引言，按 SIGCOMM 已测量证据弧线重写，before → after。 |
| [`resources/code/README.md`](resources/code/README.md) | 对接共享可复现套件，并给出通用工具无法完成的 SIGCOMM 专属检查（拓扑、trace、尾部测量）。 |

## 安装与使用

作为 Claude Code 插件（本目录是自带 marketplace 清单的自包含插件）：

```bash
# 从仓库克隆目录执行
claude plugin marketplace add ./journals/computer-science/SIGCOMM-Skills
claude plugin install sigcomm-skills
```

也可直接使用文件：每个 `skills/sigcomm-*/SKILL.md` 都是独立指令文件，其 frontmatter 的
`description` 告诉 agent 何时触发。典型调用：

- “这个拥塞控制结果是 SIGCOMM 还是 NSDI 的料？” → `sigcomm-topic-selection`
- “我们 2 月只有一个截稿——给出倒排计划” → `sigcomm-workflow`
- “大修后给了 journal-only 选项——接受还是改投？” → `sigcomm-author-response`
- “在 2 月 2 日（AoE）截稿前审一遍 PDF” → `sigcomm-submission`

## 目录结构

```text
SIGCOMM-Skills/
├── .claude-plugin/              # plugin.json + marketplace.json（声明 12 个 skill）
├── README.md                    # 英文说明
├── README.zh-CN.md              # 本文件
├── LICENSE                      # MIT
├── assets/cover.svg             # 封面图
├── skills/
│   └── sigcomm-<topic>/SKILL.md # 12 个 skill，每个一个目录
└── resources/
    ├── README.md                # 资源指南 + 建议路线
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md           # 对接共享可复现套件
```

## 建议用法

1. **决定投这一年之前** —— `sigcomm-topic-selection` 定范围与赛道，`sigcomm-workflow` 算
   单截稿的时间；范例库展示了以录用形态越过门槛的样子。
2. **搭建阶段** —— `sigcomm-experiments` 与 `sigcomm-reproducibility` 贴着 testbed 用；
   trace 出处与尾部方差刻画无法事后补齐。
3. **写作阶段** —— 对照 worked example 用 `sigcomm-writing-style`，用
   `sigcomm-supplementary` 划分正文/appendix，用 `sigcomm-related-work` 并打开网络经典、
   核实会场归属。
4. **截稿周** —— 对确切的上传候选稿端到端跑一遍 `sigcomm-submission`。
5. **收到结果后** —— 用 `sigcomm-review-process` 判定结果类型，然后
   `sigcomm-author-response`（shepherd 修改或 journal-only 决定），或
   `sigcomm-artifact-evaluation` + `sigcomm-camera-ready`（录用）。

## 2027 锚点事实（带日期的快照，不是永久规则）

- **SIGCOMM 2027** 为 **第 41 届**：**2027 年 8 月 8-12 日，泰国曼谷 Queen Sirikit National
  Convention Center**。CFP 于 2026-10-19 发布。
- 单一正会截稿：论文 **2027-02-02，AoE**（硬截稿、不延期；2026-12-27 时 HotCRP 尚未开放投稿）。
  小修后录用论文的正式出版日 **2027-07-18**。2027 决定日期与终稿截止日尚未公布。
- 赛道：research 与 experience。格式：references 前 12 个单倍行距页（含图表），references
  与可选 appendix 另计，摘要 200 词以内，双盲，ACM `acmart` `[sigplan,review]`，PDF 小于 15 MB。
- 评审：协作式评审、一份共识评审意见，**不设作者回复期**；结果为在 shepherd 监督下小修后录用到
  PACMNET（并受邀到会报告）、大修后 journal-only 选项，或拒稿。
- Chairs：General Chairs Kanchana Kanchanasut、Jim Kurose；Program Chairs Ranjita Bhagwan、
  Nate Foster、Aurojit Panda、Scott Shenker。
- 历史：SIGCOMM 2026（第 40 届，丹佛，2026 年 8 月 17-21 日）摘要 2026-01-30、全文
  2026-02-06（AoE），采用 early-reject / rebuttal / one-shot revision 流程。

## 事实纪律

全包中三类陈述始终可区分：

1. **已核验的周期事实** —— 追溯到 source map 编号来源的日期、上限与规则（如 2027 年 2 月 2 日截稿、
   references 前 12 页规则、无作者回复期的评审模式）。
2. **转述事实** —— 仅由二手渲染承载并如实标注（如经奖项页与作者机构确认的 Test-of-Time 选择）。
3. **尚未公布的条目** —— 注明核对日期并以开放形式陈述（如 journal-only 选项对应的期刊、2027 决定与
   终稿日期、2027 artifact-badge 集合）。

任何在 skills 中把第 2、3 类当作第 1 类陈述的地方都是 bug，须对照官方现场页修正。

## 维护说明

- 上面每个日期都是 **2027 快照**。SIGCOMM 每届重发规则——涉及截稿敏感建议时先打开当年 CFP 与
  HotCRP 截稿页。
- **单截稿** 模型是本会场的核心约束；不要把 NSDI 或 MobiCom 的双截稿/滚动截稿推理搬进来。
- Chairs 每届轮换——命名任何人前先查 organization 页（上面 2027 名单读取于 2026-12-27）。
- 新范例必须通过 [`resources/exemplars/library.md`](resources/exemplars/library.md) 末尾的
  会场核验流程；网络经典中最有名的论文最常被误挂，且 CCR editorial note 不是正会论文。

## 许可

MIT —— 见 [`LICENSE`](LICENSE)。English README: [`README.md`](README.md)。
