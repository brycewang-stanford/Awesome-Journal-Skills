---
name: ssc-submission
description: Use when running the pre-submission preflight for 《中国社会科学》 (Social Sciences in China) — checking footnote (页下注) conventions, abstract/keyword limits, bilingual title/abstract, the online submission system (sscp.portal.founderss.cn), anonymity, and document hygiene. Use right before submitting; verify every rule against the journal's current 投稿须知.
---

# 投稿前 preflight（ssc-submission）

## 触发时机

- 正文、命题、文风都定了，准备投稿
- 需要一份"投出去前最后核对"的清单

## 关键事实（详见 resources/journal-profile.md）

- 投稿系统：**https://sscp.portal.founderss.cn/**（亦可经官网 sscp.cssn.cn 入口）
- 注释体例：**页下注（脚注）**，①②……每页单独排序，遵《中国社会科学杂志社期刊引文注释规定》（2026 年修订）；**不设文末参考文献表**
- **作者自引文献不超过 3 个**；不能引用内部刊物或资料（同上规定）
- 生成式 AI：不接受 AI 署名或撰写的稿件；只可用于语言润色、文献检索、数据整理与分析；用过就要说明使用部分、工具名称、版本、时间，并附生成页面截图（杂志社 2025-05-15 启事，作者承诺书要求遵守）
- 摘要 300 字以内（中、英文）；关键词 3—5（中、英）；配中英文标题/摘要/关键词
- 篇幅：单篇稿件不超 2 万字
- 上传 word 版原稿 + **签字版作者承诺书**；双向匿名专家审稿；不收任何费用；审阅周期一般 3 个月
- 主办：中国社会科学院 / 中国社会科学杂志社；月刊

> 体例与字数以官网**最新《投稿须知》**为准。规则会变，投前务必复核，不要凭记忆。

## 体例 checklist

- [ ] 注释统一为**页下注（脚注）**，格式符合该刊规范（作者、文献、出版信息、页码齐全）
- [ ] 引文准确、可核查；直接引用标页码；已备好引文版权页和相关内容页的 PDF
- [ ] 自引不超过 3 个；没有引用内部刊物或资料
- [ ] 用过生成式 AI 的，已写明使用部分、工具、版本、时间并附截图
- [ ] 中英文标题、摘要、关键词齐全且对齐
- [ ] 摘要 300 字以内、关键词 3—5；全文不超 2 万字
- [ ] 已下载并签署作者承诺书，随 word 原稿一并上传
- [ ] 图表规范、编号连续、有出处
- [ ] 基金项目、作者信息按系统要求填写

## 页下注体例的高频错漏

- 专著注：作者、书名、出版地、出版社、出版年份、页码缺一不可；再次引用只写作者、题名、页码
- 中文期刊、报纸和未刊文献再次引用时，除译者外各项不可省略
- 译著注须补译者；古籍注交代卷次与版本
- 期刊文注标明刊名、年份与期数；只有没有纸质文献时才用网络文献，并注明更新日期、网址与引用日期
- 间接引文用“参见”“详见”引出，并注起止页码；确实无法直引原文献时才转引，注明“转引自”
- 同一文献的注释格式全文统一——本刊编辑部对注释与引文准确性的核查相当细致

各类文献的具体注释格式以该刊现行体例说明为准，投前对照官网示例逐类核对，不要套用其他期刊的参考文献表习惯。

## 投稿渠道纪律

- 只经官方系统投稿；学界存在假冒顶刊征稿与"代投中介"骗局，凡声称付费包发的均属诈骗，防伪与收费政策以官网声明为准
- 投稿后通过系统自查状态，避免频繁催询；审稿与改投时限遵编辑部现行规则
- 修改稿重投时随附逐条修改说明（写法见 `ssc-rebuttal`）

## 匿名评审 hygiene

- [ ] 正文/注释/致谢中**去除可识别作者身份**的信息
- [ ] 自引改为第三人称或匿名占位
- [ ] 文件属性（作者名）已清除

## 提交前内容复核（调用其它 skill）

- [ ] 原创命题立得住（`ssc-theory-contribution`）
- [ ] 文献进入理论脉络（`ssc-literature-dialogue`）
- [ ] 论证链无断点（`ssc-argumentation`）
- [ ] 空话/政策腔命中 = 0（`ssc-style`）

## 篇幅与流程校准

- 本刊以长文为主，刊文篇幅普遍明显长于一般期刊论文；《投稿须知》规定单篇稿件不超 2 万字，勿按其他期刊习惯随意压缩或注水
- 《投稿须知》写明审阅周期一般为 3 个月；改投他刊的等待时限遵编辑部规则，期间切勿一稿多投——现行规定以编辑部说明为准
- 部分刊发论文会被选译入英文版 Social Sciences in China（经 Taylor & Francis 国际发行），投稿时把英文标题与英文摘要当作"第二门面"认真准备

## 常见退回原因对照

| 退回类型 | 信号 | 先修哪个 skill |
|----------|------|----------------|
| 选题不属重大问题 | "建议改投专业期刊" | `ssc-topic-problematic` |
| 创新性不足 | "未见明显理论推进" | `ssc-theory-contribution` |
| 论证不严 | "概念含糊 / 以例代证" | `ssc-argumentation` |
| 体例不合 | 注释、摘要、字数不符 | 本 skill 体例 checklist |

## 微型 preflight 演练

设一稿明日提交，按本 skill 走查：①命题读发现结论比引言多出一个未论证的判断——删；②体例读发现三处文中夹注未改页下注、两条直接引文缺页码——逐条改；③评审读发现第四节答不出"改变了哪个理论判断"——压缩并入第三节；④系统字段：中英文标题、摘要、关键词、基金与作者信息逐项核对；⑤匿名检查：致谢段移除、自引匿名化、文档属性清空。五步全过再点提交，缺一步都按"待修"处理。

## 最后一遍人工朗读

投稿前按三遍读：

1. **命题读**：只读题目、摘要、引言结尾和结论，确认原创命题一致。
2. **体例读**：只看脚注、引文、图表、英文摘要、匿名信息和系统字段。
3. **评审读**：用"这篇文章改变了哪个理论判断"来问全文，删掉答不上来的段落。

## 反模式

- 凭记忆套体例，不查最新《投稿须知》
- 用尾注/文中夹注替代页下注
- 忘清匿名信息就投双盲
- 隐瞒生成式 AI 的使用，或把投审稿件上传到公开 AI 平台

## 输出格式

```
【体例】页下注□ 引文□ 图表□ 中英对齐□
【字数】摘要 X 字 / 关键词 X 个
【匿名】已清理 / 待清理 <点>
【系统】sscp.portal.founderss.cn 已确认入口
【内容复核】命题□ 文献□ 论证□ 文风□
【结论】可投 / 待修 <清单>
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue social-sciences-in-china-skills   # from a clone of the AJS repository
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
