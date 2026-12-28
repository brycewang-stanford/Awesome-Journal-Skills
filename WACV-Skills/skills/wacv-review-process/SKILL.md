---
name: wacv-review-process
description: Use when reasoning about how WACV decides a paper, covering the two-round model, the Round 1 Accept / Revise-and-Resubmit / Reject recommendations, the one-page rebuttal that accompanies a revision, the lack of any response for new Round 2 papers, area-chair consolidation, double-blind confidentiality, and where author leverage actually exists across the two rounds.
---

# WACV Review Process

Use this to model the machine WACV runs your paper through, so effort lands where it moves
a decision. WACV's pipeline is unlike its CVF siblings: it is a **two-round, journal-style
process** with an explicit revision path. Facts below are the WACV 2027 cycle as read
on 2026-12-27; reopen the current Reviewer Guidelines and Dates page before relying on a
date or rule.

## The two-round pipeline

Each Round 1 submission is seen by **at least three reviewers**; the area chair consolidates
the reviews and issues one of three recommendations:

| R1 outcome | What it means | What happens next |
|---|---|---|
| **Accept** | The paper clears the bar as submitted | Proceeds to camera-ready |
| **Revise and Resubmit** | Not accepted, but plausibly fixable within the cycle | Revised paper + one-page rebuttal by the Round 2 deadline, back to the **same reviewers and ACs** |
| **Reject** | Concerns too large for a short-timeframe revision | Out for this cycle; sending it to Round 2 as a new paper is a desk reject |

Round 2 then reviews **two populations together**: the revised R1 (Revise-and-Resubmit)
papers and brand-new Round 2 submissions. Round 2 recommendations are **Accept or Reject**
only. The scale of the middle band is the headline fact: in WACV 2025's Round 1, of 1381
submissions, roughly 12% were accepted outright, ~37% rejected, and **~51% invited to
revise** — about half of that round went on to the revision lap.

## Where the rebuttal fits (and where it doesn't)

- **No rebuttal before the Round 1 decision.** Reviews and decisions are released together
  (August 7 in 2026).
- **The one-page rebuttal goes with the revision.** A Revise-and-Resubmit paper returns as a
  revised PDF plus a single-page rebuttal (template in the author kit) that answers the concerns
  and highlights the changes. The final decision follows with no further response step.
- **New Round 2 papers have no rebuttal.** Plan accordingly — an R2 paper cannot argue itself
  out of a weak first submission after the fact.

## Confidentiality and conduct

Reviewing is double-blind: authors do not learn reviewer or AC identities, and reviewers
should not be able to infer authorship beyond reasonable doubt. Review content is
confidential; do not seek reviewer identities, post reviews, or contact chairs to
circumvent the process. Treat the AC as the reader who must reconcile three reviews into
one recommendation — clarity aimed at the AC pays off more than point-scoring a single
reviewer.

## Author leverage, by stage

```text
R1 reviews+decision  → arrive together; nothing to file before the decision
R1 = Accept          → move to camera-ready (see wacv-camera-ready)
R1 = Revise&Resubmit → the real work: make the reviewer-requested changes, write the one-page
                       rebuttal, keep paper and artifact in sync for Round 2
R1 = Reject          → harvest the reviews; re-target (see wacv-topic-selection) or rebuild
R2 (revised paper)   → the revision and its one page are the whole argument
R2 = Accept/Reject   → terminal for the cycle
```

The highest-leverage moment at WACV is **not** the rebuttal — it is executing a clean
Revise-and-Resubmit. A paper that reads its R1 reviews as a concrete revision spec, makes
exactly those changes, and documents them, is in a far stronger position than one that argues.

## Reading a recommendation honestly

- A **Revise and Resubmit** is an invitation, not a soft reject: it means the reviewers
  believe the gap is closable this cycle. Treat every requested change as load-bearing.
- An **Accept** at R1 is rare and clean — do not reopen the paper beyond camera-ready fixes.
- A **Reject** with substantive reviews is still valuable input for a sibling venue or the
  next cycle; separate "reviewers missed it" from "the paper did not answer the
  obvious question", and check the second before you claim the first.

## Reverify each cycle

- Whether the two-round model, the three R1 recommendations, and the R2 Accept/Reject set
  still hold.
- The rebuttal's format and length, and that new Round 2 papers have none.
- Reviewer count per paper and reviewer conduct rules. In 2027 all authors had to be willing to
  review, and late or "highly irresponsible" reviews (including LLM-generated ones) could get the
  reviewer's own papers desk rejected.
- The exact R1/R2 review and decision dates.

## Output format

```text
[Stage] R1 review / R1 decision / revision / R2 review / final decision
[R1 outcome] Accept / Revise&Resubmit / Reject
[Highest-leverage action now] <revision spec | one-page rebuttal | re-target>
[If R&R] reviewer-requested changes enumerated: yes/no
[AC-facing clarity] <the one thing the AC must be able to conclude>
```
