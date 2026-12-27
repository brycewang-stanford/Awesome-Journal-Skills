---
name: tjyj-workflow
description: "Use when deciding where to start with an author’s existing 《统计研究》 (Statistical Research, TJYJ) manuscript. Separate study design from editorial stage, stop external-review tasks, and distinguish initial replication files from the ten-day provisional-acceptance response."
---

# 《统计研究》 · 稿件分流 | Stage and role routing

Start with the decision that the author needs to make. A clean blind manuscript does not mean the replication files can wait. A proposed-acceptance notice does not mean publication. For the policy behind these distinctions see the [official source map](../../resources/official-source-map.md), especially G, D and AI.

## Establish role before requesting content

If the person is evaluating somebody else’s paper for the journal, stop before requesting files or opinions. Do not generate a referee report. Explain the public policy in [tjyj-ai-disclosure](../tjyj-ai-disclosure/SKILL.md) without discussing confidential content. For authors, offer checks on their own question, design, evidence and text, not generation of core research. Ask for a redacted excerpt or result inventory rather than the raw dataset when that suffices.

Record separately: author’s question, study type(s), submission date, latest editorial message and unresolved decision. A paper on survey calibration might need both design and simulation checks. The journal’s original submission date and receipt date of a later notice are different clocks.

## Choose the smallest relevant path

| Author’s decision | First check | Evidence to hand off |
|---|---|---|
| Is the contribution legible to this readership? | [fit](../tjyj-fit/SKILL.md) | Statistical object and what the current evidence changes |
| Is growth real or a change of basis? | [measurement](../tjyj-measurement/SKILL.md) | Common-boundary bridge, price basis and residual |
| Can respondents stand for the population? | [survey](../tjyj-survey/SKILL.md) | Frame, inclusion, nonresponse and variance design |
| Does the conclusion follow? | [inference](../tjyj-inference/SKILL.md) | Claim, comparison and supported interpretation |
| Are simulated performance and calibration credible? | [simulation](../tjyj-simulation/SKILL.md) | Run registry, error budget and proof dependencies |
| Can readers recover the number shown? | [display](../tjyj-display/SKILL.md) | Exhibit-to-output links, units and exceptions |
| Are files ready for review? | [anonymity](../tjyj-anonymity/SKILL.md) then [submission](../tjyj-submission/SKILL.md) | Reviewer-visible copy, portal fields, manual checks |
| What must accompany this version? | [replication](../tjyj-replication/SKILL.md) | Requirements by stage and permission, not a blanket upload |
| Did the revision resolve the original issue? | [revision](../tjyj-revision/SKILL.md) | Change ledger and downstream checks |

## Keep the two submission gates distinct

**Initial review.** Check G and F together. An author’s name in a publication layout belongs outside the anonymous upload. Audit the AI record and deposit conditions before indicating readiness. The data announcement highlights later delivery; its linked specification also names submission-time files for particular research designs. Treat an absent upload field as a question for the author to verify, not a waiver.

**After a decision.** A request for revision calls for a revised manuscript and change explanation. A proposed-acceptance notice calls for checking its actual terms and the ten-day response window. Distinguish disclosure to the editorial office from public release. Never sign, submit or transfer protected information on the strength of this workflow.

## Return a decision, not twelve reports

Use the author’s language. Lead with the one issue most likely to change the next action, followed by evidence, source type (editorial rule or analytical recommendation), next check and items not inspected. For example: “表 2 的同比基数更换了行业范围；请先提供同口径基期数。初投附件要求另行核对，尚未查看系统。” If the question is narrow, stop once answered. The [synthetic handoff](../../resources/worked-examples/handoff.md) shows how the same file set can be suitable for one purpose and insufficient for another.

## Synthetic triage: one date is missing

```text
Role: author; original submission: 2026-03-02
Current message: “请补充说明，注明抽样框更新的时间”
Attached: revised weights; no proposed-acceptance notice
Route: survey → revision → anonymity
Do not: start a deposit countdown or restore names.
First action: locate the old/new frame dates in the author’s change log.
If the author instead confirms receipt of a proposed-acceptance notice:
  reopen replication, obtain its receipt date, and inspect the listed files
  before declaring the package ready. A revised weight file alone does
  not show whether sampling uncertainty or online tables were recomputed.
```
