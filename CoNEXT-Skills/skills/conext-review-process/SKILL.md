---
name: conext-review-process
description: Use when reasoning about how an ACM CoNEXT submission is evaluated, covering double-anonymous review, multi-round reviewing with early rejects, the Accept / Reject / one-shot "major" revision decision categories, the journal-style revision re-read by the original reviewers where possible, the 12-month resubmission bar after a reject, and how CoNEXT's two-cycle process differs from SIGCOMM, NSDI, and IMC.
---

# CoNEXT Review Process

Model the pipeline before interpreting any single review. CoNEXT's process is **journal-style**:
papers are PACMNET articles, and the **one-shot "major" revision is a first-class decision**, not a
soft rejection. The most consequential mental shift for authors arriving from a plain accept/reject
conference is that a major revision is a genuine revision round re-read, where possible, by the same
reviewers — closer to a journal R&R — and that you get exactly **one** shot at it.

## Process model

- Submission and review run on **HotCRP** with **double-anonymity**: authors and reviewers are
  mutually hidden through reviewing.
- The call describes **"multiple rounds of scrutiny"**: papers with a consensus on rejection receive an
  **early-reject** notification partway through the cycle. The 2025, 2026, and 2027 calls do not state
  a fixed number of rounds, a TPC meeting, or an author rebuttal — do not promise any of them.
- First decisions fall into **Accept**, **Reject**, or a **one-shot major revision**. A major
  revision arrives with a **summary of merits** and a list of **minimum necessary changes**;
  authors get about **two months** to revise, and the revision is re-reviewed "to the extent possible,
  by the same reviewers" for a final accept/reject. Only a select number of papers get this option,
  and the paper stays under review at CoNEXT meanwhile.
- **Rejected papers are barred for 12 months** from the initial submission, at *any* CoNEXT deadline.
- The calls do not mention shepherding or published public reviews (2027 call read 2026-12-28); expect
  neither unless the decision email says so.
- Accepted papers publish in **PACMNET**, scheduled to the closest issue, so final metadata,
  camera-ready compliance, and reproducibility follow-through matter as much as the initial verdict.

## Reading a decision against the categories

| Decision | What it means | Author move |
|---|---|---|
| Accept | Contribution and evidence hold; minor polish only | Camera-ready + (optional) badge; do not reopen scope |
| One-shot major revision | Repairable gaps: a missing measurement, an unfair baseline, an unclear claim | Treat as a one-shot R&R: make or explicitly decline every "minimum necessary change," evidenced |
| Reject | Structural: wrong evaluation platform, no credible baseline, thin contribution | Reframe and reroute (SIGCOMM/NSDI/IMC/SIGMETRICS); the other CoNEXT cycle is closed to it for 12 months |

The strategic reading: write the initial submission so that whatever is weakest is **fixable inside
the revision window** (a measurement you can add, a baseline you can tune) rather than **structural**
(an evaluation platform you cannot rebuild in two months). The process rewards repairable papers, and
because the revision is **one shot**, a half-addressed change list is what turns it into a rejection.

## How CoNEXT differs from its siblings

- **vs. SIGCOMM:** SIGCOMM runs its own calendar and revision rules; its 2027 call also places
  accepted papers in a **PACMNET** issue, so PACMNET alone no longer distinguishes CoNEXT — the **two
  cycles a year** feeding one program do. Never assume the two share a calendar, template, or revision
  mechanics.
- **vs. NSDI:** NSDI runs multiple deadlines with its own revision path too, but on the USENIX side
  with its own proceedings; CoNEXT's revision lands in a **PACMNET issue**. Do not carry NSDI's
  timing or format across.
- **vs. IMC:** IMC is measurement-focused and also runs **two deadlines with a one-shot revision**
  (IMC 2027: 17 November 2026 and 7 April 2027); a CoNEXT measurement paper is judged alongside
  systems and architecture work in the same program.

## Who reads you

Expect a panel of networking TPC members matched to your subarea — systems, measurement,
architecture, wireless. They look for evidence on the **real target platform** (a testbed,
deployment, or trace, not a simulation standing in for hardware), check whether claims outrun the
measurements, ask whether baselines are real and fairly tuned, and often open the artifact. Vague
methodology gets caught in discussion, not skimmed.

## Where author leverage actually exists

```text
[Before submission]  topic tags + cycle choice -> reviewer pool and calendar   (largest lever)
[During review]      no author turn is described in the call; respond only if the PC contacts you
[One-shot revision]  the strongest lever: revised paper + cover letter + change-marked version,
                     re-read where possible by the same reviewers
[After reject]       reroute to a sibling venue; no CoNEXT deadline for 12 months
```

A revision letter moves borderline papers when it corrects a factual misreading or supplies a measurement a
reviewer said was missing; it does not move papers when it argues taste. In a one-shot revision,
**silent omissions** — a listed minimum-necessary change neither made nor explicitly declined with a
reason — are what the second read punishes hardest.

## Reading a review packet

Weight reviews before answering. A review that cites your section numbers, figures, and testbed
setup was read closely and will be read closely again in the revision — its author is your likely
advocate if the response holds. A review that discusses only novelty has left soundness and
reproducibility to the others; answer each reviewer on the axis they raised. The major-revision
change list is the scoring rubric for the second read: treat every item as mandatory unless you can
justify declining it.

## Misreadings to avoid

- **Treating a major revision as a guaranteed accept** — the second read is real and one-shot;
  budget the two-month window like a deadline.
- **Treating the response as a debate** — the reviewers decide on whether the listed requirements
  were met; your text is evidence for an advocate, not a closing argument.
- **Assuming unanimity is required** — a champion with answers to the other reviews can carry a
  paper through discussion.
- **Projecting one cycle onto the other** — the two cycles share a program but re-post their own
  dates; confirm the one you are in.
- **Planning to resubmit a December reject in June** — barred by the 12-month rule.

## Output format

```text
[Process stage] pre-submission / awaiting reviews / one-shot revision / final / accepted
[Cycle] December / June
[Decision category] accept / one-shot major revision / reject, with the criterion driving it
[Criterion map] each review point -> significance | soundness | measurement quality | baselines | clarity | reproducibility
[Leverage plan] the next-stage action that can actually change the outcome
[Forbidden moves] identity leak (incl. in the response letter) / unsupported new claims
```
