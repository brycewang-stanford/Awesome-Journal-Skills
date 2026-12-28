# ASPLOS Skills（中文说明）

面向 **ASPLOS — ACM International Conference on Architectural Support for
Programming Languages and Operating Systems** 的 12 个 agent skills。ASPLOS 由
ACM SIGARCH、SIGPLAN、SIGOPS 三个 SIG 联合主办，是横跨硬件与软件的多学科系统研究
顶会。本包覆盖一次完整 ASPLOS 战役的全弧线：证明工作真正落在
architecture-PL-OS 交叉点上、用 simulator / FPGA / 真实硅片构建硬件级证据、
通过只读前两页的 rapid review 筛选、驾驭一年两个 deadline 加 Major Revision
通道的投稿周期，以及把录用转化为带 ACM artifact badges 的正式出版物。

官方依据复核日期：**2026-12-27**，直接读取线上页面：ASPLOS 2027 Call for Papers、
委员会页、两个 HotCRP 站点、artifact evaluation 各页，以及 ASPLOS 2025、2026 的
征稿。ACM DL 上第 31/32 届 proceedings 页于同日经搜索渲染核对（ACM DL 拒绝自动
读取）。**ASPLOS 2027 的两个投稿关卡都已关闭，ASPLOS 2028 征稿尚未
发布**，因此本包规则均为 2027 届规则。完整证据链与尚未公布的条目见
[`resources/official-source-map.md`](resources/official-source-map.md)。

## ASPLOS 与相邻会议的关键差异

以下 2027 周期机制驱动了各 skill 中的大部分建议，也是从单一社区会议转投过来的
作者最容易踩的坑：

- **四根支柱，交叉优先。** 2027 CFP 考察论文如何推进体系结构、操作系统、编程语言，
  或与三者之一相关的全新领域；rapid review 优先交叉点论文。单一支柱的论文只有在
  取得突破性结果时才受欢迎；普通的单社区论文应改投 ISCA/MICRO、PLDI/POPL 或
  SOSP/OSDI。
- **一届两个 deadline，被拒后须跳过下一轮。** ASPLOS 2027 在 2026 年 4 月 15
  日与 9 月 9 日（均 AoE，无摘要注册截止）收稿；2025 届为三轮，2026 届起为两轮。
  被拒论文不得投下一轮；每位作者每轮最多 4 篇投稿。
- **只读两页的 rapid review。** 第一轮筛选只看每篇投稿的前两页（双盲），多数
  投稿可能止步于此。前两页是生存器官，需要单独工程化。
- **Major Revision 是真实结局。** 除 Accept / Reject 外，部分论文获得修改通道：
  在 notification 后六周的 camera-ready deadline 提交修改稿，且该修改稿本身
  计为一次投稿记录。
- **Rebuttal 有注意力预算。** 无硬性字数上限，但审稿人不被期望阅读超过 800
  词；CFP 将 rebuttal 的职责限定为纠正事实错误与回答审稿人问题，并允许为此加入
  新实验和新数据。
- **参考文献规则带牙齿。** 参考文献不计入 11 页正文，但每条必须写出所有合作者
  完整的名与姓（禁止 "et al."），正文引用编号需超链接到条目，并附 DOI。
- **Artifact 文化与 ACM badges。** 录用后的 artifact evaluation 是 ASPLOS
  传统：`ae.tex` 模板的 Artifact Appendix、协作式评审委员会，以及 Available /
  Functional / Reproducible 三枚徽章（Available 要求公开的归档仓库）。

## Skills 一览

