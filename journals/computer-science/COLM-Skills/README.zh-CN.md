# COLM Skills

面向 **COLM（Conference on Language Modeling，语言建模会议）** 投稿的 12 个 agent
skills。COLM 是一个年轻的会议（2023 年 10 月公布，2024 年首届），专为"语言模型本身
就是研究对象"的工作而设：LM 的训练、数据、评测、推理、可解释性与安全。本包覆盖完整
周期——判断项目是否是 COLM 形状、构建抗污染且版本锁定的实验证据、打赢 OpenReview
rebuttal、把 7 月的录用变成 8 月的 camera-ready 和 10 月的现场报告。

官方依据首次核验于 **2026-07-08**，并于 **2026-12-27 直接抓取复核**：COLM 官网已迁至
**`colm.cc`**（`colmweb.org` 现仅显示迁址提示）。已核验 COLM 2026 的 Call for Papers、
Dates、submission instructions、author guide、FAQ、Organizers 页面、COLM blog 与
`proceedings.colm.cc`，以及 COLM 2026 OpenReview group、2024/2025 两届 accepted
papers 列表和 Outstanding Paper Awards 的独立机构报道。完整来源链与唯一仍
**待核实** 的条目（2026 年注册费金额）见 [`resources/official-source-map.md`](resources/official-source-map.md)。

## 当前周期状态（截至 2026-12-28）

