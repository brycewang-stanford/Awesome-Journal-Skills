# HRI Skills

面向 **HRI —— ACM/IEEE International Conference on Human-Robot Interaction（人与机器人交互国际会议）**
论文的 12 个 agent skills。HRI 是人与机器人交互领域旗舰级的**跨学科**会议，汇聚机器人学、HCI、心理学与
设计等视角，围绕同一个核心问题：人与机器人如何互动。本包覆盖一次 HRI 投稿的完整流程：判断项目属于
HRI 还是应投 CHI、ICRA/IROS、RO-MAN、CoRL 或期刊；在 HRI 的**五个 full-paper track** 中选择正确的
一个；设计能经受跨学科审稿群体审视的 human-subjects 研究（Wizard-of-Oz、被试间/被试内、统计功效、
effect size 与质性严谨性并重、validated scales、IRB）；准备 double-blind 的 **PCS** 投稿及可选的
video；应对**两阶段评审 + rebuttal**；直至完成 ACM+IEEE 双库发表的 camera-ready。

官方依据复核日期：**2026-12-27**（直接抓取）。已核验 HRI 2027（Santa Clara）的 full-papers call、
authorship and anonymization 页面、reviewer guidelines、THRI Revision Option、Short Contributions、
alt.HRI、Late-Breaking Reports、Videos & Demos、Student Design 与注册页面，HRI 2026 full-papers call，
以及 SIGCHI 上 HRI 2027 与 2028 的活动页。ACM Digital Library、IEEE Xplore、dblp 与 IEEE-RAS 最近一次
读取为 2026-07-09。完整记录（含官方页面未说明的事项）见
[`resources/official-source-map.md`](resources/official-source-map.md)。

> 命名冲突提醒：**THRI**（ACM *Transactions on Human-Robot Interaction*）与 **JHRI**（*Journal of
> Human-Robot Interaction*）是**期刊**，不是本会议；**HAI** 与 **RO-MAN** 是**另外的会议**。本包中的
> 事实均不来自它们，除非作为明确的 venue 辨析。

## HRI 与同类会议的区别

以下会议机制（按 2027 cycle 核验）驱动了 skills 中的大部分建议，也对应了从 CHI、纯机器人会议
（ICRA/IROS/CoRL）或心理学背景转投作者最常犯的错误：

- **证据是关于“人”的，而非只是系统。** HRI 的重心是 **human-subjects 研究**。主导问题不是“机器人能不能
  work”，而是“当一个人与它互动时会发生什么”——用真实被试、可辩护的设计、**带 effect size 的统计**、
  以及日益重要的质性严谨性来测量。这是与 ICRA/IROS/CoRL（系统与学习 benchmark 文化）的最大差别。
  2027 call 并不要求 Technical、Systems、Theory and Methods 三个 track 必须有 user study。
- **机器人的 embodiment 是核心。** 与 CHI 的通用 HCI 不同，HRI 要求论文与机器人或人与机器人互动相关
  （无关则 desk reject）；不过 User Studies 论文可以不使用实体机器人。没有机器人的纯屏幕界面研究是 CHI 论文；没有 human-in-the-loop 的自主性结果
  是 ICRA/IROS 论文。
- **五个按贡献类型划分的 track，各对应一个 subcommittee。** Full paper 须在
  **User Studies · Technical · Design · Theory and Methods · Systems** 中恰选其一，由匹配该贡献类型的
  subcommittee 评审。审稿人按“这一类贡献”的标准评判——design 论文不以 User Studies 的标准苛求，反之亦然。
- **double-blind 评审 + rebuttal。** 每篇论文有一个 1AC 与三位外审、一次作者 **rebuttal**（5000 字符，
  不得含链接）、一轮线上讨论、一位在此之后才通读全部材料的 2AC，以及做出决定的 **program-committee
  meeting**。少数有潜力的被拒论文可能被提名到期刊 THRI 修改投稿。
- **video 可选但有用。** HRI 的互动是时序、具身的，补充 **video** 能把它展示出来。HRI 2027 call 写明
  video “not mandatory”，上限为 3 分钟、300 MB。
