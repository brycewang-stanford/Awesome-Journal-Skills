---
name: ecai-review-process
description: Use when reasoning about how an ECAI submission is evaluated — two-phase double-blind review with early rejection after Phase 1, the senior program committee, the single author-response window, reciprocal reviewing, an accept/reject decision (no journal-style major-revision round), and how ECAI's process differs from AAAI, IJCAI standalone, and AAMAS.
---

# ECAI Review Process

Model the pipeline before interpreting any single review. ECAI runs a **single-round, double-blind
conference review with a rebuttal** — not a journal-style revise-and-resubmit. The most
consequential mental shift for authors arriving from a journal (or from a venue with a major-
revision decision) is that there is **no second submission**: the paper you submit, plus one
short author response, is the whole story. The live edition, **ECAI 2027**, is standalone and
publishes its own two-phase process (main-track call, checked 2026-12-27).

## Process model (ECAI 2027 main track)

- **Double-blind** throughout. (PAIS 2027 is **single-blind**.)
- **Phase 1:** each submission gets at least two reviews. Papers without sufficiently positive,
  good-quality reviews may be rejected at the **11 June 2027** notification, **without any author
  response**.
- **Phase 2:** surviving papers get at least one more review and full discussion. Authors may send
  one concise response, **26-30 June 2027**, to clarify misunderstandings and answer questions; it
  is "not a venue for introducing substantial new results".
- **Decision:** accept or reject on **16 July 2027**, weighing the reviews, the response, reviewer
  discussion and senior program-committee recommendations. No revision round.
- **Criteria named in the call:** relevance, clarity, significance, originality, technical
  soundness, reproducibility, scholarship, potential impact and quality of presentation.
- **Resubmission file:** if the paper was rejected elsewhere in the previous 12 months, reviewers
  can see how you handled the earlier reviews (`ecai-submission`).

For comparison, IJCAI-ECAI 2026 followed IJCAI's process: summary reject on 4 March, author
response 7-10 April, notification 29 April 2026.

The call speaks of a **senior program committee** (SPC). Where this skill says "area chair", read the
SPC member who oversees your paper.

## Reading the decision categories

| Decision | What it means | Author move |
|---|---|---|
| Accept | Contribution and evidence hold | Camera-ready in the correct template; do not expand scope |
| Reject (after full review) | A soundness, significance, or clarity gap the rebuttal did not close | Revise substantively and reroute (AAAI/IJCAI/a specialist venue) or resubmit next ECAI |
| Phase 1 reject (2026: summary reject) | Out of scope, below bar on the first reviews, or a formatting/anonymity violation caught early | Do not appeal into the void — fix the structural issue before any resubmission |

The strategic reading: because there is **no major-revision safety net**, the submitted paper must
already be complete — the proof finished, the baseline fair, the claim matched to the evidence. A
gap you were "planning to fix in revision" has nowhere to go.

## How ECAI differs from its siblings

- **vs. a journal / major-revision venue:** ECAI has **no Major Revision decision**. You cannot
  count on a second round; there is one rebuttal, then accept/reject.
- **vs. AAAI:** AAAI and ECAI are both general-AI, double-blind, single-round with rebuttal, but on
  different calendars and templates (AAAI style vs the ECAI template) and governed by
  different bodies (AAAI vs EurAI). Never assume shared dates or format.
- **vs. IJCAI (standalone years):** ECAI is EurAI's European flagship; IJCAI is the international
  one. In **2026 they were the same event** (joint IJCAI-ECAI) on IJCAI's process; ECAI 2027 is
  standalone again, with its own call, template and PAIS.
- **vs. AAMAS / KR / specialist venues:** those run their own reviewing for multi-agent systems or
  knowledge representation; a paper matched better to a specialist reviewer pool may fare better
  there than in ECAI's broad pool (`ecai-topic-selection`).

## Who reads you

Expect at least three reviewers for a paper that reaches Phase 2, under the senior program
committee. Submitting also carries a duty: for ECAI 2027 each paper nominates one qualified author
(at least three papers in leading AI conferences or journals) as a **reciprocal reviewer**, and
unfinished or late reviews without an approved exception may get **the associated paper desk
rejected**. Because ECAI
spans symbolic AI, planning, KR, multi-agent systems, and ML, matching your topics well is what
gets you *expert* reviewers rather than distant ones. Vague method descriptions get caught in the
discussion the area chair runs, not skimmed.

## Where author leverage actually exists

```text
[Before submission]  topics/keywords -> area chair + reviewer pool     (largest lever)
[Phase 1 risk]       scope, formatting, anonymity, page budget, and a paper that convinces
                     two reviewers unaided: there is no response before this cut
[Rebuttal]           correct factual misreadings, supply one asked-for number,
                     answer the specific objection each reviewer raised
[After reject]       no appeal that reopens the decision; reroute or resubmit next cycle
```

A rebuttal moves borderline papers when it corrects a factual misreading or provides a clarification
a reviewer said was missing; it does not move papers when it argues taste or promises future work.
With only one response and no revision round, the rebuttal is a **precision instrument**, not a
plan.

## Reading a review packet

Weight reviews before answering. A review that cites your definitions, lemmas, and tables was read
closely; its author is your likely advocate if the rebuttal holds. A review that discusses only
novelty has left soundness to the others — answer each reviewer on the axis they raised. The area
chair, not any single reviewer, drives the outcome in discussion, so a response that gives the AC a
clean reason to champion the paper is worth more than one that "wins" against a hostile reviewer.

## Misreadings to avoid

- **Expecting a revision round** — there is none; the submission is final bar minor camera-ready.
- **Treating the rebuttal as a debate** — the AC-led discussion decides; your text is evidence for
  an advocate, not a closing argument.
- **Counting on the response to rescue a weak first read** — a paper cut in Phase 1 never gets one.
- **Projecting last year's process** — a standalone ECAI and a joint IJCAI-ECAI year differ in
  organizer, template, and sometimes mechanics; confirm the current edition.

## Output format

```text
[Process stage] pre-submission / Phase 1 / Phase 2 / author response / final
[Edition] ECAI 2027 (standalone) / other: <which call was read>
[Decision] accept / reject / Phase 1 reject, with the criterion driving it
[Criterion map] each review point -> significance | soundness/proof | evidence | clarity | fit
[Leverage plan] the rebuttal move that can actually change this AC's recommendation
[Forbidden moves] identity leak / new unsupported claims / promising a revision that cannot happen
```