**COLM 2026 已举办**（10 月 6-9 日，旧金山 Hilton Union Square；主会 10 月 6-8 日，
workshop 日 10 月 9 日），预论文集已发布于 `proceedings.colm.cc`。它的征稿仍是最近
一次：官方页面上**尚无 COLM 2027 的征稿、日期或地点**。但 COLM 已于 2026 年 12 月 16 日发布
[**COLM 2027 评审准入政策**](https://colmweb.org/colm-blog/2026/12/16/reviewing-admission-policy-2027/)，
直接影响规划：

- 摘要截止比全文早数周，随后逐篇决定是否准入评审。持有 credit 的投稿（来自 COLM
  2025/2026 录用论文、现任 AC 或组委会成员）预计直接准入，其余随机抽取。
- 评审总量约 3,000 篇，每位作者最多 **5 篇**进入评审；准入的论文需缴纳投稿费，金额随征稿
  公布。

据此：

- **规划新工作？** 你面向的是下一届 COLM——日期未公布（2026-12-28 `colm.cc` 上仍无；2026 年的截止在 3 月
  下旬，只是工作假设，不是已公布日期，且 2027 年摘要截止会更早），规划类 skills 以已核验的 2026 日历为模板教学
  周期形状。
- **2026 年被拒？** 走 [`colm-review-process`](skills/colm-review-process/SKILL.md)
  的被拒分支：ICLR / NeurIPS / 下一届 COLM 的转投日历。
- **还在完善 2026 论文的公开版本？**
  [`colm-camera-ready`](skills/colm-camera-ready/SKILL.md) 仍覆盖去匿名、终稿额外 1 页
  与 artifact 发布。

## COLM 与相邻会议的差别

- **LM 是研究对象，不是工具。** COLM 的立会理由是：语言模型技术带来的研究问题在
  ACL/EMNLP（以任务和语言为中心）、ICLR/NeurIPS/ICML（以通用性为中心）和系统类会议
  都放不顺。路由判据见 [`colm-topic-selection`](skills/colm-topic-selection/SKILL.md)。
- **奖项谱系偏爱"测量"。** 2024-2025 两届共 8 篇 Outstanding Paper 中 5 篇是分析、
  测量或评测批判类工作——这是关于审稿人价值观的强先验
  （[`resources/exemplars/library.md`](resources/exemplars/library.md)）。
- **LM 特有的严谨性就是审稿标准：** 污染（contamination）处理、预算对齐的
  baseline、checkpoint 哈希与 API 版本串+查询日期、解码参数披露、算力披露——
  [`colm-experiments`](skills/colm-experiments/SKILL.md) 与
  [`colm-reproducibility`](skills/colm-reproducibility/SKILL.md) 的核心。
- **紧凑的现代机制：** 全程 OpenReview，论文直接在 OpenReview 上公开出版（无 PMLR
  卷、不进 ACL Anthology）；正文**严格 9 页**、引用页数不限；双盲规则明确禁止致谢
  与任何暴露身份的链接；全体作者必须确认 Code of Ethics；LLM 使用政策（沿用 ICLR
  2026 版并放宽轻量辅助）；互惠审稿要求——4 篇及以上投稿的作者自动进入审稿人池。
- **年轻会议的波动性。** 三届办会（2024 费城、2025 蒙特利尔、2026 旧金山），规范与
  政策逐年变动——因此每个 skill 都区分"已核验的 2026 事实"与"官方未写明的条目"。

## Skills 一览

| Skill | 作用 |
| --- | --- |
| [`colm-topic-selection`](skills/colm-topic-selection/SKILL.md) | 用"研究对象测试"在 COLM、ACL/EMNLP、ICLR、NeurIPS/ICML、系统会议与 workshop 之间路由，并权衡投年轻会议的利弊。 |
| [`colm-workflow`](skills/colm-workflow/SKILL.md) | 从 3 月截止倒排一年一次的战役：算力预订、claims 台账、互惠审稿分配表、决策树备忘录、多会议轮转。 |
| [`colm-writing-style`](skills/colm-writing-style/SKILL.md) | 用"关于 LM 的发现"开篇而非榜单差值；每条结论限定在被测模型与规模；正文 9 页自洽。 |
| [`colm-related-work`](skills/colm-related-work/SKILL.md) | 覆盖五条文献带，诚实处理 arXiv 为主与并行工作，核验每条参考文献真实存在，自引保持双盲。 |
| [`colm-experiments`](skills/colm-experiments/SKILL.md) | 顶住四类 LM 特有攻击：数据污染、baseline 不公平、版本漂移、解码敏感性；预算对齐、按真实噪声源报告不确定性。 |
| [`colm-reproducibility`](skills/colm-reproducibility/SKILL.md) | 分层可复现（精确/预算内/漂移中）、四个哈希锁定、缓存 API 原始响应、披露算力、写出逐项的可用性声明。 |
| [`colm-supplementary`](skills/colm-supplementary/SKILL.md) | 在严格 9 页正文与"审计线索"附录之间分配内容：逐字 prompt、调参台账、污染分析、匿名化材料包。 |
| [`colm-artifact-evaluation`](skills/colm-artifact-evaluation/SKILL.md) | 打包权重、数据、prompt 与缓存输出：许可证与 ToS 关卡、一条命令复现一张表、从缓存核验。 |
| [`colm-submission`](skills/colm-submission/SKILL.md) | 上传前终审：9 页上限、LM 特有的身份泄漏扫描、Ethics 确认、LLM 使用披露、互惠审稿人指派。 |
| [`colm-review-process`](skills/colm-review-process/SKILL.md) | 建模 3 月到 7 月的流水线、互惠审稿人池、年轻会议的评分方差、审稿人 LLM 使用规则与被拒分支。 |
| [`colm-author-response`](skills/colm-author-response/SKILL.md) | 规划约 18 天的 rebuttal：用缓存实验回应四类标准质疑、公开让步、写给 AC 看。 |
| [`colm-camera-ready`](skills/colm-camera-ready/SKILL.md) | 把录用变成 OpenReview 上的公开定稿：双向去匿名、兑现 rebuttal 承诺、同步发布 artifact、安排旧金山行程。 |

## Resources

| 路径 | 内容 |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | 26 条带日期的来源、届次状态、访问方式说明、已核验 2026 事实、仅有二手报道的条目与未决/需复查清单。 |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | COLM 2024-2025 全部 8 篇 Outstanding Paper 的定位笔记、自检问题与"防止张冠李戴"守则。 |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | 一个虚构的"刷榜式"首页如何重建为 COLM 形状：现象先行、污染上首页、模型锁定、结论限定。 |
| [`resources/external_tools.md`](resources/external_tools.md) | 官方在线入口与上传前的六道作者侧核验。 |
| [`resources/code/README.md`](resources/code/README.md) | 指向共享 ML 会议可复现工具包，并列出通用工具查不出的五项 LM 特有检查。 |

## 安装与使用

作为 Claude Code 插件（本目录自带 marketplace 清单，可独立安装）：

```bash
# 在仓库克隆目录下
claude plugin marketplace add ./journals/computer-science/COLM-Skills
claude plugin install colm-skills
```

也可直接使用文件：每个 `skills/colm-*/SKILL.md` 都是独立说明文件，frontmatter 中的
`description` 决定触发时机。典型用法：

- "这篇该投 COLM 还是 EMNLP？" → `colm-topic-selection`
- "训练开跑前帮我红队一遍评测设计" → `colm-experiments`
- "5 月 22 日出审稿意见，先把 rebuttal 计划搭好" → `colm-author-response`
- "中了！8 月 7 日前要做完哪些事？" → `colm-camera-ready`

## 建议路线

1. **动笔之前**——先跑 `colm-topic-selection` 的"研究对象测试"；不通过就换会，这个
   包等于帮你省了一年。再对照
   [`resources/exemplars/library.md`](resources/exemplars/library.md) 的获奖谱系，
   看"被 COLM celebrated 的工作"长什么样。
2. **实验期间**——把 `colm-experiments` 的四类攻击清单和 `colm-reproducibility`
   的锁定纪律（哈希、版本串、查询日期、响应缓存）从第一天就装进代码库；事后补装的
   成本是十倍。
3. **写作期间**——`colm-writing-style` 管正文，`colm-supplementary` 管 9 页正文与
   附录的分工，`colm-related-work` 管定位；对照 worked example 的 before/after。
4. **截止周**——`colm-submission` 从头到尾过一遍，机械扫描跑在合成后的 PDF 上；
   合作者侧的政策项（Ethics 确认、LLM 披露、互惠审稿）提前两天完成。
5. **投稿之后**——`colm-review-process` 校准预期；5 月 22 日意见发布当天启动
   `colm-author-response` 的 18 天计划；7 月 8 日放榜后按分支进入
   `colm-camera-ready` 或转投规划。

## 2026 锚点事实（单周期快照，不是永久规则）

- COLM 2026 是**第三届**：旧金山 Hilton Union Square，**2026 年 10 月 6-9 日**
  （主会 10 月 6-8 日，workshop 10 月 9 日）。
- 时间线：摘要 **3 月 26 日** · 全文 **3 月 31 日** · 审稿意见 **5 月 22 日** ·
  rebuttal **5 月 22 日 - 6 月 8 日** · 放榜 **7 月 8 日** · camera-ready
  **8 月 7 日**。
- 格式：正文**严格 9 页**，引用与附录页数不限；可选的 ethics statement、
  reproducibility statement 与致谢各 ≤ 1 页，均不计入页数（致谢仅限终稿——投稿版双盲，
  禁止致谢与暴露身份的链接）。终稿可**额外增加 1 页**用于回应审稿意见。
- 平台：OpenReview（`colmweb.org/COLM/2026/Conference`），2026 年 2 月开放；论文在
  OpenReview 公开出版。
- 政策：全体作者确认 Code of Ethics；按 2026 政策披露 LLM 使用；互惠审稿含
  per-submission 与 per-reviewer 两层要求，4 篇及以上投稿自动入池；每位作者最多
  25 篇投稿（2027 年：最多 5 篇进入评审）。
- 到场：每篇录用论文至少一位作者注册主会；COLM 仅限线下，不支持远程报告。
- 历届：2024 费城（UPenn）· 2025 蒙特利尔 · 2026 旧金山；前两届各评出 4 篇
  Outstanding Paper。

## 事实纪律

全包贯穿三类陈述，刻意保持可区分：

1. **已核验的 2026 事实**——有日期、可追溯到来源表编号（9 页上限、3/26-3/31-5/22-
   6/8-7/8-8/7 日期链、LLM 政策）。
2. **仅有报道的事实**——只见于二手渲染并如实标注（COLM 2024 首届截止日期；2026
   camera-ready 日期——现行 Dates 页已不再显示）。
3. **没有官方答案的条目**——2026 页面未写明：rebuttal 长度上限、最终录用率、artifact
   track；尚未公布：2027 全部日期与投稿费金额；无法读取：2026 年注册费金额（待核实）。绝不写成事实。

若发现任何 skill 把第 2、3 类当第 1 类陈述，视为 bug，对照官方页面修正。

## 维护说明

- COLM 年轻到**以上一切都逐年可变**——三届之内两次跨国换城市、政策每届微调。给出
  任何与截止相关的建议前，先重开 `colm.cc` 与当届 OpenReview group。
- dblp 没有 COLM 会议条目（2026-08-26 访问 `dblp.org/db/conf/colm/` 为 404）；补充文献指引时
  请核对 COLM 官方录用列表与 `proceedings.colm.cc`。
- 新增范文请遵循 [`resources/exemplars/library.md`](resources/exemplars/library.md)
  末尾的核验流程——arXiv 页面上的 "Published at COLM" 横幅只是声明，不是证明。

## 许可证

MIT——见 [`LICENSE`](LICENSE)。English version: [`README.md`](README.md)。
