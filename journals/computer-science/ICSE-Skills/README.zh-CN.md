# ICSE Skills（中文说明）

面向 **ICSE（IEEE/ACM International Conference on Software Engineering，国际
软件工程大会）** 投稿的 12 个 agent skills。ICSE 是软件工程研究社区的旗舰会议。
本包覆盖一次完整的 ICSE 投稿战役：判断项目属于 research track 还是应改投
co-located track 或兄弟会议、构建经得起 SE 实证审稿人审计的证据、按开放科学
要求组装 double-anonymous 的 HotCRP 投稿、应对 Accept / Major Revision /
Reject 三分决定模型，直至 camera-ready 与 ACM badge 认证的 artifact 交付。

官方依据首次核验于 2026-07-08，并于 **2026-12-27 对照在线页面重新核验**：
ICSE 2028 Research Track call、Q&A 与组委会页面，ICSE 2027 research track、
NIER、Journal-first、artifact-evaluation 与 open-science 页面，以及 ICSE 2026
HotCRP 页面（本次为直接抓取；2026-07-08 那次只能经由搜索引擎渲染读取）。其余
ICSE 2026 记录与 SIGSOFT/ICSE 奖项页面沿用 2026-07-08 的核验。完整来源链与官方页面尚未说明的事项见
[`resources/official-source-map.md`](resources/official-source-map.md)。

## ICSE 与相邻投稿目标的关键差异

以下 2028 周期已核验的机制，决定了本包大部分建议的走向，也是从 ML 会议或
SE 期刊转投 ICSE 的作者最容易踩的坑：

- **一年只有一个周期。** ICSE 2028 与 ICSE 2027 一样只设单一投稿周期（强制
  abstract 截止 2027-06-23，正文截止 2027-06-30，均 AoE）——不同于 2025/2026
  的双周期模式。错过截稿就是错过一年。以上日期取代本包 2026-11-24 的读数
  （06-24 / 07-01），使用前请重新打开征稿页。
- **Major Revision 是真实的决定类别。** 首轮决定（2027-10-22）分为 Accept、
  Major Revision、Reject；MR 论文约有四周修改期（11-19 截止），12-20 出终局
  决定。ICSE 2026 的 321 篇录用中有 189 篇经由 Major Revision 通道。
- **早拒与互惠审稿（2028 新增）。** 初审意见全部为负面的论文在 response 阶段
  之前直接拒稿；每篇投稿须提名一位合格的潜在审稿人；不设 bidding 阶段。
- **五条公开评审标准，verifiability 在列。** Novelty、Rigor、Relevance、
  Verifiability & Transparency，以及 2028 新增的 Presentation 被明确打分；
  会有一位审稿人检查 artifact，复现包是评审材料，不是事后补丁。
- **硬性 10 页盒子。** 正文 ≤ 10 页（**含 appendix**、图表），另加 2 页仅限
  references；必须使用 ACM Primary Article Template（`sigconf`、`review`、
  `anonymous`）——ICSE 2027 用的是 IEEE 模板，每年都要重查——格式篡改被明文
  列为 desk-reject 事由。不存在无限附录。
- **开放科学是默认值。** 共享是默认预期，*不*共享须在投稿表单与论文中说明理由
  （ICSE 2027 要求在 Conclusion 之后设 Data Availability 小节）。评审为
  double-anonymous，评审期 artifact 必须匿名化。
- **参考文献真实性。** 经确认含幻觉或伪造参考文献的投稿直接 desk-reject；
  生成式 AI 产生的内容须在 Acknowledgements 中披露。
- **实证证据文化。** threats-to-validity 小节、research question 契约、效应
  量、真实 subject programs 都是审稿人群体强制执行的社区规范，即使没有条文。

## Skills 一览

