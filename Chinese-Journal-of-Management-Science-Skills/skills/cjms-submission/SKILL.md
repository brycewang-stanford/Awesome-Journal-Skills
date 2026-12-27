---
name: cjms-submission
description: Use when running the pre-submission preflight for a 《中国管理科学》 (Chinese Journal of Management Science) manuscript — the zgglkx.com portal flow, the 12-page limit, fee and timeline caveats, and the full formal checklist. Final gate before submission; it does not rewrite content.
---

# 投稿 Preflight（cjms-submission）

## 触发时机

- 稿件内容定稿，准备走投稿系统
- 不清楚本刊费用、周期、形式要求的最新口径
- 需要一份逐项打勾的投稿前清单

## 核心：投稿通道与硬性红线

- **唯一通道**：官网 **www.zgglkx.com** 的在线投稿系统；「作者中心」会跳转到 zgglkxauthor.manuscriptcloud.com，这是官网现行登录地址。编辑部 2026 年 3 月《郑重声明》写明不接收任何中介或代投稿件，只用官方邮箱 zgglkx@casisd.cn 和办公电话 010-69943756 联系作者，不加微信、QQ，也不发"文章复核通知"。办公地址：北京市海淀区中关村东路 55 号中科院思源楼 1207 室，100190。
- **篇幅红线**：论文**不超过 12 页**（官方投稿指南，2026-07-18 存档，2026-12-27 读取）。指南没有说明附录、英文块和参考文献是否计入，按全部计入准备最稳妥。
- **结构红线**：按 `cjms-writing-style` 的官方骨架逐项齐备（含中图分类号与英文块）。
- **重复率红线**：《投稿论文撰写规范指导意见》要求查重率不超过 10%；出版伦理声明规定相似率超过 20% 直接拒稿（知网 AMLC）。按 10% 准备。
- **AI 红线**（编辑部 2025 年 10 月启事）：AI 不得署名，不得生成稿件主体结构、研究假说、核心模型、关键实证结果或最终结论。允许用于语言润色、文献检索、数据处理，但**必须在稿件中说明用途、工具名称、版本、使用时间并附相关截图**。不得把投审稿件上传到公开的生成式 AI 平台。违规可退稿、撤稿并禁投 5–10 年。
- **数据可用性声明红线**（官网《数据政策》，2025-04-16，https://www.zgglkx.com/CN/column/column14.shtml ）：**所有投稿论文**都要附《数据可用性声明》，放在正文之后、参考文献之前；没有关联数据的理论或数学研究也要写明原因。数据本身在**录用阶段**提交到科学数据银行（ScienceDB），取得 CSTR/DOI 后把标识和访问链接补进声明，并在参考文献中标引数据集。直接支撑结论的数据必须共享，可设保护期或依申请获取；涉及伦理、敏感、保密信息或第三方权益而不宜共享的，在声明中写明原因。该政策没有提到代码。
- **公式红线**：公式编译器排印、大小写正斜体上下角标分明——本刊在投稿指南中单列此条。

## 费用与周期（诚实口径，投前必自行复核）

| 项目 | 口径 | 状态 |
|------|------|------|
| 审稿费 | 投稿指南、出版伦理声明和公告首页都没有列金额 | 官方未写明（2026-12-27 阅读），以采编系统缴费提示为准 |
| 出版费用 | 出版伦理声明：论文发表前通知作者，未列金额 | 官方未公布金额（2026-12-27 阅读），以编辑部通知为准 |
| 收稿确认 | 出版伦理声明：2 周内发送收稿确认函 | 官方 |
| 未获通知可自行处理 | 投稿指南写 6 个月，出版伦理声明写 4 个月（并须告知编辑部） | 官方，两页**不一致**；改投前先书面告知编辑部 |
| 外审 | 至少两位同行专家并行评审 | 官方；没有承诺外审时长 |
| 修改 | 审稿结束后 2 个月内提交所有修改；逾期超过 6 个月可作撤稿处理 | 官方 |
| 校样 | 1 周内返回 | 官方 |
| 投稿到见刊 | 第三方经验约 12–15 个月 | 经验值，非官方承诺 |

不要把经验值说成官方规定；一切以 zgglkx.com「编辑部公告」与系统内提示为准。

## 提交材料组织

