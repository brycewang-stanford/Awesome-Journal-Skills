# 《计量经济学报》 | Official source map

**Verified 2026-12-14** against the journal's published Chinese pages (indexed copies; some direct requests return a loading page). Reopen the live notice and submission form before relying on any filing instruction. This map concerns *China Journal of Econometrics* (CJoE, print ISSN 2096-9732), not Elsevier's *Journal of Econometrics*. The labels below identify public sources, not an editorial scoring rubric.

## S1 · 期刊介绍 / Scope

[Official journal profile](https://cjoe.cjoe.ac.cn/CN/column/column111.shtml) · [Journal home](https://cjoe.cjoe.ac.cn/)

中国科学院数学与系统科学研究院主办。刊物关注原创计量理论和高水平应用，列举理论型、应用型、综述型等文章，鼓励从中国实际经济问题中提炼科学问题。The three routes are non-exclusive. Forecast validation and causal identification are **our** subdivisions of applied work. A theorem, Monte Carlo experiment or particular estimator is not a universal requirement.

The same page also states filing conditions (re-read 2026-12-27 from the [archived copy of 2026-05-16](http://web.archive.org/web/20260516224905/https://cjoe.cjoe.ac.cn/CN/column/column111.shtml)):

- **审稿方式：官网自相矛盾。** 作者须知部分写“本刊实行双向匿名审稿制度”，同行评议部分写“本刊采用的同行评议类型为单盲同行评议”。两处不能择一当作定论；提交前向编辑部或当次系统提示确认是否需要匿名稿。
- **费用。** “本刊不收取稿件审理费”。该页没有说明是否收取版面费，此项待核实。
- **版权。** 录用稿件须签署版权转让协议。

## S2 · 投稿指南 / General instructions

[Official guide, dated 2021-01-27](https://cjoe.cjoe.ac.cn/CN/column/column113.shtml)

- 投稿通过官网在线办理。基本要素为题名、作者及单位、摘要、关键词、正文和参考文献。多单位以数字上标对应，单位写全称、所在城市和邮编。受资助的研究在篇首脚注列项目名称和编号。
- 标题宜简洁，减少不通用缩写与空泛修饰。摘要一般须交代目的、方法、结果和结论，不引文献；首次出现的缩略词给全称。关键词必备，指南未列具体数量。正文中的术语、符号和缩写首次出现时定义，十进制标题最多 3 级。
- References: GB/T 7714-2015, author–year in text and alphabetical ordering of the bibliography. Every bibliography entry must be cited. Checking the converse and detecting ambiguous keys are additional safeguards, not new editorial rules.
- 通过初审后至少两位外审专家评阅，拟录用稿由主编终审。指南所述审稿周期为六个月，不是六个月内必有结果的承诺。审理期间不得另投；如拟改投，先联系编辑部并取得同意。外审人数不能推出匿名方式；官网关于匿名方式的两处表述见 S1。

## S3 · AIGC 使用政策 / Author and role boundaries

[Editorial statement, effective 2025-10-22](https://cjoe.cjoe.ac.cn/CN/column/item361.shtml)

**待核实（2026-12-27）。** The page sits behind a human-verification check and has no Wayback copy, so the summary below is the pack author's reading of 2026-12-14 and has not been independently confirmed. Keep the limits below as a conservative boundary, open the statement yourself before filing, and follow its text where it differs.

Articles 1–3 and 6–8 exclude AI authorship, manuscript writing, generation of the main structure, hypotheses, core models, key empirical findings or conclusions, and concealment, fabrication or cosmetic recycling. Do not use this pack to review a submission for the journal, draft a referee report or conduct editorial work. Authors, reviewers and editors must not upload submission or review material to public generative AI services. A private setup does not lift restrictions on the kind of work performed.

Articles 4–5 allow reasonable non-core assistance such as polishing, searching the literature and processing data. Authors remain responsible. At submission they must provide a written account of use: purpose, tool, version, time and relevant screenshots. Keep evidence under the author's control. The notice does not specify an in-manuscript section or a separate file slot; the pack flags a human check, **not** a missing in-text AI statement.

## Scope of automation

Page charges, precise numerical limits on length or keywords, the anonymity model (the journal page contradicts itself, see S1), the AIGC statement (S3) and upload slots are **待核实** in the live system. Do not copy another journal's limits or promote a themed-call instruction to a general requirement. Only the keywords check and a conditional funding reminder below are intended for automatic screening. Manual review still covers the actual citations, the disclosure evidence, the filing fields and the current template. The [worked examples](worked-examples/README.md) are synthetic, not submitted work.

```json
{
  "schema": "ajs-preflight-rules/1",
  "venue": "计量经济学报 (China Journal of Econometrics)",
  "verified": "2026-12-14",
  "rules": {
    "keywords_required": {
      "value": true,
      "source": "https://cjoe.cjoe.ac.cn/CN/column/column113.shtml"
    },
    "required_statements": {
      "value": [
        "keywords"
      ],
      "source": "https://cjoe.cjoe.ac.cn/CN/column/column113.shtml"
    },
    "conditional_statements": {
      "value": [
        "funding"
      ],
      "source": "https://cjoe.cjoe.ac.cn/CN/column/column113.shtml",
      "note": "For supported research, include project name and number in an opening footnote."
    },
    "reference_style": {
      "value": "GB/T 7714-2015, author–year in text, alphabetical list; every entry must be cited.",
      "source": "https://cjoe.cjoe.ac.cn/CN/column/column113.shtml"
    },
    "llm_policy": {
      "value": "待核实 (statement page not independently confirmed; open it before filing). As read by the pack author on 2026-12-14: written account of AI use at submission (purpose, tool, version, time and relevant screenshots); non-core assistance only; no AI drafting, core results or public-platform uploads of submission/review content.",
      "source": "https://cjoe.cjoe.ac.cn/CN/column/item361.shtml"
    },
    "submission_fee": {
      "value": "None: 本刊不收取稿件审理费. Page charges are not mentioned (待核实).",
      "source": "https://cjoe.cjoe.ac.cn/CN/column/column111.shtml"
    },
    "review_mode": {
      "value": null,
      "source": "https://cjoe.cjoe.ac.cn/CN/column/column111.shtml",
      "note": "The journal page contradicts itself: 双向匿名审稿制度 in the author notes, 单盲同行评议 in the peer-review section. Confirm with the editorial office."
    }
  }
}
```
