---
name: jos-submission
description: 当你要把一篇稿件投向《软件学报》(Journal of Software, JOS) 并需要在提交前做一次完整的在线投稿审计时使用。覆盖 jos.org.cn 在线投稿系统的账号与流程、2026 年版排版样例与本刊参考文献样式、中英文题目/摘要/关键词/中图分类号、软件学科栏目定位（研究论文/综述/专刊）、一稿多投与学术规范承诺、基金与通信作者信息、以及退稿风险的自查，帮助你在提交前把《软件学报》(Journal of Software) 会立刻检查的项目逐条清干净。
---

# 《软件学报》投稿审计 (Journal of Software Submission)

在把稿件上传到《软件学报》(Journal of Software, JOS) 在线投稿系统之前跑一遍本审计。本刊由
中国科学院软件研究所与中国计算机学会 (CCF) 联合主办，是 CCF 推荐 A 类中文科技期刊，稿件按
中文同行评审的口径审读。下列口径于 2026-12-27 据 jos.org.cn 投稿指南、收费标准与排版样例复核（见
[`resources/official-source-map.md`](../../resources/official-source-map.md)），请把它当作
一次快照，投稿前先重新打开官网投稿指南与"作者园地"核对。

## 一、投稿前提（硬门槛）

- **仅在线投稿**：本刊只接受通过官网 jos.org.cn "作者投稿"系统提交的稿件，不接受打印稿与
  电子邮件投稿。账号为有效邮箱，系统自动发送初始密码。"前沿观点"栏目例外：须 2 位及以上编委
  实名推荐，用邮件投至 jos@iscas.ac.cn，一般不超过 10 页。
- **只收中文稿**：不接受英文稿与译文。
- **单盲评审**：审稿人知道作者姓名，稿件无须匿名；可说明希望回避的审稿人。
- **署名一次定稿**：作者人数、排序与单位以首次投稿为准，之后不得变更。取得稿件编号后不能再
  自行更换稿件。通讯作者邮箱原则上应为机构邮箱，不得用公共邮箱。
- **无一稿多投**：投稿即承诺文章未在正式出版物发表过、也不在其他刊物或会议审稿中。
- **合法性承诺**：无抄袭、剽窃、侵权等学术不端；署名与单位真实、通信作者明确。
- **学科契合**：稿件属软件学科方向（软件工程、系统软件、程序设计语言与编译、数据库、网络与
  分布式、软件安全、形式化方法、软件理论及 AI×软件交叉）；近两年目次中密码与隐私、机器学习
  方法类论文也常见。若更偏纯控制/纯电子，先用
  [`jos-topic-selection`](../jos-topic-selection/SKILL.md) 判断是否应改投兄弟刊。

## 二、栏目与稿件类型定位

先想清楚投哪个栏目，它决定篇幅期望与评审侧重：

| 栏目类型 | 侧重 | 篇幅（投稿时不限，修改阶段由编辑部提出） |
| --- | --- | --- |
| 研究论文 | 原创方法/系统/实证，贡献清晰、证据相称 | 无官方上限或下限 |
| 综述 / 研究进展 | 分类体系、开放问题、领域锚点 | 无官方上限或下限 |
| 专刊（special issue）论文 | 契合专刊主题，走专刊征稿通道 | 以专刊征稿页为准 |

若投专刊，在系统中把投稿类型选为"专刊投稿"、在备注栏注明专刊题目，并签好投稿声明（征文要求提交，未写明时点）；务必核对专刊主题范围、特约（客座）编辑名单、截稿时间，以及是否需先在 CCF ChinaSoft
中国软件大会上报告——详见 [`jos-topic-selection`](../jos-topic-selection/SKILL.md) 与
[`jos-review-process`](../jos-review-process/SKILL.md)。

## 三、格式与模板核对

- **排版模板**：从首页"作者园地"下载**排版样例 2026 年版**，用 Word 排版，正文**单栏**。用 LaTeX
  写作的稿件可先上传 PS/PDF，录用后须提供 Word。
- **中英文要素齐备**：中文题目+英文题目、中文摘要+English Abstract、中文关键词+English
  Keywords、中图分类号（软件方向常用 TP 类）。英文摘要非中文摘要的逐字翻译，应可独立阅读。
- **参考文献**：用排版样例的**本刊自有样式**，不加 [J]/[C] 类型标识；中文文献用英文著录并在
  "附中文参考文献"中列出中文原条目；著录项完整（作者、题名、刊名/出版者、年、卷(期)、页码、
  DOI）。**只引英文、没有中文参考文献的稿件会被退还。** 详见
  [`jos-writing-style`](../jos-writing-style/SKILL.md)。
- **图表规范**：图表有中文图题/表题，量和单位规范，公式用公式编辑器，变量斜体。
- **基金信息**：脚注注明国家自然科学基金等资助项目与编号。

## 四、提交前"逐条清干净"清单

