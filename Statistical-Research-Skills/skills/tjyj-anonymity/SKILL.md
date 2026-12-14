---
name: tjyj-anonymity
description: "Use when checking the anonymous review copy of a 《统计研究》 (Statistical Research) submission, including funding, self-citation, electronic metadata and identification in research files. Distinguish system identity fields from what reviewers may see."
---

# 《统计研究》 · 匿名初投 | Blind submission

For 《统计研究》 the submission system needs information that must **not** be in the uploaded review copy. Read [A, G and F](../../resources/official-source-map.md) together. This is an author-side risk audit, not an attempt to identify anonymous authors. Use a separate review copy. Do not expose names in a report about their removal.

## Sort by recipient and editorial stage

| Location | What to inspect | Decision |
|---|---|---|
| System fields | Byline, English renderings, biographies, required disclosures | Keep factual details here, entered by the author |
| Review file | Title block, both abstracts, notes, funding, references and body | Remove or neutralize direct identifiers; retain essential research facts |
| Reproduction files | Directory names, comments, logs, software headers, links and documentation | Check permissions and reviewer visibility before providing any files |
| Evidence of fieldwork or licensing | Issuer, signatures, identifiable site or respondents | Ask how the editor accepts restricted evidence; do not assume a private channel |
| Later signed copy | Actual editorial instructions and approved author record | Restore only at the correct stage, not because a published example contains names |

The guide excludes background information that identifies the author or institution, including through references and grants. The layout also asks that school information in funding be hidden at submission. Together these rule out merely deleting the byline while leaving the author’s laboratory name in a note.

## Preserve facts while removing identity clues

Read for possessive language as well as names. “本校课题组在前文已证明” may identify the team or obscure which study is cited. Keep a relevant published source in ordinary third-person citation form where that remains anonymous. Do not remove all self-citations, invent substitute references or falsify a grant title. If a necessary identifier still discloses identity, record the conflict for editorial clarification. Maintain a private restoration list outside the uploaded files.

A collection site or survey sponsor may be analytically material. Test whether the text reveals the researchers’ affiliation or merely describes the sampling frame. Do not erase an entire region to hide an affiliation if that changes the population being analyzed. Report what cannot be reconciled without author input.

## Inspect the actual exported file

Check visible text, headers and footers, tracked changes, comments, document properties, PDF author fields, figure alt text, linked data and attachment names **where the format and tools permit**. Inspect scripts for absolute user paths and logs for account names. Check embedded workbook properties if the chart is editable. A screenshot does not expose these layers. These are precautionary checks, not a claim that the journal specifies a particular metadata-removal utility.

For files containing permissions or personal information, require an authorized channel. Do not upload to an online metadata cleaner. Do not alter survey evidence, access agreements or signatures. Follow [replication](../tjyj-replication/SKILL.md) for the difference between confidential editorial provision and public release.

## Report by location, not by identity

Example: “初稿第 1 页资助脚注含学校信息；附表文件属性尚未核查。作者资料另留在投稿系统。请在导出后的匿名稿复核。” Give a location, risk category, proposed action, verification status and restoration stage. If one reviewer-visible file cannot be inspected, name that limitation instead of certifying the bundle as anonymous. A clean search for a surname cannot rule out all contextual clues.

## Synthetic release decision

```text
Manuscript body: cleared for direct identifiers in the supplied pages.
Attachment A: embedded chart points to a named institutional share.
Survey evidence: signed letter from the sponsoring university.
Decision: do not mark the reviewer bundle ready.
Next step: ask the author to regenerate a self-contained chart from a
cleared aggregate, check the export, and confirm how the editor receives
the signed letter privately. Do not redact or destroy the original letter.
If the chart is replaced by a screenshot, disclose that its underlying
workbook and editability could no longer be verified.
```
