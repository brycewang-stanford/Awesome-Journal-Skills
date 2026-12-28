# PPoPP Skills

面向 **PPoPP —— ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming**
论文的 12 个 agent skills。PPoPP 是并行与并发编程的顶级论坛：面向并行的语言、编译器与运行时；
lock-free/wait-free 数据结构与并发正确性证明；GPU/加速器与 NUMA 性能工程；并行算法；以及大规模
可扩展性研究。本包覆盖一次 PPoPP 投稿的完整流程：判断项目属于 PPoPP 还是应投 PLDI、CGO、POPL、
ASPLOS 或 SC；构建 PPoPP 论文需要的**双重证据 —— 并发正确性 *与* 实测并行性能**；准备双栏 double-blind
的 HotCRP 投稿；应对 **author-response rebuttal**；直到完成 camera-ready 并获得 ACM
artifact 徽章。

官方依据复核日期：**2026-12-27**，直接读取线上页面：PPoPP 2026（悉尼）与 PPoPP 2027（盐湖城）
research track 的 call、Important Dates 与 artifact evaluation 页面，2027 届委员会页，sigplan.org 与
sigarch.org 公告，以及 PPoPP HotCRP 站点。ACM Artifact Review and Badging 政策与 ACM Digital Library
拒绝自动读取，最近一次核对为 2026-07-09（经搜索渲染）。**PPoPP 2027 投稿已截止（camera-ready 截止
2027-01-15），未发现 PPoPP 2028 征稿。** 完整记录（含尚未公布的事项）见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## PPoPP 与同类会议的区别

以下会议机制（按 2026/2027 cycle 核验）驱动了 skills 中的大部分建议，也对应了从 PLDI、POPL、CGO
或 HPC/systems 会议转投作者最常犯的错误：

- **它是关于并行性的 SIGPLAN 研讨会，而非编译器或语义会议。** PPoPP 奖励*核心就是*并发与并行性能的
  工作。巧妙的编译器 pass 属于 **CGO/PLDI**；并发新逻辑属于 **POPL**；机器/微架构结果属于
  **ASPLOS/HPCA**。PPoPP 要的是并行编程的教益。
- **双栏 ACM 格式，10 页紧凑。** 投稿使用**双栏 `acmart` `sigplan`** 会议模板（10pt），**正文含图
  10 页**，**参考文献不计且不限**，**不允许附录**（可另交 PDF 或 ZIP 补充材料，由审稿人自行决定是否
  阅读）。既不是
  PLDI 的单栏篇幅，也不是 IEEE 框 —— 两种习惯都不要带过来。
- **Double-blind，且有真实 rebuttal。** 评审为 **double-blind**；设有 **author-response** 阶段
  （rebuttal），reviewer 匹配可能用 **TPMS**，PC 之外另有 **External/Extended Review Committee
  (ERC)**。
- **四会同周。** PPoPP 在 **HPCA / CGO / PPoPP / CC** 联合周内举办（2026 悉尼；2027 盐湖城），因此
  会场与注册共用，但论文日历与 artifact 委员会由 PPoPP 自行负责。
- **独特的 artifact 徽章政策。** 每篇论文至多获 **Functional *或* Reusable** 之一；**Results
  Reproduced** 与 **Artifacts Available** 分别评定，后者须有永久性公开存档。PPoPP **不设 "Results
  Replicated"**。
- **AI 使用须披露，作者名单锁定。** 生成式 AI 的使用须在 Acknowledgments 中完整披露；投稿截止后不得
  增删作者。
- **被拒论文自动参与 poster 评选。** 未获常规报告的论文自动列入 **poster track** 考虑，入选者的**两页摘要收入会议
  录** —— 是真实的第二结果，而非安慰邮件。
- **双重证据门槛：正确性与可扩展性（本包的归纳，不是 call 的明文规则）。** 2027 call 写明的评审依据是
  "technical merit and accessibility"，并要求说明问题重要性、与已有工作比较、准确陈述贡献。实践中应同时证明：并发下正确（race、linearizability、
  内存模型）*且*确实可扩展（speedup 曲线、核数、NUMA 效应、GPU occupancy），并对真实 baseline。

## Skills