| Skill | 作用 |
| --- | --- |
| [`icse-topic-selection`](skills/icse-topic-selection/SKILL.md) | 用双问题适配测试在 research track、NIER/SEIP/SEIS/Demos、FSE/ASE/ISSTA/MSR/ICSME 及 journal-first 通道之间路由。 |
| [`icse-workflow`](skills/icse-workflow/SKILL.md) | 从 2027-06-30 倒排单周期年历：9 月 28 日至 10 月 1 日 response、10 月决定、11 月冲刺、2028 年 5 月夏威夷。 |
| [`icse-writing-style`](skills/icse-writing-style/SKILL.md) | 搭建实证 SE 论文骨架：RQ 契约、有实据的动机、非套话的 threats 小节、10 页压缩术。 |
| [`icse-related-work`](skills/icse-related-work/SKILL.md) | 横扫 ACM DL/IEEE Xplore/dblp 的五条文献线，写 delta 先行的定位段，保持自引双盲。 |
| [`icse-experiments`](skills/icse-experiments/SKILL.md) | 让证据匹配论断形状：真实 subjects、公平 baselines、SE 惯例的统计与效应量、定性研究严谨性、防污染的 LLM 消融。 |
| [`icse-reproducibility`](skills/icse-reproducibility/SKILL.md) | 构建 verifiability 叙事：availability statement、挖掘与 LLM 研究的溯源锚定、匿名但可运行的复现包。 |
| [`icse-supplementary`](skills/icse-supplementary/SKILL.md) | 按"评审地位"在 10 页正文与复现包之间分配内容——决定性内容不得只存在于包内。 |
| [`icse-submission`](skills/icse-submission/SKILL.md) | HotCRP 上传前的最终审计：强制 abstract、互惠审稿人提名、10+2 ACM 格式、机械化匿名检查、开放科学项、desk-reject 风险分级。 |
| [`icse-review-process`](skills/icse-review-process/SKILL.md) | 建模评审流水线——五标准、早拒、response、Major Revision、12 月终局——并指出作者真正有杠杆的位置。 |
| [`icse-author-response`](skills/icse-author-response/SKILL.md) | 写好两次发言：9 月按标准映射的 response，与 11 月经得起复审的修改台账。 |
| [`icse-artifact-evaluation`](skills/icse-artifact-evaluation/SKILL.md) | 把录用论文的复现包转化为 ACM badge：Available（DOI 存档）、Reusable（评审员友好文档），赶上 1 月窗口。 |
| [`icse-camera-ready`](skills/icse-camera-ready/SKILL.md) | 用好 camera-ready 多出的一页，系统化去匿名，把 availability 链接永久化，通过 ACM 出版检查。 |

## Resources 一览

| 路径 | 内容 |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | 19 条官方来源（URL + 访问日期）、已核验的 2028 周期事实、官方页面尚未说明的事项清单。 |
| [`resources/external_tools.md`](resources/external_tools.md) | 官方在线入口，以及五轮作者侧核验——第一轮就是"今年跑几个周期"。 |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | 5 篇经档案核验的真实 ICSE 论文，覆盖五种贡献形状，其中 3 篇为 Most Influential Paper 得主，附自检问题。 |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | 一篇虚构 flaky-test 论文的摘要与引言，按评审标准（2027 为四条，2028 为五条）逐步重写（before → after）。 |
| [`resources/code/README.md`](resources/code/README.md) | 指向仓库级复现包工具的适配层，并列出通用工具查不出的 ICSE 专属检查项。 |

## 安装与调用

作为 Claude Code 插件使用（本目录自带 marketplace 清单，可独立安装）：

```bash
# 在仓库克隆目录下
claude plugin marketplace add ./journals/computer-science/ICSE-Skills
claude plugin install icse-skills
```

也可以直接把每个 `skills/icse-*/SKILL.md` 当作独立指令文件使用：frontmatter
中的 `description` 描述了触发场景。典型调用示例：

- "这篇该投 ICSE 还是 ISSTA？" → `icse-topic-selection`
- "按 ICSE research track 规则审计我的稿子" → `icse-submission`
- "拿到 Major Revision 了，帮我规划这四周" → `icse-author-response`
- "把 artifact 准备好去拿 badge" → `icse-artifact-evaluation`

## 目录结构

```text
ICSE-Skills/
├── .claude-plugin/           # plugin.json 与 marketplace.json（声明 12 个 skills）
├── README.md                 # 英文说明
├── README.zh-CN.md           # 本文件
├── LICENSE                   # MIT
├── assets/cover.svg          # 封面
├── skills/
│   └── icse-<主题>/SKILL.md  # 12 个 skill，一目录一文件
└── resources/
    ├── README.md             # 资源导览与推荐路线
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md        # 指向共享复现包工具
```

## 建议用法