| Skill | 用途 |
| --- | --- |
| [`asplos-topic-selection`](skills/asplos-topic-selection/SKILL.md) | 用跨层删除测试判定去留，在 ASPLOS 与 ISCA/MICRO/HPCA、PLDI/POPL、SOSP/OSDI/EuroSys、SC、MLSys 之间路由，并按证据成熟度选择 deadline。 |
| [`asplos-workflow`](skills/asplos-workflow/SKILL.md) | 运营两闸门的 2027 日历：以 9 月关卡为例的倒计时、按风险分派 owner、为录用/修改/两类拒稿分别准备分支预案。 |
| [`asplos-writing-style`](skills/asplos-writing-style/SKILL.md) | 为 rapid review 工程化第 1-2 页，提炼一句话跨层洞见，分层组织机制章节，在含图表脚注的 11 页内做图预算。 |
| [`asplos-related-work`](skills/asplos-related-work/SKILL.md) | 同时覆盖三个社区的五条文献线，用边界位置而非组件差异做区分，按 2027 双盲规则处理自引与 arXiv。 |
| [`asplos-experiments`](skills/asplos-experiments/SKILL.md) | 让每条 claim 匹配其证据仪器——真实硅片、FPGA、simulator——并声明 cycle-accuracy 局限、调优过的强 baseline、分层 ablation 与诚实的失利结果。 |
| [`asplos-reproducibility`](skills/asplos-reproducibility/SKILL.md) | 按结果捕获机器/模拟器/固件状态，脚本化采集，为评审者可能没有的硬件写三档可获得性声明。 |
| [`asplos-supplementary`](skills/asplos-supplementary/SKILL.md) | 在"自包含的 11 页"与"审稿人不被要求阅读的附录"之间切分内容；用匿名补充材料处理无法引用的自有工作。 |
| [`asplos-artifact-evaluation`](skills/asplos-artifact-evaluation/SKILL.md) | 撰写 `ae.tex` Artifact Appendix，瞄准三枚徽章，搭建评审者可盲走的包结构，为硬件依赖的 claim 准备替代路径。 |
| [`asplos-submission`](skills/asplos-submission/SKILL.md) | 上传前终审：11 页几何、强制模板、全名+DOI 引用格式、匿名清扫、GenAI 披露、AoE 截止前确认 HotCRP 状态为 complete。 |
| [`asplos-review-process`](skills/asplos-review-process/SKILL.md) | 建模分阶段流水线——rapid 筛选、正式评审、author response、Accept/Major Revision/Reject——并定位每阶段作者的真实杠杆。 |
| [`asplos-author-response`](skills/asplos-author-response/SKILL.md) | 把评审意见分入 CFP 认可的类别，按 800 词阅读预算行文，新数据只用于回应具体的审稿意见，并主动开出修改条款。 |
| [`asplos-camera-ready`](skills/asplos-camera-ready/SKILL.md) | 六周内把 decision 变成可出版的 ACM 论文：去匿名 diff、版权表格、修改稿的 change note、徽章与 artifact 集成。 |

## Resources

| 路径 | 内容 |
| --- | --- |
| [`resources/official-source-map.md`](resources/official-source-map.md) | 官方来源（URL + 逐条访问日期，2026-12-27 复核）、已核验的 2027 周期事实、每届需复核的事项清单、机器可读规则块。 |
| [`resources/external_tools.md`](resources/external_tools.md) | 官方在线入口，外加上传前的五个作者侧核验流程（几何、引用、匿名、两页、HotCRP 状态）。 |
| [`resources/exemplars/library.md`](resources/exemplars/library.md) | 五篇经 Influential Paper Award 验证的 ASPLOS 论文，按贡献"形状"组织，各配自检问题与场馆归属防误配指南。 |
| [`resources/worked-examples/01-introduction.md`](resources/worked-examples/01-introduction.md) | 一篇虚构 CXL 分层内存论文的摘要+引言改写（before → after），目标是通过两页 rapid review。 |
| [`resources/code/README.md`](resources/code/README.md) | 共享复现工具包的适配器，外加通用工具做不了的四项硬件检查（模拟器钉版、硬件依赖、固件状态、徽章映射）。 |

## 安装与使用

作为 Claude Code 插件（本目录自带 marketplace manifest，可独立安装）：

```bash
# 在仓库克隆目录下
claude plugin marketplace add ./journals/computer-science/ASPLOS-Skills
claude plugin install asplos-skills
```

也可以直接使用文件：每个 `skills/asplos-*/SKILL.md` 都是独立指令文件，其
frontmatter `description` 告诉 agent 何时触发。典型问法：