| Skill | 作用 |
| --- | --- |
| [`ppopp-topic-selection`](skills/ppopp-topic-selection/SKILL.md) | 在 PPoPP 与同类会议（PLDI、CGO、POPL、ASPLOS、HPCA、SC、SPAA、OOPSLA）间选路，用“并行性是不是贡献本身？”测试与联合周日历判断。 |
| [`ppopp-workflow`](skills/ppopp-workflow/SKILL.md) | 从夏季截止日倒排年度计划，经 rebuttal、通知、录用后 AE 轮、camera-ready 与联合周报告。 |
| [`ppopp-writing-style`](skills/ppopp-writing-style/SKILL.md) | 用双栏构建并行编程骨架：首页给出并发+性能论断、可扩展性叙事、10 页纪律。 |
| [`ppopp-related-work`](skills/ppopp-related-work/SKILL.md) | 覆盖并行编程各 lane（运行时、lock-free 结构、内存模型、GPU），写 delta-first 定位并保持自引匿名。 |
| [`ppopp-experiments`](skills/ppopp-experiments/SKILL.md) | 让证据匹配论断：并发正确性与实测可扩展性 —— speedup 曲线、核数扫描、NUMA/GPU、方差与诚实 baseline。 |
| [`ppopp-reproducibility`](skills/ppopp-reproducibility/SKILL.md) | 让并行结果可复现：钉死硬件/拓扑、thread pinning、seed、warm-up，以及评审者复跑的环境描述。 |
| [`ppopp-supplementary`](skills/ppopp-supplementary/SKILL.md) | 按决策重要性划分 10 页正文与补充材料/artifact —— 决定录用的证明与完整扫描须保持可读。 |
| [`ppopp-submission`](skills/ppopp-submission/SKILL.md) | HotCRP 终审：双栏模板与 10 页篇幅、double-blind 清扫、摘要、对 PC+ERC 的 conflict、desk-reject 分诊。 |
| [`ppopp-review-process`](skills/ppopp-review-process/SKILL.md) | 建模流程 —— double-blind、PC+ERC、TPMS 匹配、rebuttal、决定与自动 poster 考量 —— 及作者杠杆点。 |
| [`ppopp-author-response`](skills/ppopp-author-response/SKILL.md) | 为性能/并发论文写 rebuttal：在三天窗口内用数字而非形容词回答缺 baseline 与能否扩展之问。 |
| [`ppopp-artifact-evaluation`](skills/ppopp-artifact-evaluation/SKILL.md) | 在录用后的 AE track，用可复现并行测量赢得 PPoPP 徽章（Functional/Reusable、Reproduced、Available）。 |
| [`ppopp-camera-ready`](skills/ppopp-camera-ready/SKILL.md) | 去匿名、补全 ACM 版权/元数据、把 artifact DOI 永久化、通过双栏会议录的 ACM 生产检查。 |

## Resources

| 路径 | 内容 |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | 带 URL 与访问日期的来源；已核验 2026/2027 事实；访问方式说明；尚未公布事项清单。 |
| [`resources/external_tools.md`](resources/external_tools.md) | 官方入口与网关阻断时的交叉核对来源，以及作者端核查清单。 |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | 经存档核验的 PPoPP 论文，覆盖并行编程多种贡献形态，附自检问题。 |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | 虚构 lock-free 索引研究的摘要与引言按 PPoPP 弧线重写，before → after。 |
| [`resources/code/README.md`](resources/code/README.md) | 指向共享 replication-package 工具，并给出通用套件无法完成的并行测量检查。 |

## 安装与使用

作为 Claude Code 插件（本目录是自带 marketplace manifest 的独立插件）：

```bash
# 从仓库克隆处
claude plugin marketplace add ./journals/computer-science/PPoPP-Skills
claude plugin install ppopp-skills
```

也可直接使用文件：每个 `skills/ppopp-*/SKILL.md` 都是独立指令文件，其 frontmatter `description`
告诉 agent 何时触发。典型调用：

- “这篇该投 PPoPP 还是 CGO/PLDI/ASPLOS？” → `ppopp-topic-selection`
- “按 PPoPP research-track 规则审我的稿” → `ppopp-submission`
- “审稿人说不 scale —— 规划 rebuttal” → `ppopp-author-response`
- “把 artifact 准备到 PPoPP 徽章标准” → `ppopp-artifact-evaluation`

## 目录结构

