# ACM CCS Skills

面向 **ACM CCS（ACM Conference on Computer and Communications Security）** 论文的 12 个 agent
skills。CCS 是 SIGSAC 的旗舰会议，与 IEEE S&P、USENIX Security、NDSS 并称计算机安全"四大顶
会"。本包覆盖一个 CCS 周期的完整流程：判断安全贡献是否适合 CCS、构建能抵御审稿人攻击的证据、
准备匿名的 HotCRP 投稿、通过 ethics 与 responsible disclosure 门槛、熬过双周期评审与 rebuttal，
以及完成 ACM camera-ready 与可选的 artifact evaluation。

官方依据首次核验于 2026-07-08，并于 **2026-12-27 直接抓取复核**：**CCS 2027** Call for Papers、
主页、新闻栏、组委会页面与 HotCRP 站点。本包现以 **CCS 2027（美国亚特兰大，2027 年 10 月 11-15 日）**
为准；第一周期摘要截止 **2027 年 1 月 11 日**，全文截止 **1 月 15 日**（均为 AoE 23:59）。CCS 2026
（海牙，2026 年 11 月 15-19 日）已举行，仅作为带标注的历史保留。官网新闻栏仍称已发布的 CFP 为待定稿的
草案，故每次截止前请重新打开官方页面。完整追溯（含主办方尚未公布的事项）见
[`resources/official-source-map.md`](resources/official-source-map.md)。

## CCS 与同类会议的区别

以下 CCS 2027 机制驱动了大部分 skill 建议，也是来自其他安全会议或 ML/理论会议的作者最常踩的坑：

- **两个评审周期，一个会议。** CCS 每年在 HotCRP 上运行第一与第二两个周期。一篇论文只进入一个
  周期；**第一周期被拒的论文当年不得再投**。选周期是策略决定，不是形式。
- **摘要注册强制且先行。** 标题、摘要、作者名单、单位与 track 须在摘要截止前填好，之后冻结；
  每位作者的 ORCID iD 也须在此前填好。CCS 2027 第一周期摘要与全文截止仅隔 **4 天**（第二周期隔 7 天）。
- **硬性 12 页 ACM `sigconf` 正文。** 未改动的双栏 ACM 模板下 12 页，不含参考文献与标注清楚的
  appendix。压缩空白或改边距会触发 desk-reject。录用论文的最终版**总计不超过 15 页**（CCS 2027），
  含参考文献与 appendix。
- **R0 初筛为 2027 年新增。** 全文截止后不久，track chairs 会直接拒掉明显不成熟的论文，因此贡献、评测与
  可读性必须一眼可见。
- **匿名投稿，自引用第三人称。** 未正确匿名的论文会不经评审直接 desk-reject。
- **"Open Science" appendix 强制**（2027）：放在正文与参考文献之后，列出评审所需全部 artifact 及其访问方式，
  不需要 artifact 也须声明。匿名 URL 须在全文截止前同时写入论文与 HotCRP；内容可在 3 天宽限期内上传，
  之后不得改动。
- **"Ethical Considerations" appendix 为必需**（涉及人类被试、用户数据或真实漏洞的工作）——2027 年
  放在正文与参考文献之后，不计页数。IRB/ERB 批准既非必要也非充分。
- **2027 年 AI 辅助写作无需披露；研究过程中使用 AI 则须说明**，写在方法章节。（CCS 2026 曾要求披露
  全部使用。）虚构参考文献可能被 desk-reject。
- **不接收 SoK 或 survey 论文**（2026 与 2027 均如此）。
- **撤稿受限**：全文提交后，仅在特殊情况下并经 Program Chairs 批准方可撤稿。
- **决定不是二元的。** Accept、minor revision（本周期内修改）、reject。
- **录用后可选 artifact evaluation。** CCS 2026 授予 ACM badge——Available、Functional、Reusable、Results
  Reproduced，印在论文首页；2027 年的 call for artifacts 尚未发布。
- **审稿人具攻击性。** SIGSAC PC 会攻击你的 threat model，寻找让攻击变简单的假设，并要求 defense
  面对 adaptive attacker。

## Skills

- `ccs-topic-selection`：按 threat model 与贡献类型在 CCS、IEEE S&P、USENIX Security、NDSS、
  PETS、密码学会议之间选会——而非按声望。
