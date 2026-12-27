---
name: tjyj-revision
description: "Use when an author has received a 《统计研究》 (Statistical Research) revision or proposed-acceptance notice. Check an author-written change log against updated statistics, anonymized files, deposit rights and deadlines without drafting a referee report."
---

# 《统计研究》 · 退修与拟录用 | Revision and provisional acceptance

Use this on the author’s side of a 《统计研究》 exchange. Do not solicit confidential reviewer text or generate referee opinions. Work from an authorized summary of the issue, the author’s own proposed response and a comparison of the author’s versions. Check [the journal rules](../../resources/official-source-map.md), especially G section 7, D and AI. This is a verification workflow, not permission to submit a response.

## Read the decision literally

Classify the event before assigning a deadline or unblinding files:

- **退修通知** requires checking the requested changes and returning a revised manuscript with a modification explanation. Use the actual due date if given. Do not assume that this event starts a ten-day deposit clock.
- **论文拟录用通知** activates the material response for covered work. Verify receipt and the actual instructions immediately, including any request for a signed version. It is not proof that the paper has been published.
- **Automatic receipt, format query or editorial processing** is not a decision on the substance. Absence of news is not permission to submit the same paper elsewhere. See G section 9 for withdrawal or redirection.

## Test the change ledger

For each item record `issue in author's terms | original location | change or reason for retaining | new evidence | new location | downstream dependencies | remaining limitation`. Compare actual files with what the author says changed. A revised sentence is not a rerun. A new table alone is not evidence that an identification objection was resolved.

Follow the statistical consequence to the end. If a calibration total changed, trace the frame vintage, weight version, published denominator, variance estimates, ranking and every derivative result. Inspect Chinese and English summaries, chart notes, online supplements and data dictionary. If the author says “results remain stable”, check the metric, magnitude and interval before accepting that description. Distinguish a stable direction from a stable precision or unchanged substantive conclusion.

For a synthetic example, the reviewer-facing concern is an index break. The author replaces growth of 19% with 6.25% on a common base but leaves the chart labelled “+19%” and the old data file in the supplement. Mark **partially resolved**. The response needs the bridge and locations for the corrected chart and input; do not supply a new interpretation of the finding. See the [measurement example](../../resources/worked-examples/bridge.md).

## Close the right gates

For another blind round, inspect the clean export and the modification explanation for author clues. Keep identities in the proper system fields. Preserve a separate, authorized change history rather than exposing hidden edits. Recheck [AI use](../tjyj-ai-disclosure/SKILL.md) for new assistance and [anonymity](../tjyj-anonymity/SKILL.md) for changed files.

For a proposed acceptance, compare the approved version with the material manifest. Ask which rights cover each input and which supporting evidence can be provided safely. Follow [replication](../tjyj-replication/SKILL.md) when disclosure is restricted; do not infer approval of an exception.

Return unresolved items first. Mark others **demonstrated**, **partly demonstrated**, or **not assessable**, with file and page pointers. Keep the proposed-acceptance action list separate from scientific disagreements. Never promise that an editor will accept a response or assume any upload has occurred.

## Worked check: one edit invalidates a prior verification

```text
Synthetic revision: the population was narrowed to continuing enterprises.
Table 2: recomputed with the new population.
Online Table A1: still includes entrants; its figure caption says
“same sample as Table 2”. Author’s change log says all results updated.
Classification: partly demonstrated.
Next action: ask whether A1 is an intentional comparison or a stale export.
For an intentional contrast, verify the distinct sample label and count.
For a stale export, check the replacement log, file checksum and caption.
Neither case is closed by editing only the response letter.
```