- **ACM + IEEE，使用 ACM `acmart` 模板。** HRI 由 ACM（SIGCHI / AI SIG）与 IEEE（RAS）联合赞助；录用
  论文同时进入 **ACM DL 与 IEEE Xplore**。Full paper 用 ACM `sigconf` 模板，**8 页**
  （含图，**不含**参考文献）——不是 SIGCHI 格式，也不是 IEEEtran 机器人栏宽。
- **human-subjects 伦理会被执行。** 投稿即受 ACM Policy on Research Involving Human Participants and
  Subjects 约束；IRB/伦理审查、知情同意与诚实报告是审稿群体会主动核查的社区规范。

## Skills

| Skill | 作用 |
| --- | --- |
| [`hri-topic-selection`](skills/hri-topic-selection/SKILL.md) | 在 HRI 与 CHI、ICRA/IROS、RO-MAN、CoRL、THRI 之间用“机器人具身”与“human-in-the-loop”测试选venue，再在五个 HRI track 中选对。 |
| [`hri-workflow`](skills/hri-workflow/SKILL.md) | 从 9 月摘要截止日倒排：rebuttal、PC meeting、camera-ready、3 月会议，并配套 Short Contributions / alt.HRI / LBR / video / Student Design 的并行日历。 |
| [`hri-writing-style`](skills/hri-writing-style/SKILL.md) | 面向跨学科读者构建 HRI 论文：贡献与研究问题前置，hypotheses 与 measures 明确，描述机器人，主张与研究规模相称。 |
| [`hri-related-work`](skills/hri-related-work/SKILL.md) | 覆盖 HRI 的交叉文献（robotics + HCI + psychology + design），以 delta 定位，保持 double-blind 的自引匿名。 |
| [`hri-experiments`](skills/hri-experiments/SKILL.md) | 设计 human-subjects 研究：被试间/被试内、诚实的 Wizard-of-Oz、功效与样本量、**带 effect size 的统计**、mixed methods、validated scales、manipulation check、pre-registration。 |
| [`hri-reproducibility`](skills/hri-reproducibility/SKILL.md) | 让具身的 human-subjects 研究尽量可复现：WoZ 报告、研究材料、机器人行为规格、pre-registration，以及对复现极限的诚实说明。 |
| [`hri-supplementary`](skills/hri-supplementary/SKILL.md) | 在 HRI 的限制内规划可选的 **video**、研究工具与单独上传的附录——按“审稿人判断互动所必须看到的内容”划分。 |
| [`hri-submission`](skills/hri-submission/SKILL.md) | 最终 PCS 审查：摘要+论文两步截止日、track 选择、8 页 `sigconf` 格式、double-blind 排查、human-subjects 声明、desk-reject 排查。 |
| [`hri-review-process`](skills/hri-review-process/SKILL.md) | 建模流程——desk check、1AC + 三外审、rebuttal、线上讨论、2AC、PC meeting、THRI 选项、按 track 的 subcommittee——并指出作者的杠杆所在。 |
| [`hri-author-response`](skills/hri-author-response/SKILL.md) | 写好这唯一一次高杠杆 rebuttal：在 5000 字符内回应三位审稿人与 1AC 的 meta-review，分诊研究设计与统计质疑，只承诺 camera-ready 能兑现的事。 |
| [`hri-artifact-evaluation`](skills/hri-artifact-evaluation/SKILL.md) | 打包代码、机器人行为、数据集与研究材料以开放共享并对接 HRI 可能提供的 ACM 徽章——并诚实说明复现具身人体研究的极限。 |
| [`hri-camera-ready`](skills/hri-camera-ready/SKILL.md) | 去匿名、补全 ACM+IEEE 双库发表元数据（CCS concepts、ORCID、版权表）、定稿 video，并通过 production 检查。 |

## Resources