- `ccs-workflow`：管理双周期年度日程——摘要注册、全文、rebuttal、通知、artifact evaluation、
  camera-ready，以及四大顶会的 deadline-hopping 日历。
- `ccs-writing-style`：把 threat model 放上首页，校准攻防主张，压缩进 12 页双栏 `sigconf`。
- `ccs-related-work`：覆盖四大顶会与专门会议文献，以及 CVE/advisory 记录，并保持自引匿名。
- `ccs-experiments`：构建攻击演示、adaptive-attack defense 评测，以及经验证的 measurement。
- `ccs-reproducibility`：将主张映射到证据，锁定版本与预算，诚实说明无法公开的 artifact。
- `ccs-supplementary`：按评审状态而非方便在 12 页正文与 appendix（含 ethics 章节）之间切分。
- `ccs-artifact-evaluation`：为 ACM badge ladder 打包攻击、防御与 measurement，每个核心结果一条命令。
- `ccs-submission`：HotCRP 终审——摘要注册、页数与模板、匿名清扫、ethics 章节、篇数上限、一稿多投。
- `ccs-review-process`：建模双周期流程、决定类别、ethics 审查，以及作者杠杆所在。
- `ccs-author-response`：把异议映射到 threat model、证据、ethics，用匿名且有证据锚点的 rebuttal 回应。
- `ccs-camera-ready`：把录用转成正确的 ACM DL 条目——去匿名、rights form、badge 放置、disclosure
  时机与现场报告。

## Resources

- [`resources/official-source-map.md`](resources/official-source-map.md)：官方来源、URL 与访问
  日期、CCS 2027 日程、2026 到 2027 的变化对照表、尚未公布事项的清单。
- [`resources/external_tools.md`](resources/external_tools.md)：官方入口与投稿前的作者自查项。
- [`resources/exemplars/library.md`](resources/exemplars/library.md)：六篇经元数据核验的 CCS 论文
  （四篇 Test-of-Time），跨六种贡献类型，附自查问题与防误标指南。
- [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md)：
  一个虚构 side-channel 摘要与引言按 CCS 首页结构重写，before → after。
- [`resources/code/README.md`](resources/code/README.md)：共享可复现工具包的适配器，加上通用工具无法
  完成的 CCS 专属检查。

## 安装与使用

作为 Claude Code 插件（本目录是带 marketplace manifest 的自包含插件）：

```bash
# 在仓库克隆中
claude plugin marketplace add ./journals/computer-science/ACM-CCS-Skills
claude plugin install acm-ccs-skills
```

或直接使用文件：每个 `skills/ccs-*/SKILL.md` 都是独立指令文件，frontmatter 的 `description`
告诉 agent 何时触发。典型调用：

- "这个 side-channel 结果该投 CCS 还是 S&P？" → `ccs-topic-selection`
- "按 CCS 投稿规则审查我的稿子" → `ccs-submission`
- "评审意见来了——帮我规划 rebuttal" → `ccs-author-response`
- "把我的 exploit 打包做 artifact evaluation" → `ccs-artifact-evaluation`

## 目录结构

```text
ACM-CCS-Skills/
├── .claude-plugin/          # plugin.json + marketplace.json（声明 12 个 skill）
├── README.md                # 英文说明
├── README.zh-CN.md          # 本文件
├── LICENSE                  # MIT
├── assets/cover.svg         # 封面
├── skills/
│   └── ccs-<topic>/SKILL.md # 12 个 skill，每个一个目录
└── resources/
    ├── README.md            # 资源导览 + 建议路线
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md       # 共享可复现工具包适配器
```

## 建议流程

1. **动笔前**——先跑 `ccs-topic-selection`；若 threat model 不适合 CCS，本包已为你省下一个周期。
   浏览 exemplars library，看看经久不衰的 CCS threat model 长什么样。
2. **构建时**——把 `ccs-experiments` 与 `ccs-reproducibility` 放在代码旁；adaptive-attack 三件套与
   版本锁定越早装越省事，deadline 周再补代价更高。
3. **写作时**——正文用 `ccs-writing-style`，正文/appendix/ethics 切分用 `ccs-supplementary`，对四大
   顶会与 CVE 记录的定位用 `ccs-related-work`；对照 worked example 的 before/after。
