---
name: cjoe-submission
description: "Use when an author wants a final materials check for 《计量经济学报》 (China Journal of Econometrics, CJoE). Separate the general submission guide, the AIGC notice and live portal fields, flag missing keywords and unresolved requirements, and stop before submission."
---

# 《计量经济学报》投稿前：分开审正文、声明和系统字段

交付给作者的是带来源的自查表，不是录用预测。先核对[期刊身份及投稿指南 S1、S2](../../resources/official-source-map.md)，再读[人工智能使用声明 S3](../../resources/official-source-map.md)（声明正文待核实：2026-12-27 原页拒绝读取且无存档，请作者自行打开确认）。不要求作者上传投审稿内容供公共生成式 AI 扫描；可让作者在本地逐项对照。不要代填账号、签署承诺或替作者提交。

## 表一：一般投稿指南能确定什么

- **题名与署名。** 题名是否直接点明对象并减少生僻缩写和空泛修饰？作者及单位信息是否齐全？多个单位按数字上标对应，核对全称、城市、邮编。审稿方式官网自相矛盾：S1 同一页既写“双向匿名审稿制度”，又写“单盲同行评议”。不要替作者择一；请作者向编辑部或当次系统提示确认是否要交匿名稿，确认前可同时备好署名版与匿名版。
- **基金。** 有资助时，核对篇首脚注中的项目名称与编号是否对应，未受资助不补造项目。团队、致谢和基金字段不是相互替代关系。
- **摘要与关键词。** 对照研究目的、主要方法、结果与结论，首次缩写应有全称，摘要不引用文献。关键词不可缺；一般指南没有给出可据此自动执行的数量区间。不要借用《系统工程学报》的 3–8 个或其他刊物的摘要字数。
- **正文和图表。** 引言需说明问题的重要性，术语、符号、缩写首次出现时定义。检查是否出现如 `2.1.3.1` 的第四级十进制标题；指南允许三级以下改用诸如 `1)` 的标识。图中数字、符号和线型应可辨认，别把低分辨率截图当成原图核验。
- **文献。** 正文采用著者与出版年标注，文末按字母顺序排列。具体错配和同名记录转 `cjoe-references`，不要在作者未确认版本前批量改引。

## 表二：不能从正文判断的项目

按 `cjoe-ai-disclosure` 查作者自行保存的用途、工具、版本、使用时间与相关截图。披露的书面材料与论文中的关键词是不同检查对象。稿内没找到“AI 声明”不能据此判定未披露；同样，有声明也不代表允许生成核心研究内容。专题征文的附加文件仅在作者确属该专题时核对，不推成全刊通例。

## 表三：临提交时的例外

由作者打开[官网](https://cjoe.cjoe.ac.cn/)的最新模板与采编提示，确认文件版本、匿名设置、材料去向与字数。费用方面，S1 写明不收取稿件审理费；期刊介绍、出版道德声明和投稿指南都没有提到版面费（2026-12-27 阅读存档），录用时向编辑部确认。录用后须签署版权转让协议，请全体作者提前知悉。若与指南冲突，记录来源、日期和文件类型，停在“待人工确认”而非择方便的一条。审理期间不得另投，指南所述周期不是自动解除约束的倒计时。

给每行标 `已核对 / 有冲突 / 待系统确认 / 不适用`，同时附证据来源和责任人。本包预检规则可帮助定位关键词及条件性基金提醒，不能验证作者身份、真实披露或全部引文。即使工具没有报错，也保留人工关口。

## Filing drill: separate a missing field from an unknown requirement

Use a fictional local checklist instead of a submission. The author has keyword metadata in the portal but no keyword line in the manuscript. An internal checklist also asserts a particular abstract length, without a source.

```text
Question                    Evidence                    Outcome
Keywords in manuscript      Portal only                 Recheck manuscript under S2
Abstract length ceiling     Another venue's checklist   Exclude inherited limit
Funding footnote            Supported work, no number   Obtain actual award number
AIGC account                Written record retained     Verify delivery in live form
```

In the first row, the existence of a portal field does not demonstrate that the document contains the required element. In the second, an unknown maximum is not a license to set an arbitrary threshold. Preserve a visible distinction between a confirmed absence and a rule that has not been established.

For a final local check, verify the rendering of the opening footnote and affiliation superscripts in the actual upload format. A source file can contain both even when an export option drops the footnote or breaks the superscript mapping. If the author must prepare more than one file, record which version was inspected. One valid export does not validate a different attachment.
