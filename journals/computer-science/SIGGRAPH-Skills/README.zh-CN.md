# SIGGRAPH Skills

面向 **ACM SIGGRAPH Technical Papers（技术论文）项目** 论文的 12 个 agent skills。SIGGRAPH 是计算机
图形学旗舰会议，与姊妹会议 **SIGGRAPH Asia** 一起，其 Journal Paper 以特刊形式发表于 **ACM Transactions on
Graphics（TOG）** 期刊。本包覆盖一次 SIGGRAPH 投稿的完整流程：判断项目属于 SIGGRAPH 还是应投
Eurographics/EGSR、SGP、SCA 或视觉会议；构建能经受领域专家审稿人审视的**可见**图形学证据（teaser、
结果视频、与最强先前方法的正面对比、计时）；准备 **Linklings** 投稿及其“建表、论文、上传”三个截止日；
应对单轮评审中的 **1000 词 rebuttal**、Technical Papers Committee 会议与**条件录用后的第二阶段核验**；
直到完成 TOG camera-ready 并交付可运行、可申请 replicability stamp 的代码。

官方依据首次核验于 2026-07-09，并于 **2026-12-27 重新核验**：**SIGGRAPH 2027** 技术论文完整 call、
FAQ、匿名政策与 reviewer-instructions 页面（直接抓取）、SIGGRAPH Asia 2027 公告页、SIGGRAPH Asia
2026 call（2026-11-24 读取，为最近一次公布的 Asia 规则）、ACM SIGGRAPH 作者须知与 ACM TOG 作者指南
（两者拒绝自动抓取，沿用此前的搜索引擎渲染读数），以及 Graphics Replicability Stamp Initiative。完整记录（含届次状态与仍为 待核实 的一项）见
[`resources/official-source-map.md`](resources/official-source-map.md)。

**届次状态（2026-12-27）：** **SIGGRAPH 2027** 完整 call 已发布（阿纳海姆，2027 年 8 月 8-12 日）。
截止日均为 22:00 UTC：**2027-01-21**（form，作者名单锁定）、**2027-01-28**（论文）、**2027-01-29**
（上传、利益冲突，以及每位合作者的审稿承诺）。2026 年的 dual-track 选择与 7 页上限已取消，改为单一
track，并以 9 页作为 Conference 录用的资格线。**SIGGRAPH Asia 2027**（东京，2027 年 11 月 30 日至
12 月 3 日）的 call 尚未发布。

## SIGGRAPH 与同类会议的区别

以下会议机制（按 SIGGRAPH 2027 核验）驱动了 skills 中的大部分建议，也对应了从视觉会议（CVPR/ICCV）、
可视化会议（VIS）或专门图形学 symposium 转投作者最常犯的错误：

- **标准是期刊文章。** 以 Journal Paper 录用的论文以特刊形式发表于 **ACM Transactions on Graphics
  （TOG）**——SIGGRAPH 2027 即 **TOG 第 46 卷第 4 期**——带期刊 DOI 与卷期归属；Conference Paper 则
  收入 SIGGRAPH Conference Proceedings。
- **单一 track，两种录用（2027 新规）。** 作者不再选择 track。每篇投稿都按 Journal Paper 标准、用**单一
  6 级尺度**（Strong Reject … Strong Accept）评审。rebuttal 之后，若主要弱点是验证或对比不足，委员会
  可将**不超过 9 页**的投稿改以 **Conference Paper** 录用。
- **合作者须承担审稿（2027 新规）。** 每位合作者须在 2027-01-29 前于 Linklings 确认审稿承诺；漏确认或
  未完成审稿都会导致论文被 desk reject。
- **每年两个周期。** SIGGRAPH 北美（约 1 月截止，夏季办会）与 SIGGRAPH Asia（约 5 月截止，12 月办会）
  ——被拒论文自然改投下一周期。两者规则可能不同：最近一次公布的 Asia call（2026）仍是 dual-track、7 页。