4. **Deadline 周**——先敲定作者名单与 ORCID iD，尽早注册摘要，然后完整跑 `ccs-submission`，含匿名、模板检查与 ethics 章节。
5. **投稿后**——用 `ccs-review-process` 把握时间预期，评审意见到达时用 `ccs-author-response`，录用后
   用 `ccs-camera-ready` 与可选的 `ccs-artifact-evaluation`，被拒则做四大顶会 re-routing。

## 事实纪律

本包区分三类陈述，且 skill 保持它们可辨：

1. **已核验并标注届次的事实**——带日期/上限，且追溯到 source map 中带编号的来源（如 12 页正文、双周期结构、
   各周期截止日期）。
2. **转述事实**——仅见于二手来源并如此标注。
3. **截至 2026-12-28 官方未写明或尚未公布的事项**——在 source map 中如实列出，绝不当作事实（如 CCS 2027 的 rebuttal 格式、
   CCS 2027 的 call for artifacts）。

若发现 skill 中把第 2、3 类材料当作第 1 类陈述，视为 bug，对照官方页面修正。

## CCS 2027 锚点事实（2026-12-27 官方页面所示；使用前请重新打开 CFP）

- CCS 2027：**美国亚特兰大，2027 年 10 月 11-15 日**。所有投稿截止均为 AoE（UTC-12）23:59。
- 第一周期：摘要注册 **1 月 11 日**，全文 **1 月 15 日**，在线 artifact **1 月 18 日**，R0/R1 早期拒稿通知
  **3 月 3 日**，rebuttal **3 月 15-22 日**，通知 **4 月 14 日**，camera-ready **2027 年 7 月 5 日**。
- 第二周期：摘要注册 **4 月 12 日**，全文 **4 月 19 日**，在线 artifact **4 月 22 日**，R0/R1 早期拒稿通知
  **6 月 2 日**，rebuttal **6 月 21-28 日**，通知 **7 月 14 日**，camera-ready **2027 年 8 月 8 日**。
- 格式：未改动的 ACM `sigconf` 双栏格式 · 投稿正文 **12 页**，不含参考文献、标注清楚的 appendix 与补充材料 ·
  最终版**总计不超过 15 页**。
- 匿名投稿 · 作者名单、标题、摘要、单位与 track 在摘要截止时冻结 · 届时全体作者须有 ORCID iD ·
  全体作者须在全文截止前确认投稿条款 ·
  Open Science appendix · 需要时的 ethics appendix · 每作者每周期最多 **7 篇** ·
  第一周期被拒当年不得再投。
- 可选 artifact evaluation；录用论文在 ACM Digital Library 开放获取。非 ACM Open 机构的作者可能需付 APC，
  CCS 2027 的 call 没有写金额；另一 ACM 会议（[EuroSys 2027](https://2027.eurosys.org/cfp.html)，2026-12-28 读取）引用的 ACM
  2027 年补贴价为会员 500 美元、非会员 750 美元。

**CCS 2026（历史，已截止）：** 海牙，2026 年 11 月 15-19 日。Cycle A 摘要 1 月 7 日 / 全文 1 月 14 日 / 通知
4 月 9 日；Cycle B 摘要 4 月 22 日 / 全文 4 月 29 日 / 通知 7 月 17 日。APC：ACM/SIG 会员 250 美元，非会员
350 美元（2026 年补贴价，不是 2027 年数字）。

## 维护说明

- 上述每个日期与上限都是 **CCS 2027 官方页面 2026-12-27 的快照**；涉及 deadline 的建议前，请重新打开当年
  `sigsac.org/ccs/CCS<year>` CFP 与该周期的 HotCRP 站点。
- 官方页面截至 2026-12-28 没有写明或尚未公布的事项列在 source map 中：rebuttal 格式、HotCRP 投稿链接、
  注册费与 2027 年 call for artifacts。公布前不得当作事实。
- CCS 的 chairs 与政策每届重设，且两个周期之间可能不同；把期刊包沿用的"编辑连续性"假设视为错误。
- 新增 exemplar 论文时，遵循 [`resources/exemplars/library.md`](resources/exemplars/library.md)
  末尾的核验流程——著名的安全成果未必就是 CCS 论文。

## License

MIT，见 [`LICENSE`](LICENSE)。English version: [`README.md`](README.md)。
