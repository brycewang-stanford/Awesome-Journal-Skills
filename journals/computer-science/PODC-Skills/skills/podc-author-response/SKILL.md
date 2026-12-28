---
name: podc-author-response
description: Use when writing an ACM PODC rebuttal/author response, which PODC 2027 offers for every reviewed submission — covering how to correct a proof misreading, supply a missing lemma or bound, prioritize soundness questions over taste, and behave correctly given that PODC has no revision round to fall back on.
---

# PODC Author Response

PODC 2027 gives every reviewed submission a rebuttal: "authors will have a chance to submit a rebuttal
responding to the reviews" ([call](https://www.podc.org/podc2027/call-for-papers/), read 2026-12-27).
The dates are still "TBD" and no length limit is stated. The PODC 2026 call described no rebuttal, so
confirm the phase again for any later edition. The response is high-stakes and about the **proof**, not
about persuasion.

## First: check the window

- Watch the call and the submission site for the rebuttal dates and any length limit.
- Keep a proof-owner among the authors free between the 8 February 2027 deadline and the decision.
- There is no revision round after it: the decision rests on the submission plus this answer.

## What a PODC rebuttal can and cannot do

A rebuttal moves a borderline **proofs** paper when it:

- **Corrects a factual misreading of the proof** — "Reviewer 2 reads Lemma 3 as assuming synchrony;
  it assumes only eventual delivery, as stated in the model box (§2)." This is the highest-value
  move: a reviewer who misread the argument may become an advocate once corrected.
- **Supplies a missing step a reviewer flagged** — a short proof of a lemma, a clarification of a
  case the reviewer thought was open, or a pointer to where in the full version it already appears.
- **States a bound or assumption precisely** — resolving an apparent gap that was really a notation
  ambiguity.

A rebuttal does **not** move a paper when it:

- **Argues taste or significance** — "we believe this is important" changes no mind; the committee
  weighs significance among themselves.
- **Adds a new result** — you cannot repair a fundamentally incomplete paper in a rebuttal; there is
  no revision round to carry new material into the final version safely.
- **Contests a real proof gap** — if the gap is genuine, no wording fixes it; concede and plan for a
  later venue.

## Prioritize by axis

Answer each reviewer on the axis they actually raised (`podc-review-process`):

```text
[Correctness question]  answer first and concretely: point to the model box, or give the short proof
[Model/assumption doubt] clarify exactly which assumption is used and where it is declared
[Novelty/delta doubt]    cite the precise prior bound and restate your delta in model+cost terms
[Significance opinion]   acknowledge briefly; do not spend the word budget litigating taste
```

Spend the limited length on the **soundness and model questions** that can actually flip a vote, not
on the subjective ones that cannot.

## Identity and links

- PODC 2027 submissions are **not anonymous**, so you may refer to your own prior work and public full
  version directly. If a later edition restores double-blind review, keep the response anonymous.
- A link is no substitute for the answer: state the lemma or bound in the response itself.
- If AI tools were used substantively in new material, disclose it as the call requires for the paper.

## Tone and structure

- **Open with the single most consequential correction**, not with thanks-boilerplate.
- **Be specific and verifiable:** section/lemma numbers, one-line proofs, exact bounds. A reviewer
  will re-check what you claim.
- **Concede cleanly** where a reviewer is right; a targeted concession plus a fix elsewhere reads as
  competence, not weakness.
- **Stay brief.** Respect the length limit; a focused response on the two pivotal points beats a
  point-by-point wall that buries them.

## If the paper is rejected, or an edition has no rebuttal

- The decision is final on the submitted paper; there is no mechanism to add the missing lemma now.
- Channel the lesson into the resubmission: close the flagged gap, prove the matching lower bound, or
  reroute to DISC / a focused venue / a journal (`podc-topic-selection`).
- Post the corrected full version to arXiv so the community sees the complete, fixed argument.

## Common failures

- **Assuming the 2027 rebuttal carries over** to a later edition — confirm first.
- **Arguing significance** instead of answering the correctness question.
- **Promising a fix** as if there were a revision round to deliver it in.
- **Answering by link** instead of in the response text.
- **Ignoring the reviewer's actual axis** and answering a different objection.

## Output format

```text
[Rebuttal window] <dates and length limit once announced> — confirmed on the call
[Pivotal points] the 1-2 corrections that can actually flip a vote
[Per-review answers] review point -> axis -> concrete, verifiable response (or clean concession)
[Self-contained] every answer stated in the response, not only linked?
[If rejected] resubmission/reroute plan; corrected arXiv full version posted?
```
