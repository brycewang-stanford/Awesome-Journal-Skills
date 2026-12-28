---
name: colt-review-process
description: Use when reasoning about COLT (Conference on Learning Theory) peer review — the double-anonymous-with-informed-area-chair model, correctness-first evaluation by expert theorists, the rebuttal stage before decisions, single-track acceptance stakes, and how PMLR publication and the community's proof culture shape outcomes.
---

# COLT Review Process

Use this to plan around COLT's review pipeline. Process facts below were verified
against the COLT 2027 CFP on 2026-12-27; mechanics are re-decided by each edition's
program chairs, so reconfirm in the cycle you are in.

## The COLT 2027 pipeline

- Submission by January 29, 2027 (AoE) for COLT 2027, the 40th edition; the portal is
  not yet announced on 2026-12-27 (CMT in 2025-2026).
- Before review, a per-author submission cap may be applied retroactively, with surplus
  papers removed blindly at random; the chairs expect a cap between 3 and 5. Papers whose
  authors are all within the cap are all reviewed.
- Double-anonymous refereeing with a twist: reviewers do not see author names, but the
  area chair handling the paper does, and may reveal identities to a reviewer during
  the rebuttal period on request when needed for a proper review.
- Initial reviews go to authors before decisions; the COLT 2027 expected rebuttal
  period is March 29 to April 2, 2027, and authors are notified on or before May 3,
  2027. (COLT 2026 for comparison: reviews April 3, responses due April 10, discussion
  April 10-20, notification May 4.)
- Accepted papers appear in PMLR (v336 carried COLT 2026; the 2027 volume
  number is assigned at publication), with an opt-out to a 1-page extended abstract
  pointing to an open-access archival version.
- COLT is run by the Association for Computational Learning, with program chairs
  rotating yearly: COLT 2027 Program Chairs are Ruth Urner and Wouter Koolen; COLT 2026
  had Steve Hanneke and Tor Lattimore.

## Who reviews a COLT paper

The pool is learning theorists: statistical learning, online learning and bandits,
optimization theory, RL theory, privacy, and adjacent CS theory. Practical
consequences:

- Expect at least one reviewer working within epsilon of your subfield who will
  actually verify proofs, not skim them.
- "Standard techniques" claims get adjudicated by people who know the standard
  techniques' exact reach — bluffing about novelty of technique fails here faster than
  anywhere else in ML.
- Empirical framing earns nothing by itself; a reviewer may value an illustrative
  experiment, but no reviewer will accept one in lieu of a proof.

## What the scores actually track

| Dimension | Raises it | Sinks it |
|---|---|---|
| Correctness | Complete proofs, tracked constants, checked external results | One irreparable gap — usually terminal regardless of other strengths |
| Significance | Resolving a known open question; improving a known rate; a clean new model | A bound in a model nobody asked about, unmotivated |
| Novelty of technique | An argument that visibly cannot be assembled from known parts | A reduction the reviewer completes in the margin |
| Tightness / completeness | Matching upper and lower bounds; explicit regime coverage | Upper bound only, gap to the known lower bound unexamined |
| Exposition (high emphasis in the COLT 2027 call) | Motivates the problem, places it among neighbouring work, explains the insight; formal setup early, roadmap per proof, stable notation | Definitions scattered; appendix required to parse the theorem |

## Decision dynamics

- One sustained correctness objection outweighs any number of enthusiasm points; the
  AC's first job is deciding whether the proofs close.
- Because the AC knows author identities, arguments in rebuttal should stand on
  mathematics alone — appeals to seniority or track record are visible and land badly.
- Significance disputes ("who cares about this model?") are where rebuttals genuinely
  move decisions: a crisp paragraph tying the model to a named prior line, an open
  problem, or an empirical phenomenon can flip a fence-sitter.
- COLT 2026 accepted 191 of 657 submissions, about 29%
  ([chairs' preface](https://proceedings.mlr.press/v336/hanneke26a.html), read 2026-12-27).
- COLT is single-track and relatively small; acceptance implies your talk enters the
  entire community's field of view, and the bar reflects that.
- Do not count on shepherding ("accept with minor revisions verified by the AC") for
  fixable issues: the COLT 2027 call does not mention it (read 2026-12-27), and its use
  in past editions is unconfirmed.

## Reading a COLT review

```text
Review anatomy — where the decision signal lives:
1. Summary paragraph      -> did the reviewer parse the model correctly?
                             If not, your rebuttal's first job is the misread.
2. "Detailed comments"    -> line-numbered proof remarks; each is a verification
                             trace. Silence about App. C means C was not read.
3. Questions to authors   -> the actual decision hinges; answer these first.
4. Typo list              -> free labor; acknowledge briefly, fix silently.
```

Reviews that engage deeply with the proofs are good news even when negative — the
paper was taken seriously, and precise objections are answerable. The dangerous review
is the short, high-level one; it signals the significance case never landed, and that
is a framing problem the rebuttal must solve.

## After the decision: reading the outcome

- **Accept:** the reviews still matter — camera-ready promises made in rebuttal are
  expected in the final PDF, and the AC may check (`colt-camera-ready` keeps the
  ledger).
- **Reject with proof-level reviews:** you received a free verification report from
  three experts. Patch the mathematics, then choose between the next COLT, ALT
  (the same community's sister venue, roughly anti-phased deadline), or a journal if
  the fixed version grew.
- **Reject with significance objections only:** the theorems survived; the framing
  died. Rebuild the known-vs-new ledger and the model-motivation paragraph before
  resubmitting anywhere — the same reviewers may see it again in a small community.
- **Reject you believe is wrong:** there is no formal appeals process to rely on;
  the productive channel is a stronger paper, since the community re-reviews
  resubmissions on their mathematics.

## Confidentiality and conduct

- Submissions are confidential; reviewers may not use or share the results before
  publication.
- COLT 2027 reviewers may use privacy-compliant LLMs to assist their review (no training on
  logged data, limited retention) and must declare the extent in a confidential comment to
  SPC members and PC chairs; sharing a submission with any other LLM is not allowed.
  COLT 2026 barred reviewers from sharing submissions with any LLM.
- The extent of LLM use an author declares in the "AI usage" section will not decide
  acceptance, according to the COLT 2027 call.
- COLT publishes a code of conduct for participants (a COLT 2027 page exists at
  learningtheory.org/colt2027/code-of-conduct.html); professional-conduct expectations
  extend to the rebuttal tone.
- Reviewer conflicts run through the portal's (CMT in 2025-2026) domain and coauthor
  declarations — enter them completely, since the informed-AC model depends on
  accurate conflict data.
- Discussing your submission publicly (talks, social media) during review is not
  forbidden by anonymity rules aimed at reviewers, but volume-seeking publicity
  during the review window is poor form in a community this small.

## Cycle-volatility warnings

- Portal, anonymity mechanics, rebuttal format, shepherding, and decision timeline are
  annual decisions; reconfirm the COLT 2027 dates above against the live page.
- Reviewer-volunteering expectations for submitting authors have not been a stated
  COLT policy in the verified material; do not assume one either way without the
  current CFP.

## Output format

```text
[Stage] pre-submission / under review / rebuttal / decision
[Score driver] correctness / significance / technique / tightness / exposition
[Reviewer engagement] deep proof-level / shallow-summary (framing failed)
[Rebuttal leverage] <the one thread that can move the decision>
[Process facts to reconfirm] <current-cycle items not yet announced>
```
