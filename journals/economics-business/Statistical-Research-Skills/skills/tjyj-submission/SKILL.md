---
name: tjyj-submission
description: "Use when checking a 《统计研究》 (Statistical Research) submission against the online guide and the journal’s layout document. Reconcile body and full-text counts, bilingual fields, a numbered bibliography with author–year text citations, and portal-only actions."
---

# 《统计研究》 · 版式与投稿 | Style and submission

Run this check on a **versioned author copy** for 《统计研究》. Consult the [source map](../../resources/official-source-map.md): G is the online guide, F the linked layout file, D the deposit notice and specification, AI the separate policy. Record the version examined, the source of each requirement and checks that depend on the live system. Do not act on the author’s account.

## Count both scopes

G caps the main body at **18,000 字**. F also caps the entire article, explicitly including both abstracts and references, at **18,000 字**. Record the body and complete-document counts separately with the method, treatment of tables and notes, and any unextractable text. A parser’s approximation is not the editor’s counter. If the body is 17,200 and the file is 18,420, report “正文范围内；按基本版式全文超 420 字”, not a pass. Suggest planning against the tighter scope pending clarification; do not silently move evidence online.

## Check the overlap ceiling

F section 7 caps total text overlap (总文字复制比) at **5%**, and text reused from the authors’ own published papers counts. Ask the author for an existing similarity report and record its system, date and total figure; F does not name a detection system. Mark the item **not verified** without a report. Do not rewrite passages merely to lower the figure: reused text needs citation or the author’s own revision.

## Pair the front matter

1. Inspect Chinese and English titles, summaries and keywords independently. The Chinese subtitle convention uses a long dash; English uses a colon with an initial capital thereafter. Do not add author lines to the anonymous upload.
2. Mark **300–500 字** for the Chinese summary as a recommendation. Check the author’s statement of purpose, method, result and contribution. Compare direction, units, sample period and uncertainty with English. Note differences instead of inventing missing content. F does not call for JEL codes in the English abstract.
3. Count **3–5** keywords in each language. Inspect boundaries in multiword terms and semicolons before treating a parser warning as an error. Locate the Chinese Library Classification number, document identifier A and article number field. Never generate a plausible publication serial number; confirm what is assigned by the system.
4. Confirm the body, references and online-attachment references are present. F distinguishes title levels, formula references and page-local footnotes. A plain-text view cannot establish typography or page placement.

## Reconcile citations both ways

Build two sets of author–year keys, from in-text citations and from the bibliography. Resolve collisions using year suffixes and verify abbreviated author strings against the work itself. The layout uses in-text author–year citations **and** numbered entries in the final list; do not convert to numeric in-text citations because entries have numbers. Order Chinese works first by first-author surname in pinyin, English works next alphabetically by surname. Check the **30-reference maximum**. Flag uncited or missing entries; never drop relevant work to meet a cap without the author’s decision.

## Separate the author’s commitments

- Check [blind files](../tjyj-anonymity/SKILL.md) and the guide’s four-person byline limit. For larger teams the guide suggests group authorship; the authors must resolve credit themselves.
- Verify [AI disclosure](../tjyj-ai-disclosure/SKILL.md) and the [submission-time material inventory](../tjyj-replication/SKILL.md) separately. Do not mark either complete on the basis of manuscript text.
- Direct the author to the journal’s online system. The copyright agreement (《论文著作权转让书》) requires the author’s own decision, but G item 6 treats choosing “不同意签署” as **withdrawing the submission** (“视为放弃向本刊投稿”). Tell the author this before they choose, and never tick the box for them. Distinguish an automated reply after upload from an editorial receipt after format screening.
- Warn the author about impersonation. The editors’ notice of 2026-10-30 on the journal home page (read 2026-12-28) says people posing as the office e-mail authors about a “已发表论文质量复查” or “编委申请” to obtain fees or personal data. The journal runs no such review and charges nothing from submission to acceptance; its official site is `tjyj.cbpt.cnki.net/portal`.

Return **blocking items**, **recommendations** and **not verified**, each keyed to a page or file. Report what the deterministic checker cannot see, especially the second language, both length scopes and actual author confirmations.

## Worked check: a mixed result

```text
Synthetic upload: Chinese summary 286 字, Chinese keywords 4,
English keywords 2, 29 bibliography entries, no author byline.
Advice: the Chinese summary falls below the suggested range.
Correction: one language has too few keyword entries; compare the
author’s two lists rather than generating a new research descriptor.
Unresolved: does every bibliography entry correspond to an actual
citation? Were author-bearing document properties checked?
Conclusion: one numerical defect remains even if a parser reads only
the Chinese keyword line and reports no keyword problem.
```