| 路径 | 内容 |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | 官方来源含 URL 与访问日期；已核验的 HRI 2027 事实；access-method 说明；复查清单。 |
| [`resources/external_tools.md`](resources/external_tools.md) | 官方主页面、直连被拦时的交叉核对来源，以及作者侧核验步骤。 |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | 已核验的 HRI 会议论文（按贡献形态），附 sibling-venue 辨析与自检问题。 |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | 一个虚构社交机器人研究的摘要与引言，按 HRI 结构 before → after 重写。 |
| [`resources/code/README.md`](resources/code/README.md) | 对接共享研究材料/复现工具的适配说明，以及通用工具无法做的 HRI 专属检查。 |

## 安装与使用

作为 Claude Code 插件（本目录是自带 marketplace manifest 的独立插件）：

```bash
# 从仓库克隆目录执行
claude plugin marketplace add ./journals/computer-science/HRI-Skills
claude plugin install hri-skills
```

或直接使用文件：每个 `skills/hri-*/SKILL.md` 都是独立指令文件，其 frontmatter 的 `description`
告诉 agent 何时触发。典型调用：

- “这是 HRI 论文还是该投 CHI/ICRA？” → `hri-topic-selection`
- “这篇该投哪个 HRI track？” → `hri-topic-selection`
- “按 HRI full-paper 规则审我的稿” → `hri-submission`
- “审稿意见来了，帮我写 rebuttal” → `hri-author-response`
- “把 user study 设计到能过 HRI 审” → `hri-experiments`

## 2026/2027 cycle 锚定事实（历史快照，非永久规则）

- HRI 2027 为**第 22 届**，主题 **“Innovative HRI”**：**Santa Clara, California, USA,
  2027-03-08 至 12**。Full-paper **摘要 2026-09-11**、**论文 2026-09-18**（AoE）；**rebuttal
  2026-11-03**；决定 2026-11-30；camera-ready 2026-12-18。**full-paper 截止日已过。**
- HRI 2028 已公布在**日本札幌，2028-03-13 至 17** 举办；截至 2026-12-27，其 call 尚未发布。
- HRI 2026 为**第 21 届**（Edinburgh，2026-03-16 至 19），已结束。
- Full paper：**8 页**（含图，**不含**参考文献），**ACM `acmart` `sigconf`** 格式，**PCS** 门户，
  **五个 track**，**double-blind** 评审 + **rebuttal**，发表于 **ACM DL 与 IEEE Xplore**。
  2027 其他 track：**Short Contributions** 与 **alt.HRI**（2026-10-01）、**Videos & Demos** 与
  **Student Design**（2026-11-20）、**LBR**（2026-12-08）。

## 事实纪律

本包区分三类陈述并保持可辨识：

1. **已核验 HRI 2027 事实** —— 带日期/篇幅并可追溯至 source map 中编号来源（如五个 track、8 页篇幅、
   含 rebuttal 的评审、video 限制、PCS）。
2. **转述事实** —— 仅经二手渲染读到并如实标注（如 HRI 2024 录用数）。
3. **尚未公布或官方未说明项** —— 列在 source map 的复查清单中（如 HRI 2028 的所有截止日与规则、
   是否采用 conditional acceptance、是否有单独的 IEEE 步骤）。

若任何陈述以第 1 类口吻呈现第 2、3 类内容，视为 bug，须对照官方页面修正。

## 维护说明

- 上述每个日期与篇幅都是 **cycle 快照**。HRI 每届重新决定其结构——包括 track 名称、摘要/论文两步、
  rebuttal 格式——请以当届 full-papers call 为准。
- HRI 无常任主编，各届轮换 chair。不要把**会议**与 **THRI**/**JHRI** 期刊混淆。
- 新增 exemplar 论文时，遵循 [`resources/exemplars/library.md`](resources/exemplars/library.md)
  末尾的核验流程——著名机器人或熟悉的量表名并不能证明它是一篇 HRI **会议**论文（许多在 THRI、JHRI、
  IJSR 或 CHI）。

## License

MIT —— 见 [`LICENSE`](LICENSE)。English version: [`README.md`](README.md)。