```text
[ ] 在线投稿账号可用，通信作者邮箱正确
[ ] 稿件套用排版样例 2026 年版，正文单栏，无残留批注/修订痕迹
[ ] 中文题目 + 英文题目，语义一致、术语规范
[ ] 中文摘要（客观、含目的/方法/结果/结论）+ English Abstract 可独立阅读
[ ] 中文关键词 + English Keywords（数量与顺序一致）
[ ] 中图分类号已填（如 TP311 等，按内容选）
[ ] 引言首页给出研究问题（软件工程类稿件即软件工程问题）、现状不足、贡献要点（见 jos-writing-style）
[ ] 每个论点都有相称证据；威胁有效性就地论证（见 jos-experiments）
[ ] 参考文献按本刊样式著录完整，含中文文献与"附中文参考文献"，无缺失 DOI/页码
[ ] 代码/数据可用性有交代（可选但加分，见 jos-reproducibility）
[ ] 基金资助与编号、作者简介、通信作者信息完整
[ ] 无一稿多投、无学术不端；引用他人成果均已标注
[ ] 若投专刊：主题契合、在截稿前、类型选"专刊投稿"、投稿声明已签
[ ] 普通投稿：投稿声明在通过初审后提交，须全体作者手写签名（不接受电子签名或代签）
```

## 五、学术规范与伦理承诺

《软件学报》(Journal of Software) 对学术规范要求严格。前三项见投稿指南、投稿声明与出版道德页，违反者
可能被拒收第一作者后续投稿并通报所在单位；后两项是通行学术规范，本刊没有写成投稿要求：

- **原创与首发**：文章未在正式出版物发表，也不在其他刊物或会议审稿中；已在有书号的
  会议论文集中正式发表的论文，本刊不能再发表。一稿多投的第一作者两年内不得再投本刊。
- **署名真实**：所有作者对工作有实质贡献，署名顺序经全体作者同意，通信作者负责对外联络。
- **无学术不端**：无抄袭、剽窃、伪造、篡改、不当署名；引用他人成果（含图表、数据、代码）
  均已规范标注来源。
- **利益冲突与基金**：如实声明利益冲突与资助来源；涉及人类被试/敏感数据的研究说明合规性。
- **数据与代码**：如提供可复现材料，须确保其合法可分享（见
  [`jos-reproducibility`](../jos-reproducibility/SKILL.md)）。

## 六、退稿风险自查（初审最常见问题）

- **学科不契合**：偏离软件学科主线且近期目次没有同类论文，或贡献不清——责任编委初审即可退。
- **贡献单薄**：增量太小、与已有工作区分度低（见 [`jos-related-work`](../jos-related-work/SKILL.md)）。
- **证据不足**：缺真实系统/数据集、缺基线、缺统计检验（见 [`jos-experiments`](../jos-experiments/SKILL.md)）。
- **写作不规范**：摘要空泛、术语不一致、参考文献著录混乱、图表不规范。
- **英文摘要质量差**：语法/术语错误多，或与中文摘要不一致。
- **格式不合模板**：未用当前排版样例、公式/图表不规范。
- **没有中文参考文献**：投稿指南写明会退还稿件。

## 七、输出格式（把审计结论交给作者）

```text
【投稿就绪度】就绪 / 有条件就绪 / 未就绪
【栏目定位】研究论文 / 综述 / 专刊（名称）
【学科契合】契合软件学科方向：________
【必修项缺口】
  - 格式：________
  - 摘要/关键词/中图分类号：________
  - 参考文献（本刊样式、含中文文献）：________
  - 证据与威胁有效性：________
【专刊专属】主题契合？截稿前？特约编辑通道？________
【费用】不收审稿费；版面费 220 元/面，彩色印刷 200 元/面
【官网未规定】摘要字数 / AI 使用披露（2026-12-27 已读）：投稿前再看一次投稿指南
【下一步】按 jos-writing-style、jos-experiments、jos-reproducibility 补齐后再提交
```

## 八、时序提醒

- 稿件一般在**6 个月内**通知结果；超期可在告知编辑部并获确认后自行处理。
- 投稿后在官网"投稿查询"栏用账号密码在线查询稿件状态（见
  [`jos-review-process`](../jos-review-process/SKILL.md) 的状态链）。
- 全流程编排见 [`jos-workflow`](../jos-workflow/SKILL.md)。

## 九、与其他技能的衔接

- 动笔前的选题定位：[`jos-topic-selection`](../jos-topic-selection/SKILL.md)
- 中文写作与参考文献样式：[`jos-writing-style`](../jos-writing-style/SKILL.md)
- 相关工作与增量论证：[`jos-related-work`](../jos-related-work/SKILL.md)
- 实验与威胁有效性：[`jos-experiments`](../jos-experiments/SKILL.md)
- 审稿流程与状态链：[`jos-review-process`](../jos-review-process/SKILL.md)
- 收到意见后的修回：[`jos-author-response`](../jos-author-response/SKILL.md)

> 提醒：录用率、影响因子、摘要字数与 AI 使用披露等，本刊官网未作规定（2026-12-27 已读），请以
> 《软件学报》(Journal of Software) 官网投稿指南与排版样例的最新版本为准，不要照搬本文的快照数字。

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jos-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.
