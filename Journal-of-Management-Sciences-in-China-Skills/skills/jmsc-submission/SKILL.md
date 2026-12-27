---
name: jmsc-submission
description: Use when running the pre-submission preflight to 《管理科学学报》 (Journal of Management Sciences in China) — checking length (≤8000 chars; review ≤12000), abstract (≤300 chars), keywords (3–8), bilingual title/abstract, numbered-reference style 〔1〕 by order of appearance, formula numbering, theorem/symbol typesetting, and the online system (jmsc.tju.edu.cn). Use when the model/proof/algorithm/numerical/style passes are done and you need a final house-style and system checklist. Verify every rule against the journal's current 投稿指南.
---

# 投稿前 preflight（jmsc-submission）

## 触发时机

- 模型、证明、算法、数值、文风都定了，准备投稿
- 需要一份"投出去前最后核对"的清单

## 关键事实（详见 resources/journal-profile.md）

- 投稿系统：**http://jmsc.tju.edu.cn**（作者注册后线上投稿；2012 年起全面线上）
- 仿冒提醒：编辑部 2025-12-01 声明称网上有冒充本刊的虚假网站及中介机构（未列网址，2026-12-28 查阅），唯一官方网站是 jmsc.tju.edu.cn，不要从搜索引擎广告链接进入
- 篇幅：全文**以不超过 8000 字为宜**；综述可放宽到 **12000 字**（含图表）
- 摘要 **≤300 字**；关键词 **3—8 个**；需中英文标题/摘要/关键词（作者/单位按投稿指南须中英文提供，但自 2023-01-15 起只在系统中填报，不留在上传稿里）
- 参考文献：限公开发表；**按文中出现先后排序**；正文引用**只写序号〔1〕〔2〕**
- 公式：**独立数学公式按先后统一编号**；符号/上下角标/外文字母印刷体规范
- 上传 Word 或 PDF；主办：国家自然科学基金委管理科学部 / 天津大学；月刊
- 审稿：**双盲**（官网「出版道德声明」），至少两位匿名审稿人；**自 2023-01-15 起须上传匿名稿件**——去除作者、单位、基金资助信息（含英文部分的作者、单位），这些信息改在系统中填报
- 数据与代码：官网**鼓励**（非强制）提供原始数据和代码
- 费用：**不收审稿费**（主办方 NSFC 管理科学部刊物页，无日期；期刊官网自己没有收费条款，收到缴费要求先向编辑部核实）；版面费官网未提及。官方联络只有 jmsc@tju.edu.cn 与 022-27403197，编辑部不用微信、QQ 联系作者，也没有“版面征集”“优先外审”“学术质量复核”（2026 年官网通告）
- 字体、行距：投稿指南没有规定，也没有模板下载（2026-12-27）

> 体例、字数以官网**最新《投稿指南/来稿须知》**为准。规则会变，投前务必复核，不要凭记忆。

## 体例 checklist

- [ ] 全文 ≤8000 字（综述 ≤12000），含图表
- [ ] 摘要 ≤300 字；关键词 3—8 个
- [ ] 中英文标题、摘要、关键词齐全且对齐；**上传稿中作者、单位、基金信息已删除**（中英文两处都删），改在系统中填报
- [ ] 参考文献：公开发表、按出现先后排序、正文引用序号〔1〕〔2〕
- [ ] 参考文献书写格式参照本刊近期已发表论文
- [ ] 图表编号连续、有题、有出处

## 数理排版 checklist（独立公式统一编号是投稿指南的要求，其余是本包建议）

- [ ] **独立公式统一连续编号**，正文引用编号一致
- [ ] 定理/命题/引理/推论环境与编号统一（对接 jmsc-notation-style）
- [ ] **完整证明放附录**，正文留陈述 + 直觉，正文可读
- [ ] 记号一符一义、字体/上下标体例一致；建议附符号表
- [ ] 假设集中显式编号，正文按号引用
- [ ] 算法以伪代码呈现，复杂度/收敛性论证齐备

## 提交前内容复核（调用其它 skill）

