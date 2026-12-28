---
name: pldi-review-process
description: Use when interpreting PLDI's review pipeline — double-blind HotCRP reviewing by a PL-implementor PC, the February author-response window, March conditional acceptance and revision round, up-to-10% Distinguished Paper selection, and how post-acceptance artifact evaluation and PACMPL publication follow the decision.
---

# PLDI Review Process

Model the pipeline from the 2027 cycle (pldi27.sigplan.org, read 2026-12-27),
then re-anchor every date to the current edition: papers due November 12, 2026;
reviews written over the winter; author response February 16-18, 2027; notification
March 4; revisions of conditionally accepted papers due March 23; final acceptance
April 1; camera-ready April 15; artifact evaluation after acceptance; publication as
PACMPL Issue PLDI; conference in Atlanta June 5-11, 2027. Chairs rotate per edition —
2027 runs under Associate Editor ("Program Chair") Zhendong Su — so process details are
one-cycle facts.

There are **two reviewing rounds**. Round one ends in conditional acceptance of a subset and
rejection of the rest; in round two the same reviewers check whether the requested revision
was made. A revision that does not address their concerns is rejected.

## Who is reading you

The PC is dominated by people who have shipped compilers, runtimes, analyzers,
and verifiers. Practical consequences:

- **Claims are audited mechanically.** A reviewer may re-derive your complexity
  bound, check your semantics against a corner case, or mentally rerun your
  benchmark protocol. Vague spots read as hidden flaws.
- **"Would this survive contact with real programs?"** is the ambient question.
  Toy-language-only evaluations need an explicit argument for why the toy
  captures the hard part.
- **Double-blind is real but statistical**: some reviewers will guess your lab;
  the process still requires the paper not to confirm it.

## Stage-by-stage

| Stage (2027 anchors) | What happens | Your lever |
|---|---|---|
| Nov deadline | Triage: format, page cap, anonymity, scope | Zero summary-rejection triggers (`pldi-submission`) |
| Winter reviewing | Reviews against the stated criteria: accuracy, significance, originality, clarity | Already spent; the paper argues alone |
| Feb 16-18 response | Authors answer factual errors and direct questions | The one paragraph that saves a soundness doubt (`pldi-author-response`) |
| PC discussion | Reviews + response reconciled; champions matter | A response that arms your champion with quotable pointers |
| Mar 4 notification | Conditional accept / reject | Turn the required changes into a checklist the same day |
| Mar 23 revision → Apr 1 | Same reviewers judge the revision; final acceptance or rejection | Deliver every condition precisely, with a change list |
| Post-acceptance | Artifact evaluation, badges, PACMPL production | `pldi-artifact-evaluation`, `pldi-camera-ready` |

Conditional acceptance is stated in both the 2026 and 2027 calls. The specific changes you
owe are in your notification letter, which is the authority.

## Distinguished papers

Up to 10% of accepted papers may be designated Distinguished Papers; PLDI 2025
named 6 of 89 (about 6.7%), and the PLDI 2026 list marks 10 of 106. You cannot apply for it, but the profile is
consistent: a crisp problem, a mechanism others can reuse, an evaluation beyond
reproach, and usually a strong artifact. Aim the paper at that profile and let
the committee do what it does.

## Reading a decision

- **Reject with soundness objections**: fix before anything else; the same PC
  community reviews for POPL and OOPSLA, and a known-broken theorem follows you.
- **Reject on evaluation**: usually the cheapest repair — the SIGPLAN Empirical
  Evaluation checklist (`pldi-reproducibility`) is the reviewers' own rubric.
- **Reject on fit** ("this is a POPL paper", "this is engineering"): a routing
  signal, not a quality verdict; rerun `pldi-topic-selection` honestly.
- **Conditional accept**: the reviewers' required changes and your response commitments are
  now contractual, with a revision due in about three weeks; see
  `pldi-camera-ready`.

## Output format

```text
[Stage] pre-submission / in review / response window / decided
[Review posture] champion? soundness doubts? evaluation objections?
[Response leverage] <which objections are answerable from the submitted PDF>
[Decision reading] accept path / repair-and-resubmit / re-route venue
[Next dates] <from the live cycle pages, with 待核实 flags>
```