- "这篇加速器论文投 ASPLOS 还是 ISCA？" → `asplos-topic-selection`
- "截止前帮我红队审一遍前两页" → `asplos-writing-style`
- "拿到 Major Revision 了，怎么规划这六周？" → `asplos-review-process` + `asplos-camera-ready`
- "把 gem5 实验打包送 artifact evaluation" → `asplos-artifact-evaluation`

## 包结构

```text
ASPLOS-Skills/
├── .claude-plugin/             # plugin.json + marketplace.json（声明 12 个 skill）
├── README.md                   # 英文说明
├── README.zh-CN.md             # 本文件
├── LICENSE                     # MIT
├── assets/cover.svg            # 封面
├── skills/
│   └── asplos-<topic>/SKILL.md # 12 个 skill，一目录一文件
└── resources/
    ├── README.md               # 资源导览 + 建议路线
    ├── official-source-map.md
    ├── external_tools.md
    ├── exemplars/library.md
    ├── worked-examples/01-introduction.md
    └── code/README.md          # 共享复现工具包适配器
```

## 2027 锚点事实（单周期快照，非永久规则）

- ASPLOS 2027：**希腊克里特岛伊拉克利翁，2027 年 4 月 11-15 日**。ASPLOS 2026
  为第 31 届（ACM DL），2026 年 3 月 22-26 日于匹兹堡举行；2025 年第 30 届
  （鹿特丹）是首次 ASPLOS-EuroSys 联合会议。
- 投稿截止：**2026-04-15** 与 **2026-09-09**，均 11:59 PM AoE，HotCRP 提交
  （每周期一个站点），无摘要截止。
- April cycle：response 2026-07-06 至 07-09；notification 2026-07-27。
  September cycle：response 2026-12-01 至 12-04；notification 2026-12-21。
- 格式：正文（含全部文字、图、表、脚注）≤ **11 页**、单倍行距双栏；参考文献
  （不限量）、附录及 GenAI 披露用的致谢不计页；强制使用 ACM `acmart` `sigplan`
  模板、10pt；附录审稿人不被要求也不被鼓励阅读。录用论文与 major revision 可加
  2 页。
- 出版：ACM 全开放获取；机构未加入 ACM Open 时，2027 年 APC 为 $500（ACM/SIG 会员）
  或 $750（非会员）。
- 评审：双盲；先经**两页 rapid review**；rebuttal 阅读预期约 **800 词**；
  结局为 Accept / **Major Revision**（notification 后六周提交，计为一次投稿）
  / Reject。
- Artifact：录用后评审；徽章 **Available / Functional / Reproducible**；
  Artifact Appendix 用 `ae.tex`（camera-ready 中至多 2 页）；第二轮 artifact 截止
  2026-12-29。

## 事实纪律

本包始终区分三类陈述：

1. **已核验的 2027 周期事实**——带日期/上限，可追溯到 source map 的编号来源
   （如 11 页规则、每位作者 4 篇上限）。
2. **推导或二手事实**——明确标注（如录用数，读自搜索结果中显示的 ACM DL
   文字）。
3. **核验时尚未公布的条目**——列在 source map 中，每届复核（如 camera-ready
   确切日期、注册费、ASPLOS 2028 日历）。

若发现任何 skill 把第 2、3 类内容写成第 1 类，请视为 bug 并对照官方页面修正。

## 维护说明

- 上文所有日期与上限均为 **2027 周期快照**。deadline 结构本身在 2025 与 2026
  之间已经变过一次（三轮 → 两轮）；不重开 `asplos-conference.org` 就不要对
  2028 做任何假设。
- 2026-12-27 尚未公布的条目集中列在 source map 的 "Still cycle-volatile" 小节——尤其是
  ASPLOS 2028 日历、2027 届 camera-ready 确切日期与注册费。确认前不得当作事实陈述。
- 程序委员会领导层每届轮换；不存在常设主编，也没有跨年度可援引的政策记忆。
- 新增范例论文时，遵循
  [`resources/exemplars/library.md`](resources/exemplars/library.md) 末尾的
  核验流程——奖项页面只给标题，书目权威以 ACM DL 条目为准。

## 许可

MIT——见 [`LICENSE`](LICENSE)。English version: [`README.md`](README.md)。