- [ ] 对口数理赛道（`jmsc-fit-positioning`）
- [ ] 模型设定完整（`jmsc-model-building`）
- [ ] 命题有完整证明（`jmsc-proofs`）
- [ ] 算法有复杂度/收敛（`jmsc-algorithm`）
- [ ] 数值验证理论 + 给洞见（`jmsc-numerical-experiments`）
- [ ] 管理启示是决策规律、政策口号 = 0（`jmsc-managerial-insights`）

## 反模式

- 凭记忆套体例，不查最新《投稿指南》
- 正文引用写成作者-年份，而非序号〔1〕
- 公式漏编号或编号不连续
- 把完整证明堆在正文，正文读不下去
- 篇幅严重超 8000 字还不是综述

## 投稿体例常见问题与修法

下表是本包整理的常见体例问题与修法；官网没有公布退修理由：

| 退修信号 | 根因 | 修法 |
|----------|------|----------------|
| "篇幅超限" | 正文超 8000 字且非综述 | 先压缩正文；指南写的是「全文」，没说附录不计，把推导移附录未必减字数；综述方可放宽至 12000 |
| "引用格式不符" | 用了作者-年份 | 正文改序号〔1〕〔2〕，按出现先后排序 |
| "公式编号不连续" | 漏编/重编 | 独立公式统一连续编号，正文引用一致 |
| "证明堆在正文" | 长证明未入附录 | 正文留陈述+直觉，完整证明移附录 |
| "中英文不齐" | 缺英文摘要/关键词 | 补齐中英文标题/摘要/关键词并对齐（作者/单位在系统填报，上传稿保持匿名） |

> 锚点：参考文献书写格式、公式编号、定理环境均建议参照本刊近期同类论文。所有字数、格式细节以官网最新《投稿指南/来稿须知》为准，不凭记忆。

## 微型走查：一篇定稿的投前 preflight

虚构稿件《平台动态定价的最优阈值策略》定稿。按体例与数理排版清单走一遍：

- **篇幅**：正文 7600 字（含图表），<8000，非综述，通过；若超限，先压缩（指南没说附录不计入全文字数）。
- **摘要/关键词**：中文摘要 280 字（<300）；关键词 5 个（在 3—8）：动态定价、阈值策略、随机优化、平台运营、敏感性分析。
- **中英对齐**：中英文标题、摘要、关键词齐全，英文部分置于参考文献之后、附录之前；上传稿已删作者、单位、基金信息（匿名稿）。
- **参考文献**：28 条均公开发表，按出现先后排序，正文引用写〔1〕…〔28〕，格式参照本刊近期论文。
- **数理排版**：独立公式 (1)–(19) 连续编号；定理 1、命题 1–3、引理 1–2 环境统一；命题完整证明在附录 A，正文留陈述+直觉；记号一符一义并附符号表；假设 A1–A4 集中编号；算法以伪代码呈现，复杂度 O(·) 与收敛性齐备。
- **内容复核**：对口数理赛道、模型四要素完整、命题有完整证明、算法有复杂度、数值验证理论并给洞见、管理启示为决策规律（口号 0）。
- **系统**：经 jmsc.tju.edu.cn 作者登录上传 Word/PDF；官网没有模板，版式对照本刊近期论文。

编辑若以"格式参照本刊"退修，回应路径应是逐条比对本刊近期同类论文的参考文献与公式体例，而非套用其它期刊模板。

## 输出格式

```
【篇幅】X 字（≤8000？综述≤12000？）
【摘要/关键词】X 字（≤300）/ X 个（3—8）
【中英对齐】齐 / 缺 <项>
【参考文献】序号〔1〕□ 按出现排序□ 格式参照本刊□
【数理排版】公式编号□ 定理环境□ 证明入附录□ 记号统一□ 假设显式□
【内容复核】对口□ 模型□ 证明□ 算法□ 数值□ 启示□
【系统】jmsc.tju.edu.cn 已确认入口
【结论】可投 / 待修 <清单>
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue journal-of-management-sciences-in-china-skills   # from a clone of the AJS repository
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
