---
name: ccs-review-process
description: Use when explaining or planning around ACM CCS peer review, the two-cycle HotCRP workflow, decision categories including minor revision, the rebuttal window, the adversarial reviewer pool, ethics and disclosure scrutiny, meta-review dynamics, and ACM proceedings outcomes.
---

# CCS Review Process

Use this to reason about review-stage strategy. Reopen the current CFP, the cycle's HotCRP
site, the reviewer guidelines if posted, and the ethics policy before making process claims.

## Process model

- CCS runs two review cycles per year on HotCRP, each with abstract registration, full-paper
  submission, review, a rebuttal window, and notification.
- CCS 2027 adds **R0 triage**: shortly after the full-paper deadline, Associate Track Chairs and
  Track Chairs reject papers that are clearly immature (very hard to understand, unclear
  contribution, missing or inadequate evaluation, unsupported conclusions). Doubtful cases go to
  regular review. Authors get a short meta-review, possibly together with the R1 notifications on
  March 3, 2027 (first cycle) or June 2, 2027 (second cycle).
- Reviewers assess threat-model soundness, novelty, technical correctness, evidence quality,
  ethics and responsible disclosure, and significance to the security community.
- Decisions are not binary: CCS 2027 uses accept (possibly shepherded), minor revision (revised and
  re-evaluated in the same cycle), and reject. A first-cycle reject cannot return that year.
- An ethics or disclosure concern can sink an otherwise strong paper whatever its
  technical scores. The CCS 2027 call names no separate ethics reviewer.
- Reviewers may not give submissions to any LLM system; AI may only polish the prose of their own
  review (CCS 2027).
- After the full-paper stage, withdrawal needs exceptional circumstances and Program Chair
  approval (CCS 2027).
- Accepted papers publish in the ACM Digital Library proceedings, so camera-ready and metadata
  compliance matter as much as the initial decision.

## Who reviews here

- The pool is adversarial by training: expect at least one reviewer to attack your threat
  model, look for the assumption that makes the attack easy, and probe whether the defense was
  tested against an adaptive attacker.
- CCS is broad, so a paper may draw reviewers from an adjacent sub-area; the threat model and
  intro must orient a web-security reviewer to a crypto result and vice versa.
- Borderline papers usually fall on one of three edges: an attacker assumption too strong to
  be interesting, a defense never adapted against, or an ethics gap left unaddressed.

## Scoring leverage table

| Review dimension | What raises it | What sinks it |
|---|---|---|
| Threat model | A tight, realistic adversary stated up front | Capabilities that quietly grow to make the attack work |
| Novelty | An attack class or guarantee the literature lacked | An increment over a cited paper with no new idea |
| Evidence | End-to-end demonstration against a real target | Lab-only results against a strawman |
| Ethics | Disclosure done, harm minimized, reasoned in the paper | Real-world harm with no disclosure or IRB reasoning |

## Stage-by-stage realism

- Initial reviews: triage by what the meta-reviewer will weigh — threat model and evidence —
  not by reviewer tone.
- Rebuttal: the window is short (8 calendar days in 2027); one crisp answer to the decision-critical
  objection beats an exhaustive point-by-point.
- Decision: the meta-review synthesizes; one unresolved threat-model or ethics objection
  outweighs several resolved clarity complaints.
- Minor revision: treat it as a checklist, not a debate, but not as an acceptance: the paper is
  re-evaluated and can still be rejected (CCS 2027). Address every reviewer comment within the
  cycle and explain how in the separate note. A shepherd oversees minor changes to accepted papers.

## Output format

```text
[Current stage] submitted / R0 triage / reviews / rebuttal / decision / revision / camera-ready
[Decision actors] <reviewers / meta-reviewer / chairs>
[Likely leverage] <threat model / novelty / evidence / ethics>
[Forbidden moves] <identity leak / new unsupported results / ignoring the shepherd>
[Next response move] <one action>
```