- **双盲评审。** call 明确写明：审稿人不知作者身份，反之亦然。投稿使用
  `\documentclass[acmtog,anonymous,review]{acmart}`，删去致谢，补充材料保持匿名，并遵守**匿名政策**
  ——自截止日前两周（2027-01-14）起禁止宣传（arXiv 预印本仍允许）。
- **简短、纯文本 rebuttal。** 收到评审后，作者仅有**一轮 ≤1000 词、纯文本**（无图、无视频、无 URL）
  用于纠正事实错误——随后 **Technical Papers Committee 会议**决定，**条件录用**论文还须通过**第二
  阶段**委员核验。
- **走 ACM `acmart` 路线，期刊格式。** 要求 **`acmart` ≥ 2.21**，`acmtog` 格式不得改动。**没有页数
  上限**；正文 ≤9 页（不含参考文献，图表计入，PDF 内不得有附录）才保留 Conference 录用的可能。投稿
  系统为 **Linklings**。
- **结果视频是首要证据。** 运动、时序连贯性与渲染 artifact 无法以静图呈现；审稿人会观看结果视频，
  因此它是一等交付物（且提交时须持有每一帧的授权）。
- **社区自办 replicability，而非 ACM 徽章。** 图形学对 artifact evaluation 的对应物是 **Graphics
  Replicability Stamp（GRSI）** 与 **Code Replicability in Computer Graphics（CRCG）**——志愿者
  重建你的代码并复现结果，经 Software Heritage 存档——在录用后评定，独立于评审。

## Skills

| Skill | 作用 |
| --- | --- |
| [`siggraph-topic-selection`](skills/siggraph-topic-selection/SKILL.md) | 在 SIGGRAPH、SIGGRAPH Asia、direct-to-TOG 与同类会议（CVPR/ICCV、CHI/UIST、Eurographics/EGSR/SGP/SCA/HPG/I3D）之间选路，并决定是否控制在 9 页以内，用 visual-result、capability-axis 与 model-swap 测试判断。 |
| [`siggraph-workflow`](skills/siggraph-workflow/SKILL.md) | 从截止日倒排两个年度周期的计划，经 form、论文、上传三步、rebuttal、委员会决定、条件录用第二阶段、TOG camera-ready 与现场报告。 |
| [`siggraph-writing-style`](skills/siggraph-writing-style/SKILL.md) | 构建 SIGGRAPH 首页弧线：撑起全文的 teaser、位于可度量轴上的图形学贡献、可见的结果、acmart 篇幅纪律。 |
| [`siggraph-related-work`](skills/siggraph-related-work/SKILL.md) | 覆盖图形学文献 lane（渲染、几何、动画、仿真、成像、learning-for-graphics），按能力差定位，并在 SIGGRAPH/SA/TOG/EG/EGSR/SGP/SCA 之间正确归属。 |
| [`siggraph-experiments`](skills/siggraph-experiments/SKILL.md) | 让可见证据匹配图形学论断：忠实的正面对比、带视觉的质量指标、ablation，以及在既定硬件上等质量的计时。 |
| [`siggraph-reproducibility`](skills/siggraph-reproducibility/SKILL.md) | 构建结果可复现性：确定性重生成、钉死场景/网格/权重与硬件、诚实的容差，以及可运行的代码+资产发布。 |
| [`siggraph-supplementary`](skills/siggraph-supplementary/SKILL.md) | 打磨补充材料——尤其是结果视频——并按决策重要性划分正文与补充材料的证据。 |
| [`siggraph-submission`](skills/siggraph-submission/SKILL.md) | Linklings 终审：三个截止日、acmart ≥2.21、9 页 Conference 资格线、审稿承诺、代表图与结果视频、desk-reject 分诊。 |
| [`siggraph-review-process`](skills/siggraph-review-process/SKILL.md) | 建模流程——单一 6 级尺度、primary/secondary/tertiary 审稿人、rebuttal、委员会会议、条件录用+第二阶段、Journal 或 Conference 决定——及作者杠杆点。 |
| [`siggraph-author-response`](skills/siggraph-author-response/SKILL.md) | 撰写 ≤1000 词纯文本 rebuttal，为关键审稿人纠正事实错误，并规划条件录用的修改清单。 |
| [`siggraph-artifact-evaluation`](skills/siggraph-artifact-evaluation/SKILL.md) | 申请 Graphics Replicability Stamp（GRSI/CRCG）：确定性结果复现、随附资产、Software Heritage 存档——而非 ACM 徽章方案。 |
| [`siggraph-camera-ready`](skills/siggraph-camera-ready/SKILL.md) | 清除条件、补全 ACM TOG 期刊元数据与 rights/DOI、定稿结果视频与代表图、将代码/数据链接永久化。 |