1. **动笔之前**：先跑 `icse-topic-selection`；在单周期年历下，投错会场或
   证据早熟一档都要付出一整年的代价。同时翻一遍 exemplars library，看被
   十年后见之明认证过的 ICSE 贡献长什么样。
2. **设计研究期间**：把 `icse-experiments` 与 `icse-reproducibility` 放在
   代码库旁边；设计期点名的 threat 还来得及缓解，挖掘期锚定的溯源到六月就
   补不回来了。
3. **写作期间**：正文对照 worked example 用 `icse-writing-style`，正文/包
   分层用 `icse-supplementary`，定位用 `icse-related-work`。
4. **截稿周**：6/23 前注册 abstract，然后对最终 PDF 与复现包从头到尾执行
   `icse-submission`。
5. **投稿之后**：用 `icse-review-process` 校准预期；9 月与 11 月冲刺用
   `icse-author-response`；之后进入 `icse-artifact-evaluation` 与
   `icse-camera-ready`——若 12 月结果不利，则回到 `icse-topic-selection`
   的改投路由表。

## 2028 周期锚点事实（快照，非永久规则）

- ICSE 2028 为第 **50** 届：美国夏威夷 Hilton Waikoloa Village，**2028 年
  4 月 29 日 – 5 月 7 日**（主会 5 月 3–5 日）。General Chair Rick Kazman；
  Program Co-Chairs Yuanfang Cai、Lars Grunske。
- Research track：单一周期；abstract（强制）2027-06-23，正文 2027-06-30，
  均 23:59:59 AoE；HotCRP 站点"即将开放"（2026-12-27 尚未建立）。
- 流水线：author response 2027-09-28 至 10-01（官方标注为"3 days"）·
  放榜 2027-10-22 · Major Revision 截止 2027-11-19 · 直接录用 camera-ready 2027-11-25 · MR 终局决定
  2027-12-20 · MR camera-ready 2028-01-28。
- 格式：ACM Primary Article Template（`sigconf,review,anonymous`）· 正文
  ≤ 10 页（含图表与 appendix）· 另加 2 页仅限 references · camera-ready 多给
  1 页正文。
- 评审：double-anonymous；互惠审稿、无 bidding、早拒；标准 = Novelty、
  Rigor、Relevance、Verifiability & Transparency、Presentation；受 ICSE Open
  Science 政策约束。
- 历史：ICSE 2027（第 49 届，都柏林，2027-04-25 至 05-01）提前一年采用同样
  的单周期（2026-06-23 / 06-30），使用 IEEE 模板。
- 背景：ICSE 2026（第 48 届，里约热内卢，2026-04-12 至 04-18）双周期共收
  1,469 篇、录用 321 篇（约 22%），其中 189 篇经由 Major Revision。

## 事实纪律

本包区分三类陈述，skills 的写法保证三类可辨：

1. **已核验的 2028 周期事实**——带日期/页数预算，且能在 source map 中追溯到
   编号来源（如 10+2 页模型、2027-06-30 截稿、五条标准的完整定义）。
2. **转述事实**——仅经由二手渲染读取并明确标注。
3. **官方页面尚未说明的条目**——注明查阅日期，以"待解决问题"而非事实的
   口吻表述（如 2028 artifact 截止日、response 格式上限、注册规则、互惠
   审稿人资格）。

若发现任何 skill 把第 2、3 类内容写成了第 1 类的口吻，请视为 bug，对照官方
页面修正。

## 维护说明

- 上述日期与预算均为 **2028 周期快照**。ICSE 每届重设自身结构——投稿周期数
  在 2026 与 2027 之间变过，模板在 2026–2028 间经历 ACM → IEEE → ACM——所以
  每年第一件事是核验周期数与模板。
- 截至 2026-12-27 官方页面尚未说明的条目已列入 source map——尤其是
  2028 HotCRP 地址、2028 Open Science 政策页、互惠审稿人资格、2028 NIER /
  journal-first / artifact call、author-response 格式、注册费用。公布之前不得
  当作事实陈述。
- ICSE 没有常任编辑部；chairs 每届轮换。不要把期刊包里"主编连续性"式的假设
  带到这里。
- 新增范文请遵循 [`resources/exemplars/library.md`](resources/exemplars/library.md)
  末尾的核验流程——companion volume 论文不能当作 research-track 范文。

## 许可证

MIT，见 [`LICENSE`](LICENSE)。English version: [`README.md`](README.md).
