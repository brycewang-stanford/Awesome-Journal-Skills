# IEEE VIS 技能包

面向 **IEEE VIS（IEEE 可视化会议）** 投稿的十二个智能体技能。IEEE VIS 是数据可视化领域的旗舰会议，自
**2021 年起**将原先分立的 SciVis、InfoVis、VAST 合并为一个统一会议，其完整论文（full papers）以
**期刊论文形式发表于 IEEE TVCG（可视化与计算机图形学汇刊）**。本技能包覆盖 VIS 投稿全流程：判断选题是否
适合 VIS（以及归属六大领域中的哪一个），还是应投向 EuroVis、CHI、SIGGRAPH 或 TVCG 期刊通道；构建以
**任务驱动**的设计与与贡献类型相匹配的证据；打包**作者可选双盲**的 PCS 投稿及其补充视频与开放材料；应对
带有**条件接收（conditional accept）第二轮**的**两阶段评审**；并完成 TVCG 终稿与图形可复现性印章
（Graphics Replicability Stamp）。

**2026-12-27 复核**：**IEEE VIS 2027**（芝加哥，2027 年 11 月 7–12 日）的论文征稿、投稿指南、领域模型
（Area Model）、审稿专长描述词、评审说明、短论文与开放实践页面，以及组委会页面，均已在 ieeevis.org 上直接阅读，
另核对了 IEEE VGTC/TVCG 模板页。**下一个截止日：摘要（必交），2027-03-21，23:59 AoE。** 完整追溯（含官方页面尚未定下的事项）见
[`resources/official-source-map.md`](resources/official-source-map.md)。

> 范围混淆提醒：IEEE VIS **不是** IEEE VR，也**不是** ISMAR——它们是同属 PCS/VGTC 的姊妹会议但各自征稿。
> 本包无任何事实源自它们。

## VIS 与姊妹会议的关键差异

以下机制（依 2027 周期核实）驱动了各技能中的大部分建议，也是来自 CHI、视觉/机器学习会议或图形学会议的作者
最容易犯错之处：

- **论文即期刊文章。** VIS 完整论文发表于 **IEEE TVCG**（领域顶刊），以期刊标准评判并同时获得会议展示席位
  ——即“期刊一体化”模式。
- **两阶段评审含真实第二轮。** 首轮结果包含**条件接收**：入选论文进入完整的修订—再评审周期，只有真正完成
  “必需修改（required changes）”的论文才最终被接收——属期刊式 revise-and-review，而非一次性反驳。
- **通过 PCS（Precision Conference System）投稿，隶属 VGTC 学会。** 在 PCS 中依次选择学会 VGTC → 会议
  VIS 2027 → 通道 Full Papers，而非 HotCRP、OpenReview 或 CMT。
- **IEEE VGTC/TVCG 模板与 9+2 页预算。** 使用 TVCG Journal Track 模板：**正文最多 9 页，另加最多 2 页**
  （参考文献、补充材料索引、图片来源说明；致谢在评审后加入）。既不是 `acmart`，也不是随手沿用的双栏 IEEEtran 习惯。
- **六大领域、按领域分派。** 自 2021 年统一以来，VIS 按**主领域**分派每篇论文——理论与实证、应用、系统与
  绘制、表示与交互、数据变换、分析与决策——由各领域论文主席（Area Paper Chairs）负责。
- **作者可选双盲。** 匿名化被推荐但非强制——在旗舰会议中较为少见，作者须每个周期自行慎重决定。
- **2027 新规。** 凡有 DOI 的参考文献必须给出 DOI（大量缺失可能被直接拒稿）；新增补充材料索引
  （Supplemental Materials Index）；可选的作者贡献声明；“关键词”改称审稿专长描述词（reviewer expertise
  descriptors）；由 AI 生成的图、视频或主要研究贡献须在评审阶段于补充材料中披露。
- **补充视频与开放实践文化。** 评审常观看视频；**图形可复现性印章**（GRSI / TVCG 印章）与开放实践计划奖励
  共享且可复现的代码与数据。（研究类工作建议预注册 preregistration，但 2027 开放实践页面未列入。）

## 技能列表

| 技能 | 作用 |
| --- | --- |
| [`vis-topic-selection`](skills/vis-topic-selection/SKILL.md) | 在 IEEE VIS 与姊妹会议（EuroVis、PacificVis、CHI、SIGGRAPH、TVCG 期刊通道）间选路，并按贡献类型与证据成熟度选定六大领域之一。 |
| [`vis-workflow`](skills/vis-workflow/SKILL.md) | 从摘要截止日倒排年度周期：完整论文、两阶段评审、条件接收第二轮、TVCG 终稿与现场展示。 |
| [`vis-writing-style`](skills/vis-writing-style/SKILL.md) | 搭建可视化骨架：首页给出任务驱动的贡献、以任务论证每个编码、评估与贡献类型匹配、诚实陈述局限。 |
| [`vis-related-work`](skills/vis-related-work/SKILL.md) | 覆盖可视化各条脉络（VIS 各领域、EuroVis/CGF、PacificVis、邻近 HCI/图形学），写“差异优先”的定位，并保持自引双盲。 |
| [`vis-experiments`](skills/vis-experiments/SKILL.md) | 让证据匹配贡献类型：带功效分析与效应量的感知/受控研究、色盲安全编码、基准测试、设计研究验证。 |
| [`vis-reproducibility`](skills/vis-reproducibility/SKILL.md) | 构建开放实践叙事：诚实的开放材料声明、研究预注册、来源追溯、可运行归档。 |
| [`vis-supplementary`](skills/vis-supplementary/SKILL.md) | 按“决定性证据”原则在受评的 9 页正文与补充材料（含一等公民地位的视频）之间划分内容。 |
| [`vis-submission`](skills/vis-submission/SKILL.md) | PCS 终审：摘要—论文两段截止、TVCG 模板与 9+2 预算、必填 DOI、AI 使用披露、可选双盲排查、开放材料、拒稿风险分诊。 |
| [`vis-review-process`](skills/vis-review-process/SKILL.md) | 建模评审流程——六领域分派、主审/副审/外审/junior 审稿人、两阶段条件接收第二轮——并指出作者可发力之处。 |
| [`vis-author-response`](skills/vis-author-response/SKILL.md) | 撰写条件接收的“修改摘要”，将每项必需修改映射到具体改动；若某届开放首轮回应也可使用（VIS 2027 日程未安排）。 |
| [`vis-artifact-evaluation`](skills/vis-artifact-evaluation/SKILL.md) | 通过独立志愿者复现，将已接收论文的材料包转化为图形可复现性印章，并完成开放实践披露。 |
| [`vis-camera-ready`](skills/vis-camera-ready/SKILL.md) | 去匿名、补全 TVCG 期刊元数据、将开放材料链接永久化、通过 IEEE 制作核查。 |

