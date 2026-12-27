---
name: cjoe-references
description: "Use when checking a 《计量经济学报》 (China Journal of Econometrics, CJoE) author–year bibliography against in-text citations. Distinguish the journal’s GB/T 7714-2015 rule from optional matching checks, flag ambiguous editions and preserve unknown metadata for manual verification."
---

# 《计量经济学报》引文：让作者从正文找到唯一的一条来源

[S2 投稿指南](../../resources/official-source-map.md)要求参照 GB/T 7714-2015 著录，正文用著者与出版年标注，文末按字母顺序排列，每条文献在正文中都要被引用。即使相邻中文期刊采用顺序编码制，也不能直接复制方括号编号的样式。以下匹配步骤是本包的检查办法，不把个人习惯写成刊规。

## 先分开两份清单

作者在本地记录正文出现位置、显示的著者、年份与后缀，另从文末取完整作者序列、年份、题名、出版物、卷期、页码或文章号和稳定标识。只对用于比对的副本做空格、全半角和大小写归一，保留原始字符串。依[S3](../../resources/official-source-map.md)，不得把真实投审稿材料上传公共生成式 AI 平台。公开题录可用于核对事实，但不能凭近似题名补齐缺失条目。

1. 从文末向正文查。某条只在文末出现时，返回其索引和未找到的范围。若正文扫描排除了附录、公式、图注或脚注，先人工复查；不要自动删除，更不要为保留文献硬插一条引用。
2. 从正文向文末查。正文键没有对应条目、一个键命中多项、同一 DOI 对应两种题名，分别列出。这是补充完整性检查，不等于规定作者必须使用 DOI。
3. 核对内容支持。引用的是某定理、数据版本还是实证事实？从公开来源能看到摘要时，只能确认摘要明确支持的内容；不可由题名推断附录里的正则条件。
4. 核对排序。英文字母顺序和中文姓名的排序依据分开记录，遇到复姓、机构作者、同年多篇和跨语种编排，按当期模板检查。指南要求按字母排列并不等于已经规定了每种中英文混排细节。

## 同名、同年和多版本

虚构示例：正文有“林某等（2024）”，文末有同一第一作者同年的论文甲和乙，但后续作者不同。先看完整作者和被引对象，核对题名、方法、版本，再确定是否真的需要区分后缀。未经核实直接把两条改成“2024a、2024b”，正文仍可能错配。如果早期工作论文与定稿更换样本区间，不能仅因定稿更新就把早期数字的出处替换掉。

参考[公开题录](../../resources/exemplars/library.md)里的卷期、页码和 DOI 字段进行演练。稿件摘要含文献引用时，另记 `摘要引用` 交给 `cjoe-submission` 核对；不要改写摘要中的科学主张。

最终只交付 `涉及位置｜候选键｜冲突类型｜已核实的题录字段｜下一条需要查的原始记录`。缺卷期、作者名拼写有异或在线日期与刊期不一致时，按来源分别列值，由作者确认采用的版本。任何自动替换之前先保留未修改的作者记录。

## Bibliographic drill: the year inside a DOI is not a citation date

Use this public CJoE item rather than a manuscript. The [journal’s article record](https://cjoe.cjoe.ac.cn/CN/Y2022/V2/I1/19) gives both a publication year and an identifier containing a different year.

```text
Authors         许宪春, 张美慧
Published       2022, volume 2, issue 1, pages 19–31
DOI             10.12012/CJoE2021-0089
Test key        许宪春、张美慧 (2021)
Disposition     Check the version; do not parse the year from the DOI.
```

If the intended source is the journal article, the published issue supports 2022. If the author meant a distinct working paper, first obtain that record; substituting the published article could change what is being cited. Keep the DOI unchanged in either metadata comparison.

An English transliteration and a Chinese author list can represent the same record. Compare identifiers and title translations before counting them separately. Conversely, a matching surname and year alone cannot establish identity. A reference manager may sort a transliterated name correctly while displaying the wrong version in the text. Verify both the visible citation and the underlying item key after refreshing the bibliography.