```text
PPoPP-Skills/
├── .claude-plugin/            # plugin.json + marketplace.json（声明 12 个 skill）
├── README.md                  # 英文说明
├── README.zh-CN.md            # 本文件
├── LICENSE                    # MIT
├── assets/cover.svg           # 封面
├── skills/
│   └── ppopp-<topic>/SKILL.md # 12 个 skill，各一目录
└── resources/
    ├── README.md
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md
```

## 建议用法

1. **动笔前** —— 先跑 `ppopp-topic-selection`；PPoPP 在边缘与 CGO/PLDI/ASPLOS 重叠，先确认并行性
   就是贡献。浏览 exemplars 看有持久影响的 PPoPP 结果长什么样。
2. **构建证据时** —— 让 `ppopp-experiments` 与 `ppopp-reproducibility` 贴着研究；可扩展性曲线与
   race-freedom 论证在机器不在后无法补做，硬件/拓扑须在运行时钉死记录。
3. **写作时** —— 用 `ppopp-writing-style` 对照 worked example 打磨双栏正文，用 `ppopp-supplementary`
   划分 10 页正文/artifact，用 `ppopp-related-work` 做 delta-first 定位。
4. **截止周** —— 用 `ppopp-submission` 对终稿 PDF 与 double-blind 逐项过审。
5. **投稿后** —— 用 `ppopp-review-process` 校准预期，用 `ppopp-author-response` 应对 rebuttal，随后
   `ppopp-artifact-evaluation` 与 `ppopp-camera-ready` —— 若结果不利，则用 `ppopp-topic-selection`
   的路由表改投。

## 2026/2027 周期锚点事实（历史快照，非永久规则）

- PPoPP 2026 为**第 31 届**：澳大利亚悉尼，**2026 年 1 月 31 日 – 2 月 4 日**，与 **HPCA/CGO/CC 2026**
  同周。全文投稿 **2025-09-01**；author response **2025-11-02 至 04**；通知 **2025-11-10**；artifact
  提交 **2025-11-24**；artifact 通知 **2026-01-05**；终稿 **2026-01-09**（征稿页标注 TBC）。
- PPoPP 2027 为**第 32 届**：美国盐湖城，**2027 年 3 月 20–24 日**，与 **HPCA/CGO/CC 2027** 同周；
  投稿 **2026-08-03**（`ppopp27-summer.hotcrp.com`，官方仅列此一轮）；author response **2026-10-13
  至 15**；通知 **2026-10-26**；artifact 提交 **2026-11-09**、通知 **2026-12-14**；终稿
  **2027-01-15**。HotCRP 显示 420 篇投稿录用 69 篇。
- 格式：**双栏 `acmart` `sigplan`**，**10 页**正文含图，**参考文献不限**，**不允许附录**，摘要
  **100–400 词**。评审：**double-blind** 加 **author-response rebuttal**。Artifact：
  **Functional/Reusable、Reproduced、Available**（无 "Replicated"）。
- 出版：ACM 全开放获取（CC-BY 或 CC-BY-NC-ND）；机构未加入 ACM Open 时，2027 年 APC 为 $500（ACM 或
  SIG 会员）或 $750（非会员）。

## 事实纪律

本包区分三类陈述，skills 的写法保持其可区分：

1. **已核验 2026/2027 事实** —— 带日期/篇幅并追溯到 source map 中的编号来源（如 10 页双栏篇幅、
   double-blind rebuttal、artifact 徽章政策）。
2. **转述事实** —— 仅经二手渲染读到并如实标注（如超出已具名 chairs 的完整组委名单）。
3. **尚未公布或官方未说明的事项** —— 注明核对日期（如 PPoPP 2028 的一切、camera-ready 页数、rebuttal 是否
   限长）。

若任何陈述以第 1 类口吻呈现第 2/3 类内容，视为 bug，对照官方页面修正。

## 维护说明

- 以上日期与篇幅都是**周期快照**。PPoPP 每届重定结构 —— 包括一年是一轮还是两轮投稿（2027 届
  HotCRP 虽名为 “summer”，官方仅列一轮）—— 每年先在当前 Important Dates 页面核验 cadence。
- PPoPP 无常任 editor-in-chief；chairs 每届由 ACM SIGPLAN 任命轮换。
- PPoPP 与 CGO 同周，但 2027 届各有独立的 artifact 委员会；每个 cycle 需确认由哪个委员会负责、适用
  哪些截止日与徽章集。

## License

MIT —— 见 [`LICENSE`](LICENSE)。English version: [`README.md`](README.md)。