## 资源

| 路径 | 内容 |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | 十七行编号来源（含 URL 与访问日期）、届次状态说明、已核实的 2027 事实、与 2026 届的变化、访问方法说明、官方页面尚未定下的事项清单以及机器可读规则块。 |
| [`resources/external_tools.md`](resources/external_tools.md) | 官方页面与交叉核对来源（供网关阻断时使用），以及作者侧核查步骤。 |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | 五篇经存档核实、跨五种贡献类型的 IEEE VIS/TVCG 论文（含 Test-of-Time 获奖者）及自检问题。 |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | 一个虚构的“不确定性编码”研究的摘要与引言，按 VIS 结构改写的前后对照。 |
| [`resources/code/README.md`](resources/code/README.md) | 通往仓库共享复现工具的适配器，以及通用工具无法完成的 VIS 专属核查。 |

## 安装与使用

作为 Claude Code 插件（本目录是自带 marketplace 清单的独立插件）：

```bash
# 在仓库克隆目录下
claude plugin marketplace add ./journals/computer-science/VIS-Skills
claude plugin install vis-skills
```

或直接使用文件：每个 `skills/vis-*/SKILL.md` 都是独立指令文件，其 frontmatter 的 `description` 告诉
智能体何时触发。典型调用：

- “这是 VIS 论文还是该投 EuroVis/CHI？归哪个领域？” → `vis-topic-selection`
- “按 IEEE VIS 完整论文规则审我的稿” → `vis-submission`
- “拿到条件接收——规划第二轮修订” → `vis-author-response`
- “把材料包准备好去申请图形可复现性印章” → `vis-artifact-evaluation`

## 2027 周期锚定事实（周期快照，非永久规则）

- IEEE VIS 2027 将于 **2027 年 11 月 7–12 日**在**美国伊利诺伊州芝加哥**举行。摘要截止（必交）
  **2027-03-21**，完整论文 **2027-03-31**，补充材料 **2027-04-07**，首轮通知 **2027-06-06**，第二轮稿件
  **2027-07-01**，最终通知 **2027-07-15**，终稿 **2027-08-08**（均为 23:59 AoE；2026-12-27 核查）。作者名单须在
  摘要截止时完整，之后不能增加作者。IEEE VIS 2026（波士顿，2026 年 11 月 9–13 日）已举行。
- 发表：**IEEE TVCG**，期刊一体化。投稿：**PCS**（VGTC 学会）。评审：**两阶段、作者可选双盲**，含
  **条件接收第二轮**。评审人：**主审 + 副审 + 一名外审**（主审可另邀一名可选的 **junior** 审稿人）。
  模板：**IEEE VGTC/TVCG**，**9+2** 页。短论文：**4+1** 页，VGTC 会议格式，收录于 IEEE Xplore 会议论文集（非 TVCG）；2027 届截止
  **2027-04-30** 23:59 AoE，官方页面仍标注为“初步日期”（Preliminary）。

## 事实纪律

本包区分三类陈述，并使各技能保持可辨：

1. **已核实的 2027 事实**——附带日期/预算并可追溯到来源表中的编号来源（如 TVCG 发表、9+2 预算、两阶段评审、
   六领域模型）。
2. **转述或初步事实**——如实标注（如 VIS 2027 短论文日期，官方页面称其为初步日期）。
3. **官方页面尚未定下的事项**——如实写明并定期复查（如 VIS 2027 的注册费与论文报告形式，2026-12-27 时尚未公布；
   海报日期的星期与 2026 年相符，与 2027 年不符）。

若任何陈述以第 1 类口吻呈现第 2/3 类内容，视为缺陷，应对照官方页面修正。

## 维护说明

- 以上每个日期与预算都是**周期快照**。VIS 每届重新决定其结构——包括领域边界、评审人数规则、是否强制双盲——
  因此每年动手前先在当届征稿页核实。
- **会议**没有常设主编，主席逐届轮换。TVCG（**期刊**）有自己的编委会，但 VIS 论文经**会议征稿**进入，而非
  独立向 TVCG 投稿——切勿混淆两条入口。
- 新增示例论文时，遵循
  [`resources/exemplars/library.md`](resources/exemplars/library.md) 末尾的核验流程——熟悉的系统名并不
  能证明其为 IEEE VIS 论文（可能来自 EuroVis、CHI 或 SIGGRAPH）。

## 许可

MIT——见 [`LICENSE`](LICENSE)。English version: [`README.md`](README.md)。
