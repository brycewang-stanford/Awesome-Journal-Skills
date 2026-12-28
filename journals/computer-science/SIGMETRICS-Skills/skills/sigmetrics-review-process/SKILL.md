---
name: sigmetrics-review-process
description: Use when reasoning about how an ACM SIGMETRICS submission is evaluated, covering the hybrid conference-journal model, double-anonymous review, the three first-round outcomes (Accept with Shepherding / Resubmit / Reject), the resubmission treated as a new submission at one of the next three deadlines, the 12-month resubmission bar, the reciprocal-reviewing requirement, and how SIGMETRICS differs from IMC, SIGCOMM, and NSDI.
---

# SIGMETRICS Review Process

Model the pipeline before interpreting any single review. SIGMETRICS's process is a **hybrid of the
conference and journal models**: papers are POMACS articles, and the first-round decision is one of
**three** outcomes, not a binary accept/reject. The most consequential mental shift for authors
arriving from a journal is that **Resubmit is not a revise-and-resubmit with the same referees**: it
waives the 12-month ban, but the revision is **treated the same as a new submission and may be
reviewed by different reviewers** (SIGMETRICS 2026 and 2027 calls, read 2026-12-27).

## Process model

- Submission and review run on **HotCRP**, one site per rolling deadline, with **double-anonymous**
  review (the Operational Systems Track may reveal the deploying org/system).
- Reviewers weigh the **rigor of the model or measurement**, the **correctness of proofs**, the
  **validity of assumptions**, the fairness and soundness of any empirical/simulation evidence,
  novelty, and reproducibility. SIGMETRICS reviewers check theorems, not just plots.
- **Three first-round outcomes:**
  - **Accept** — every accepted paper is **shepherded**, so reviewer-required changes are
    incorporated into the final POMACS version.
  - **Resubmit** — for papers close to the acceptance threshold that need a major revision. The
    12-month ban is waived and the authors may submit a revision to **one of the next three
    submission deadlines** (which may fall in the next conference year). It is handled as a new
    submission, possibly by a different set of reviewers.
  - **Reject** — may **not** be resubmitted to any SIGMETRICS deadline within **12 months** of the
    initial submission.
- Accepted papers publish in **POMACS**; summer/fall acceptances appear before the conference. Authors
  may instead opt out with a 1-2 page extended abstract in Performance Evaluation Review.
- **Reciprocal reviewing (new for the Fall and Winter 2027 deadlines):** each submission nominates one
  senior co-author as a referee. Missing a nominee when a suitable co-author exists, or a nominee who
  does not deliver, leads to rejection. Papers with a TPC-member co-author or no senior co-author are
  exempt.
- The call describes **no author rebuttal** and no response-letter format.

## Reading a decision against the categories

| Decision | What it means | Author move |
|---|---|---|
| Accept (shepherded) | Rigor and evidence hold; shepherd will enforce specific fixes | Execute the shepherd's list precisely; do not reopen scope |
| Resubmit | Near the bar, but needs a major revision: a missing proof case, an unvalidated assumption, a needed experiment | Fix every concern raised, then make the paper convincing to reviewers who never saw the first version; choose among the next three deadlines |
| Reject | Structural: flawed model, wrong metric, unfixable evidence | Reframe or reroute; you cannot resubmit to SIGMETRICS for 12 months |

The strategic reading: write the initial submission so that whatever is weakest is **fixable in one
revision round** (a proof case you can add, a simulation you can run) rather than **structural** (a
model that does not capture the system). The process rewards repairable papers, but a resubmission
carries no presumption of acceptance.

## The Resubmit mechanics (the distinctive SIGMETRICS move)

- The revision may target **one of the next three deadlines** — pick the one that gives you enough
  time to fix the paper without rushing.
- **Expect new objections.** Because it is treated as a new submission and may get different
  reviewers, fixing the old list is necessary but not sufficient; there is no closed-list guarantee.
- **Simultaneous-submission caution:** the call says a paper being considered for a "one-shot
  revision" (its wording in that paragraph) may not go to another conference or journal before it is
  withdrawn from the SIGMETRICS process.

## How SIGMETRICS differs from its siblings

- **vs. IMC (Internet Measurement Conference):** IMC is a measurement-only venue with two deadlines a
  year (IMC 2027: 17 November 2026 and 7 April 2027) and a one-shot revision seen by the same
  reviewers; SIGMETRICS runs three rolling deadlines, publishes in POMACS, and welcomes **theory** and
  **learning** alongside measurement. Do not assume IMC's calendar, scope, or revision model.
- **vs. SIGCOMM / NSDI:** those are networking-systems conferences with their own revision rules;
  SIGMETRICS's identity is the **rigorous performance-evaluation** framing (proofs of bounds) and the
  three-deadline journal hybrid. A systems-building paper often fits NSDI/OSDI
  better than SIGMETRICS.
- **vs. a journal (TON, Performance Evaluation):** journals usually keep a revision with its original
  referees; SIGMETRICS treats a resubmission as new and ties publication to a conference
  presentation.

## Who reads you

Expect reviewers who are performance-evaluation specialists: they will read a proof for a missing
case, ask whether the M/G/1 (or other) assumptions match the measured workload, check whether a
baseline is fairly tuned, and open the simulator to see whether the analytic curve really matches.
Vague assumptions and hand-waved proofs get caught, not skimmed.

## Where author leverage actually exists

```text
[Before submission]  track + abstract -> reviewer pool               (largest lever)
[During review]      no author turn is described in the call
[Resubmit]           a real second chance: fix every concern, use up to three later deadlines, and
                     write for reviewers who may be new to the paper
[After reject]       12-month bar on SIGMETRICS resubmission -> reroute meanwhile
```

## Misreadings to avoid

- **Treating Resubmit as a conditional accept** — the revision is reviewed as a new submission.
- **Assuming the same reviewers will see your fixes** — they may not; the paper must stand alone.
- **Forgetting the 12-month bar** after a reject when planning the calendar.
- **Ignoring the shepherd** on an accept — unincorporated shepherd requests can hold the final
  version.

## Output format

```text
[Process stage] pre-submission / awaiting reviews / resubmit / shepherding / accepted
[Decision category] accept with shepherding / resubmit / reject, with the criterion driving it
[Criterion map] each review point -> rigor | proof correctness | assumption validity | evidence | novelty | reproducibility
[Revision plan] which subsequent deadline, and the concerns to fix for possibly new reviewers
[Forbidden moves] identity leak / dual-submission before withdrawing / unaddressed reviewer concern
```
