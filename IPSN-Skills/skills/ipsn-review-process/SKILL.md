---
name: ipsn-review-process
description: Use when reasoning about how an IPSN-lineage submission is evaluated, covering double-blind review, how reviewers read IP-style and SPOTS-style papers, the successor SenSys two-deadline model without a rebuttal stage, IPSN's best paper and artifact awards, and how this differs from OpenReview venues and CPS-IoT Week neighbors.
---

# IPSN Review Process

Model the pipeline before interpreting any single review. IPSN's process was **double-blind and
conference-style** (not journal-style), ending in accept or reject. IPSN merged into **SenSys**, so the
live mechanics are SenSys's (2027 call, read 2026-12-27): **two deadlines a year, each a self-contained
round, with no rebuttal stage in the timeline and no major-revision round**. A paper rejected at the
first deadline can return at the second only with a substantive revision and a "Response to Reviewers".

## Process model

- Submission and review run on **HotCRP** with **double-blind** anonymity: author identities are
  hidden from reviewers and reviewer identities from authors.
- There is one program committee, not one per track. (IPSN's IP and SPOTS tracks had their own TPC
  co-chairs in 2012-2013 and had left the calls by 2017.) An **IP-style** paper still suits method
  reviewers (estimation, signal processing, learning, localization), and a **SPOTS-style** paper
  platform/systems reviewers (hardware, embedded software, tools, deployment), so the topic choices in
  `ipsn-submission` matter.
- Reviewers weigh: the **soundness** of the information-processing method or platform design; whether
  the **evidence is real** (real sensors, ground truth, measured energy/latency, honest deployment
  numbers); **novelty** against the sensing literature; and **reproducibility / artifact** support.
- **No rebuttal stage** is listed for SenSys 2027. IPSN itself ran a short one by
  invitation in 2018 and 2019 (selected papers, roughly 24 hours); IPSN 2024 only let reviewers ask authors clarifying questions anonymously.
- SenSys 2027 sends consensus rejections early, about six weeks before the full results.
- IPSN papers appeared in **both ACM DL and IEEE Xplore**; the successor publishes regular papers
  in the **ACM** proceedings and demos/posters in the **IEEE** proceedings.

## What reviewers check first, by framing

| Framing | Reviewer's first question | Common reject trigger |
|---|---|---|
| IP | Is the estimator/inference sound, and is the baseline fair? | Simulation-only, or a proxy metric standing in for the real sensing outcome |
| SPOTS | Is the platform/tool reusable, and are the design trade-offs measured? | A one-off build with a datasheet but no measured power/robustness story |
| Either (deployment) | Are the real-world hardships reported honestly? | Yield, synchronization, and energy numbers missing or idealized |

## Reading a decision against the criteria

| Signal in the reviews | What it means | Author move |
|---|---|---|
| "Only simulated / no real hardware" | Evidence-realism doubt (fatal at IPSN) | Add a real-sensor result in the revision; otherwise reroute |
| "Baseline is not a real alternative / untuned" | Soundness doubt | Add or justify a fair baseline; report the comparison |
| "Deployment numbers look idealized" | Honesty/realism doubt | Report yield, sync error, energy as measured, with limits |
| "Artifact would strengthen this" | Reproducibility gap | Commit to (and anonymize) a firmware+dataset artifact |
| "Out of scope" | Framing or venue mismatch | Hard to fix by revising; a `ipsn-topic-selection` lesson for next time |

## How IPSN differs from its neighbors and successor

- **vs. SenSys (pre-merger):** SenSys is the sibling embedded-networked-sensing flagship; IPSN's
  distinctive moves were its early **IP/SPOTS split** and its **information-processing/estimation** flavor.
  Post-merger the two communities share one venue — but an IP-track *style* paper is still judged on
  its estimation/inference soundness.
- **vs. OpenReview ML venues:** IPSN is not open-review, not score-thread public, and not
  leaderboard-driven. Offline accuracy on a clean dataset does not carry a paper here; on-device or
  in-field evidence does.
- **vs. CPS-IoT Week neighbors (RTAS/HSCC/ICCPS):** those reviewers want timing guarantees, control
  theory, or hybrid-systems verification. An IPSN paper is judged on sensing/information-processing
  soundness and real measurement, not worst-case schedulability.

## Where author leverage actually exists

```text
[Before submission]  framing + topic tags -> reviewer pool                (largest lever)
[First-deadline reject] substantive revision + Response to Reviewers (≤4 pages) at the second deadline
[Second-deadline reject] no further round; reroute or wait for the next edition's call
[Rebuttal]           only if the live call adds one
```

The SenSys 2027 call says borderline or mixed first-deadline papers are the realistic resubmissions,
usually with new experiments. Papers with consistently low scores rarely become competitive in time.

## Best Paper and Best Research Artifact judging

IPSN gave a **Best Paper Award** and a **Best Research Artifact Award**. The artifact award is a
distinct incentive: a firmware+dataset package that an evaluator can actually run and reuse is judged
on more than the paper's claims. SenSys has not continued it: the
[2025](https://sensys.acm.org/2025/awards.html) and [2026](https://sensys.acm.org/2026/awards.html)
awards pages list no artifact award and the 2027 calls mention none (read 2026-12-27). The live
target is the three ACM badges (`ipsn-artifact-evaluation`).

## Misreadings to avoid

- **Expecting a journal-style Major Revision** — SenSys treats a resubmission as a new submission and
  re-reviews it fully.
- **Planning on a rebuttal** — none is in the SenSys 2027 timeline. The evidence must be in the paper.
- **Assuming the successor keeps IPSN's mechanics** — it does not; confirm each edition's call.

## Output format

```text
[Process stage] pre-submission / awaiting reviews / rejected at first deadline / decision / accepted
[Framing] IP-style / SPOTS-style + SenSys category
[Criterion map] each review point -> soundness | evidence-realism | novelty | reproducibility | scope-fit
[Leverage plan] the next-stage action that can actually change the outcome
[Forbidden moves] identity leak / unrun experiments promised as done / arguing taste
```