## Resources

| 路径 | 内容 |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | 带 URL 与访问日期的编号来源；已核验 SIGGRAPH 2027 事实；最近公布的 SIGGRAPH Asia 规则；访问方式说明；未决与易变事项清单。 |
| [`resources/external_tools.md`](resources/external_tools.md) | 官方入口与网关阻断时的交叉核对来源，以及作者端核查清单。 |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | 五篇经存档核验的 SIGGRAPH 论文，覆盖五种贡献形态（1997-2022），附自检问题与同类会议护栏。 |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | 虚构实时云渲染论文的 teaser、摘要与引言按 SIGGRAPH 弧线重写，before → after。 |
| [`resources/code/README.md`](resources/code/README.md) | 指向共享可复现性工具，并给出通用套件无法完成的 SIGGRAPH 专用检查（结果视频、确定性重生成、资产、计时）。 |

## 安装与使用

作为 Claude Code 插件（本目录是自带 marketplace manifest 的独立插件）：

```bash
# 从仓库克隆处
claude plugin marketplace add ./journals/computer-science/SIGGRAPH-Skills
claude plugin install siggraph-skills
```

也可直接使用文件：每个 `skills/siggraph-*/SKILL.md` 都是独立指令文件，其 frontmatter `description`
告诉 agent 何时触发。典型调用：

- “这篇该投 SIGGRAPH 还是 Eurographics/CVPR？” → `siggraph-topic-selection`
- “按 SIGGRAPH 技术论文规则审我的稿” → `siggraph-submission`
- “拿到评审了——起草 1000 词 rebuttal” → `siggraph-author-response`
- “把代码准备到 Graphics Replicability Stamp 标准” → `siggraph-artifact-evaluation`

## 目录结构

```text
SIGGRAPH-Skills/
├── .claude-plugin/               # plugin.json + marketplace.json（声明 12 个 skill）
├── README.md                     # 英文说明
├── README.zh-CN.md               # 本文件
├── LICENSE                       # MIT
├── assets/cover.svg              # 封面
├── skills/
│   └── siggraph-<topic>/SKILL.md # 12 个 skill，各一目录
└── resources/
    ├── README.md
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md            # 指向共享可复现性工具
```

## 建议用法

1. **动笔前** —— 先跑 `siggraph-topic-selection`；SIGGRAPH 与视觉会议及图形学 symposium 高度重叠，
   选会议、周期与篇幅很重要。浏览 exemplars 看十年影响力的 SIGGRAPH 贡献长什么样。
2. **构建结果时** —— 让 `siggraph-experiments`、`siggraph-supplementary` 与
   `siggraph-reproducibility` 贴着工作；结果视频与忠实的 baseline 对比无法在最后一周临时补做。
3. **写作时** —— 用 `siggraph-writing-style` 对照 worked example 打磨 teaser 与首页弧线，用
   `siggraph-related-work` 做能力差定位。
4. **截止周** —— 先在较早的 form 截止日前完成 submission form（作者锁定），让每位合作者在 Linklings
   填好利益冲突并确认审稿承诺，再用 `siggraph-submission`
   对终稿 PDF、视频与代表图逐项过审。