- 正文稿：投稿指南要求来稿依次写标题、作者、单位，**没有要求匿名稿**，官网也没有说明评审是否隐去作者身份（数据政策提到"论文或数据盲审"，未说单盲还是双盲）；系统内如另有匿名要求，以系统为准。
- 首页信息：题目、全部作者、单位（省市+邮编）；通讯作者简介（姓名、出生年月、性别、民族、籍贯、单位、职务、职称、研究方向）及电话、E-mail、通讯地址。
- 基金标注：国家自然科学基金等资助项目名称与批准号按刊内格式标注——本刊为 NSFC 管理科学部认定的 A 级重要期刊，基金论文占比高，标注规范会被核对。
- AI 使用说明（如使用过），写在稿件中。
- 《数据可用性声明》，写在稿件里、参考文献之前；需要给审稿人看数据时，数据政策允许用匿名私有链接。
- 图表源文件与（如被要求的）数据/代码备查材料。
- 论文关联数据在**录用阶段**提交 ScienceDB，不是投稿材料；但声明里承诺的共享方式投稿前就要定好。
- 《版权转让协议书》在**录用后**由全体作者签署，不是投稿材料。

## 模板

- 逐项清单：`templates/checklist.md`（8 节投稿前自检）
- 结构模板：`templates/manuscript_template.md`（按官方骨架预置的章节骨架）

## 自检清单

- [ ] 稿件 ≤12 页，结构、公式、图表三条红线全过
- [ ] 参考文献之前有《数据可用性声明》（无数据也要写）
- [ ] zgglkx.com 账号可用，作者信息与单位署名内部确认一致
- [ ] 基金项目名称与批准号核对无误
- [ ] 费用/周期已按最新公告复核，未依赖本 skill 的静态数字
- [ ] `templates/checklist.md` 逐项打勾完毕
- [ ] 一稿多投检查：未同时投任何其他期刊（违规后第一作者或通讯作者两年内禁投）
- [ ] 查重率 ≤10%；用过 AI 的已在稿件中写明用途、工具、版本、时间并附截图

## 形式审查卡点速查

官网只提到稿件初审，没有列出形式审查项；另说不按《规范指导意见》修改的论文可能延迟发表。投前逐项对照以下几处：

| 卡点 | 自查动作 |
|------|----------|
| 篇幅 | 全文页数 ≤12；附录是否计入官网未写，按计入准备或先问编辑部 |
| 结构 | 中图分类号、英文块、结语、数据可用性声明逐项在位 |
| 公式 | 编译器排印、统一编号、正斜体合规（编辑部单列此条） |
| 署名与基金 | 作者/单位/基金号与系统填报逐字一致 |
| 缴费 | 如系统提示缴费，按系统写明的金额与期限办理；官网页面未列标准 |

## 微型走查：一次投稿的材料核对轨迹

沿用碳价预测虚构稿件的投前 30 分钟：

```
1 页数：全文含参考文献、英文块 11.5 页 → 过；另有附录 3 页，
  是否计入官网未写 → 先问编辑部，或只留作备查材料
2 结构：缺中图分类号 → 补 F224/F831（以刊内近文为准核对）；
  缺数据可用性声明 → 参考文献前补写，碳价数据注明来源与共享方式
3 公式：第 (7) 式为截图 → 重录；(12) 式编号重复 → 全文重排编号
4 署名：第二作者单位英文名与系统填报不一致 → 统一
5 基金：批准号少一位 → 对照批准通知书改正
6 系统：从 zgglkx.com「作者中心」登录，上传稿件；
  版权协议录用后再签；提交后记录稿号，2 周内应收到确认函
7 缴费：系统如有缴费提示，按其金额与期限办理，保留凭证
```

轨迹显示：第 2、3、5 步都是与内容无关、投前就能改掉的形式项。

## 反模式

- 通过代投中介或非官网渠道投稿——本刊反复公告仅认官网系统
- 为塞进 12 页把参考文献或英文摘要删减到不合规
- 投稿后频繁电话催稿；进度以系统状态为准，超出经验周期再礼貌咨询
- 把网络首发当正式见刊引用自己的"已发表"成果

## 输出格式

```
【红线检查】篇幅<页数> 结构<合规/缺项> 公式<合规/待改>
【材料包】正文 / 数据可用性声明 / 首页信息 / 基金标注 / 备查材料：<齐/缺>
【费用周期】已按最新公告复核：<是/否>
【checklist】templates/checklist.md 完成 <n>/<总数>
【下一步】提交后等待外审 → 收到意见转 cjms-rebuttal
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue cjms-skills   # from a clone of the AJS repository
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
