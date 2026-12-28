---
name: infocom-review-process
description: Use when reasoning about how an IEEE INFOCOM submission is evaluated, covering the large-scale double-blind pipeline, automated paper-reviewer assignment, the TPC and early-reject phase, the (traditional) absence of an author rebuttal, TPC discussion, and how INFOCOM's process differs from SIGCOMM and NSDI.
---

# INFOCOM Review Process

Model the pipeline before interpreting any single review. INFOCOM's process is **large-scale and
TPC-driven**: well over a thousand submissions are matched to a broad Technical Program Committee by an
**automated assignment system**, screened through an **early-reject** phase, and decided in TPC
discussion. The fact that should shape the draft most is that
INFOCOM has **traditionally offered no author rebuttal** — the submitted PDF must defend itself,
because you likely never get a turn to reply.

## Process model

- Submission and review run on **EDAS** with **double-blind** anonymity: identities are hidden from
  reviewers throughout.
- **Automated review assignment** matches each manuscript to TPC members by comparing the paper's
  content to reviewers' representative publications. The guidelines describe matching on
  the submitted manuscript, not on topic tags, so make the title, abstract, and introduction state the
  subarea plainly; choose accurate EDAS topics too.
- **Early-reject phase.** INFOCOM 2027 posts an **early-reject notification (9 Oct 2026)** weeks
  before the final acceptance notification (8 Dec 2026). The 2027 pages do not publish the
  criteria; expect uniformly weak initial scores to end here without the full discussion. Papers that
  break the double-blind or length rules are rejected without review.
- **TPC discussion and final decision** (INFOCOM 2026: 8 Dec 2025). Surviving papers are debated by
  the assigned TPC members, often with an area/vice chair moderating, and accepted or rejected.
- Accepted papers publish in the **IEEE INFOCOM Proceedings and IEEE Xplore**.

## Reading a decision against the categories

| Decision | What it means | Author move |
|---|---|---|
| Early reject | Screened out before full discussion; criteria are not published, so check for uniformly low scores, poor scope fit, or a compliance problem | Do not appeal; diagnose honestly and reroute or substantially rework |
| Reject (final) | Survived the screen but lost in discussion: a real weakness the reviewers agreed on | Reframe or reroute (SIGCOMM/NSDI/ICNP or a journal); fix the named weakness before resubmitting |
| Accept | Contribution and evidence hold | Camera-ready + IEEE Xplore production; register an author |

Because there is usually no rebuttal, the strategic reading runs **before** submission: anticipate
the reviewer's first objection (an untuned baseline, an unstated assumption, a proof gap) and close
it in the PDF, since you will not get to close it in a reply.

## How INFOCOM differs from its siblings

- **vs. SIGCOMM / NSDI:** those are smaller ACM/USENIX venues with a systems-building,
  artifact-heavy culture and a **revision path** (NSDI '27: one-shot revision). Do not assume they offer a
  rebuttal: the SIGCOMM 2027 call rules out an author response period. INFOCOM is **large**, IEEE, double-blind on EDAS,
  with **automated assignment**, an **early-reject** screen, and (traditionally) **no rebuttal** —
  and it welcomes analytical/optimization contributions that SIGCOMM often routes elsewhere.
- **vs. ICNP:** ICNP is a smaller IEEE protocols venue; INFOCOM's breadth and scale are its
  identity. Do not assume a shared reviewer pool or timeline.
- **vs. IEEE ToN (formerly IEEE/ACM ToN) or JSAC:** the journals have longer limits (ToN: typically
  up to 16 two-column pages; JSAC: 13) and a revise-and-resubmit cycle; INFOCOM is a single-shot conference decision with a hard nine-page budget. A study too long or too
  incremental for INFOCOM's page limit may belong in the journal.

## Who reads you

Expect a handful of TPC reviewers drawn by the assignment system from your declared subarea. In a
broad venue they may span pure theory to pure systems, so a paper must be legible to both: an
optimization result needs an intuition and a plausible deployment story; a systems result needs its
assumptions and a fair comparison. Vague method descriptions and unfair baselines are the classic
INFOCOM rejects — reviewers in a crowded pool reward papers that are easy to check and hard to
dismiss.

## Where author leverage actually exists

```text
[Before submission]  manuscript text, title, abstract -> reviewers via automated assignment  (largest lever)
[In the PDF]         pre-empt the obvious objection; the paper is your only argument
[Early-reject stage] no appeal; treat the cut as signal, not noise
[After reject]       no rebuttal existed to blame; fix the named weakness, reroute or resubmit next cycle
[If a cycle adds a response window]  answer only the decision-critical, verifiable points
```

Since the traditional process gives no reply turn, the highest-leverage move is **defensive
writing**: the threats to a claim, the assumption behind a theorem, and the fairness of a baseline
must all be visible in the submitted pages.

## Misreadings to avoid

- **Expecting a rebuttal.** Do not hold back an answer "for the response" — there usually is none
  (none is stated on the INFOCOM 2027 pages; verify the current cycle).
- **Treating early-reject as a fluke.** It is a deliberate screen; a uniform low score means the
  paper did not read as INFOCOM-ready.
- **Hiding the subarea.** The assignment system analyzes the manuscript itself; vague framing sends it
  to the wrong readers.
- **Assuming SIGCOMM norms.** Artifact-heavy, shepherded-revision expectations do not transfer.

## Output format

```text
[Process stage] pre-submission / under review / early-reject / final decision / accepted
[Decision category] early-reject / reject / accept, with the criterion driving it
[Assignment risk] do the abstract, framing, and topics route to the right subarea? yes/no
[Defensive-writing gaps] <objections to pre-empt in the PDF, since no rebuttal>
[If response window exists] <the decision-critical points to answer>
```