5. **投稿后** —— 用 `siggraph-review-process` 校准预期，用 `siggraph-author-response` 应对 rebuttal
   与任何条件录用修改，随后 `siggraph-camera-ready` 与 `siggraph-artifact-evaluation` —— 若结果
   不利，则用 `siggraph-topic-selection` 的路由表改投下一周期。

## 周期锚点事实（快照，非永久规则）

- **SIGGRAPH 2027**（2026-12-27 核验）：**阿纳海姆会议中心，2027 年 8 月 8-12 日**。form
  **2027-01-21**，论文 **2027-01-28**，上传+利益冲突+审稿承诺 **2027-01-29**（均 22:00 UTC）；rebuttal
  **03-08 至 03-15**，决定 **04-05**，修改稿 **05-04**，终稿 **05-11**，出版 **2027-07-23**（**TOG 第
  46 卷第 4 期**）。非 ACM Open 机构的 APC：call 所列为会员 USD 500 / 非会员 USD 750。
- **SIGGRAPH Asia 2027**：东京，2027 年 11 月 30 日至 12 月 3 日；技术论文 call 尚未发布。
- SIGGRAPH 2026（历史）为**第 53 届** ACM SIGGRAPH：**洛杉矶会议中心，2026 年 7 月 19-23 日**。技术论文
  submission form **2026-01-15**，论文 **2026-01-22**，上传与利益冲突 **2026-01-23**（均 22:00 UTC）；rebuttal
  **2026-03-05 至 03-12**；**1,177** 篇投稿、录用 **327** 篇（Journal 132、Conference 195）；发表为 **TOG 第 45 卷第 4 期**。
- SIGGRAPH Asia 2026（历史）：**马来西亚吉隆坡，2026 年 12 月 1-4 日**；技术论文 form **2026-05-05**，全文
  **2026-05-12**（上传 05-13，23:59 AoE）；dual-track，7 页。
- SIGGRAPH 2027 评审：单轮，**双盲（double-blind）**、每篇至少四份完整审稿，用
  **6 级尺度**，含 **≤1000 词纯文本 rebuttal**、**Technical Papers Committee 会议**，以及**条件
  录用+第二阶段**核验。格式：**acmart ≥ 2.21**；无页数上限，Conference 录用须 **≤9 页**。
  投稿系统：**Linklings**。

## 事实纪律

本包区分三类陈述，skills 的写法保持其可区分：

1. **已核验事实** —— 注明届次、带日期/篇幅并追溯到 source map 中的编号来源（如 SIGGRAPH 2027 的 9 页
   Conference 资格线、1000 词 rebuttal、acmart ≥ 2.21 要求）。
2. **转述事实** —— 仅经二手渲染读到并如实标注（如 SIGGRAPH 2025 的投稿及录用数据）。
3. **核验期不可确定项** —— 明确标为 待核实（目前仅剩 2027 年优惠 APC 是否适用于 TOG 论文）。

若任何陈述以第 1 类口吻呈现第 2/3 类内容，视为 bug，对照官方页面修正。

## 维护说明

- 以上日期与篇幅都是**周期快照**。SIGGRAPH **每年两届**并每届重定结构——每次先核验是哪个周期及其
  确切 **UTC** 截止时间。
- 会议由轮换的 **Technical Papers Chair** 与 **Technical Papers Committee** 主持，而非常任
  editor-in-chief——即便 Journal Paper 是 TOG 期刊文章。不要将会议路径与 ACM TOG 的 rolling 直投流
  （另有其 EiC）混为一谈。
- 新增 exemplar 论文时，遵循
  [`resources/exemplars/library.md`](resources/exemplars/library.md) 末尾的核验流程 —— 熟悉的
  方法名并不能证明该论文发表于 SIGGRAPH（许多首发于 Eurographics、SGP、SCA 或 UIST）。

## License

MIT —— 见 [`LICENSE`](LICENSE)。English version: [`README.md`](README.md)。
