---
name: sensys-review-process
description: Use when interpreting SenSys's two-deadline, self-contained review model — what a first-deadline outcome means, that a reject may return at the second deadline only with a substantive revision and Response to Reviewers, how systems reviewers weigh energy and deployment evidence, and how to classify a notification before drafting a response.
---

# SenSys Review Process

SenSys does not run a single annual verdict. It runs **two submission deadlines per cycle, each
a self-contained review round**, and the connective tissue between them is a **resubmission
rule**: a paper rejected at the first deadline may re-enter at the second **only with a substantive
revision and a "Response to Reviewers"** that maps each concern to a specific change. Reading
your notification correctly means knowing which move the process is offering you.

## The outcome space

| Outcome | What it means | Your move |
|---|---|---|
| **Accept** | The paper is in the edition the deadline feeds | `sensys-artifact-evaluation` + `sensys-camera-ready` |
| **Reject** | Not accepted at this deadline | After the first deadline: decide whether to **resubmit with revision** at the second, or route elsewhere. After the second: wait for a later edition's call, or route elsewhere |
| **Resubmit with revision** (first → second deadline of the same cycle) | The path the two-deadline model offers, not an automatic invitation; the call aims it at borderline or mixed reviews | Treat the reviews as the required-changes list; see `sensys-author-response` |

SenSys 2027 has **no major-revision channel**: its call says resubmissions are "treated as new
submissions" and fully re-reviewed, and tells authors not to read first-deadline reviews like
journal major or minor revisions. The published timeline has no rebuttal stage. Papers with a
consensus on rejection hear earlier (July 17 and December 17, 2026) than the full results
(August 31, 2026 and January 28, 2027). Re-check this for each new call.

## What SenSys reviewers weigh

SenSys reviewers are systems people who have built and deployed. They read for:

- **Is it built and measured?** Simulation-only or single-run results draw immediate skepticism.
- **Is the energy real?** Adjectives ("low-power") where a measurement belongs are flagged.
- **Is the ground truth honest?** Accuracy against an unstated or uncalibrated reference is a
  standard objection.
- **Is the baseline fair?** Cross-hardware or untuned comparisons undercut the headline.
- **Does the design understand its space?** Rejected alternatives and named limitations signal
  competence; their absence signals under-evaluation.

Knowing this lets you predict the review themes before they arrive and pre-empt them in the paper
(`sensys-experiments`, `sensys-writing-style`).

## Classifying a notification before you respond

```text
Read every review and sort each point:
  [Blocking]  a claim the reviewer does not believe without new measurement
  [Fixable]   a gap addressable by a bench run or a clearer figure
  [Framing]   a misread you can prevent with rewriting, no new data
  [Wishlist]  a nice-to-have outside the paper's scope

Then decide:
  Accept        → move to camera-ready + artifacts
  Resubmit      → is the blocking set closable by the next deadline given testbed time?
  Route away    → if the blocking set needs a redesign, a different venue may be faster
```

The decision to resubmit is a **calendar-and-testbed** decision as much as a scientific one: a
blocking reviewer objection that requires a new energy-harvesting deployment cannot be answered
in two weeks. `sensys-workflow` holds the backward schedule.

## Confidentiality and conduct

Reviews are confidential; do not circulate them or identify reviewers, and do not attempt to
de-anonymize. Concerns about a review's fairness or a conflict go to the chairs through the
process, not into the response text. The SenSys 2027 CFP describes no appeal
procedure (read 2026-12-28).

## Reviewer continuity across deadlines

A resubmission is fully re-reviewed as a new submission, and the call does not promise the same
reviewers. What carries over is your own Response to Reviewers, which names the original paper
number and each concern. Write it so that a new reviewer can follow it, and treat it as a
**contract** (see `sensys-author-response`), not a debate — every promised change must appear in the
revised paper.

## Output format

```text
[Outcome]  accept / reject / resubmit-with-revision — as the notification states
[Blocking] the points that must be answered with new measurement, listed
[Feasible] can the blocking set close by the next deadline given testbed time? Y/N
[Path]     resubmit here / route elsewhere / proceed to camera-ready
[Open]     any process ambiguity (rebuttal stage this cycle? appeal?) marked 待核实
```
