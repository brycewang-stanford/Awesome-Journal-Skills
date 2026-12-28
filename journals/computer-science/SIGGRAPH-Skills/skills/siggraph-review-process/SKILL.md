---
name: siggraph-review-process
description: Use when modeling the SIGGRAPH / SIGGRAPH Asia Technical Papers review pipeline and calibrating expectations, covering the single 6-point score scale, the primary/secondary/tertiary reviewer structure, the 1000-word rebuttal, the Technical Papers Committee meeting, conditional acceptance with second-stage verification, and the committee's Journal-vs-Conference acceptance decision.
---

# SIGGRAPH Review Process

Understanding the SIGGRAPH pipeline tells you where author leverage exists and where it does not.
The process is a hybrid: a **conference clock** (one deadline, a short rebuttal, a committee
meeting that decides in one round) wrapped around a **journal bar** (every paper is judged
as an ACM Transactions on Graphics article, with a conditional-accept revision to reach that bar). Facts below trace
to the SIGGRAPH 2027 call and reviewer-instructions/ethics page (`resources/official-source-map.md`,
re-verified 2026-12-27); reconfirm per cycle. Review is **double-blind**, and every paper that
survives the sort gets **at least four full reviews** (secondary + three or more tertiary) with the primary
moderating.

## The pipeline

```text
Submission form (authors locked) -> full submission (PDF + supplemental video)
   -> assignment to a Technical Papers Committee member (primary) + secondary + external tertiary reviewers
   -> reviews written; authors see the full set
   -> rebuttal window (<=1000 words, text only, anonymous)
   -> Technical Papers Committee meeting: conditional accept (Journal or Conference) / reject
   -> [if conditional] second-stage review verifies the final version
   -> publication in the SIGGRAPH issue of ACM TOG (or the Conference Proceedings)
```

## One scale for everyone

SIGGRAPH 2027 has one submission track, and every paper is scored on a **single scale**: Strong Reject,
Reject, Borderline Reject, Borderline Accept, Accept, Strong Accept. The score answers one question:
is this a **Journal Paper**? Reviewers do not recommend a type of acceptance; those recommending
rejection also say whether **insufficient validation or comparisons** is the main reason, and that
answer is what can open the Conference outcome. Write one paper to the journal bar — you do not get to
argue "but it's only a conference paper."

## Who reads your paper

- A **primary** (a Technical Papers Committee member) owns the paper, recruits reviewers, and
  presents it at the committee meeting.
- A **secondary** committee member and **external tertiary** reviewers provide additional expert
  reviews. Graphics reviewers are domain-deep and will *run the supplemental video* and scrutinize
  comparisons and timings.
- The **rebuttal** is read by these referees and folded into the committee discussion — the primary
  carries your paper's case into the room, so answer the objection the primary will have to defend.

## Where leverage exists

| Stage | Author leverage | Reality |
|---|---|---|
| Submission | High | The paper + results video are 95% of the outcome; write and shoot them to the journal bar |
| Rebuttal | Narrow but real | 1000 text-only words can flip a *factual* error, rarely a judgment |
| Committee meeting | None directly | The primary argues on your behalf; you are not in the room |
| Conditional accept | High | Deliver every required change; the second-stage reviewer can still hold the paper |
| Journal vs Conference | Only through length | At most 9 pages excluding references keeps the Conference outcome open; the committee decides, and you cannot request or appeal it |
| Your own review duty | High, and a risk | Failing the reviews you committed to desk-rejects all your submissions |

## Conditional acceptance and the second stage

A SIGGRAPH accept is almost always **conditional**: the committee lists required changes, and a
committee member verifies in a **second reviewing process** that the final version is acceptable
and the changes were made. This is the journal-grade revision folded into a conference calendar —
treat the conditions as binding, not advisory (see `siggraph-author-response` and
`siggraph-camera-ready`).

## The Journal-or-Conference decision (2027)

Every submission is considered as a Journal (TOG) paper. After the rebuttal, the primary and secondary
may recommend a **Conference Paper** acceptance only when all three hold:

1. the preliminary recommendation is "rejected" or "tabled";
2. most reviewers recommending rejection gave insufficient validation or comparisons as the main reason;
3. the submission is at most **9 pages** excluding references (figures and tables count).

They do so when the paper has important new ideas that are not yet thoroughly validated. Reviewers may
not ask you to cut a longer paper to qualify. A Conference acceptance is a real SIGGRAPH paper and
presentation, published in the Conference Proceedings instead of the TOG issue.

SIGGRAPH Asia 2026, the last published Asia call, still let authors choose dual-track (7 pages) or
Journal-only; its 2027 rules are not out as of 2026-12-27.

## SIGGRAPH 2027 dates to plan around (22:00 UTC)

Reviews and rebuttal open 8 March, rebuttal due 15 March, decisions 5 April, revised paper 4 May, final
version 11 May 2027. Reviewers may not use an LLM to write reviews, and that applies to the reviews you
owe as an author.

## Calibrating outcomes

- SIGGRAPH acceptance has historically run in the **~20-30%** range across the whole program with
  **no fixed quota** — the number emerges from the committee, not a target. (SIGGRAPH 2025: >970
  submissions, 306 accepted; SIGGRAPH 2026: 1,177 submissions, 327 accepted, 27%, per the
  [TOG 45(4) editorial](https://dl.acm.org/doi/10.1145/3815597).)
- A borderline paper is decided by the **video and the comparisons**, not by the rebuttal. Invest
  accordingly *before* submission.
- If rejected, the standard path is to revise using the reviews and target the *next* cycle
  (SIGGRAPH Asia after SIGGRAPH, or vice versa) — see `siggraph-workflow` and
  `siggraph-topic-selection`.

## Output format

```text
[Stage] pre-submission / awaiting reviews / rebuttal / post-decision / conditional
[Score read] where the pivotal reviewer sits on the 6-point scale
[Leverage] what this stage can and cannot change
[Rebuttal target] the factual error / specific question to address (if in window)
[If conditional] required changes -> plan -> second-stage risk
[Outcome space] <=9 pages: Journal, Conference or reject / >9 pages: Journal or reject
```
