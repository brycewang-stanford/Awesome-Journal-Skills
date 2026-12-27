---
name: sigmetrics-topic-selection
description: Use when deciding whether a computer-systems performance project belongs at ACM SIGMETRICS or should be routed to IMC, SIGCOMM/NSDI/OSDI, INFOCOM, a learning venue (NeurIPS/ICML), or a performance journal (Performance Evaluation/TON/QUESTA), and when picking the right SIGMETRICS track (Theory / Measurement & Applied Modeling / Learning / Systems / Operational Systems).
---

# SIGMETRICS Topic Selection

Decide the venue and track before drafting. SIGMETRICS — the ACM flagship for **performance
measurement, modeling, and evaluation of computer systems** — rewards a **rigorous
performance-evaluation contribution**: a stochastic/queueing model with a **proven bound**, a
**principled measurement study**, or a **learning-for-systems** algorithm with guarantees. A
technically strong paper whose real lesson is a *built system* (route to NSDI/OSDI), a *pure network
measurement* (route to IMC), or a *learning-theory result with no systems payoff* (route to
NeurIPS/COLT) usually finds a better-matched audience elsewhere, although the call's Systems,
Measurement, and Learning tracks do not rule such work out.

## The routing question that matters most

The decisive question is rarely "is this about systems performance?" but **"is the contribution an
analyzed/measured performance result, or is it something else with performance numbers attached?"**
SIGMETRICS wants the *why* — a model, a proof, a validated methodology — not only a faster system or
a bigger dataset.

## Sibling-venue routing table

| Signal in your project | Better home | Why |
|---|---|---|
| A model/policy with a **proven performance bound**, or a principled measurement/modeling study | **ACM SIGMETRICS** | Its center: rigorous performance evaluation published in POMACS |
| The contribution is a **built system**; the design/implementation is the point | **NSDI / OSDI / SIGCOMM** | Systems-building venues; the SIGMETRICS **Systems** track takes such work only with modeling and performance analysis ahead of the empirical validation |
| The whole paper is **network measurement** (Internet, CDN, topology, traffic) | **IMC** | The dedicated network-measurement venue; two deadlines a year |
| Networking with a systems/protocol contribution | **SIGCOMM / NSDI / INFOCOM** | Networking-systems scope |
| A **learning-theory** result with no systems performance payoff | **NeurIPS / ICML / COLT** | Learning venues are the natural audience; the SIGMETRICS Learning track does list learning theory and algorithm design, so it stays an option |
| A study too deep for 20 body pages, or wanting a revision handled by the same referees | **Performance Evaluation / TON / QUESTA** | Journals with ordinary revision rounds; check each journal's own length limit |

## Contribution shapes SIGMETRICS rewards

- **Stochastic / queueing / scheduling theory** — a model of a system's performance with a proven
  bound, stability condition, or optimality result, validated numerically (the SOAP lineage).
- **Measurement & applied modeling** — a principled measurement or simulation methodology and the
  characterization it yields about a real system (the Google-Play-study lineage).
- **Learning for systems** — an online-learning/bandit/RL/control algorithm for a systems problem,
  with **regret/convergence/sample-complexity guarantees** (the learning-to-rank lineage).
- **Systems with analysis** — design, implementation, or evaluation of a system where modeling and
  performance analysis precede the empirical validation (the Systems track).
- **Operational systems** — a deployed system in significant real-world use, analyzed with
  principled measurement and metrics (the Operational Systems Track; may name the system/org).

## The rigor and validation tests

Two quick tests sharpen a borderline verdict:

- **Rigor test:** does the contribution carry a *checkable* claim — a theorem, a stated-assumption
  bound, a measurement methodology a skeptic would accept — or only "it is faster on our setup"? If
  the latter, it is a systems-building paper (NSDI/OSDI), not SIGMETRICS.
- **Model-swap / methodology test:** if your paper leans on a learner or a specific system, ask
  whether the *performance-evaluation* lesson survives — a guarantee, a validated model, a general
  methodology. If the only result is a benchmark score, it is an ML or systems paper wearing a
  SIGMETRICS title.

## Picking the track (do this at abstract registration)

- **Theory:** the core is a proof (queueing, scheduling, caching, algorithms, control).
- **Measurement & Applied Modeling:** the core is data from a real system + a methodology/model.
- **Systems:** the core is a system's design, implementation, or practical evaluation, with a modeling or
  performance-analysis contribution. ML-heavy systems papers are steered to Learning.
- **Learning:** the core is the design and analysis of a learning algorithm, or learning tools applied to
  systems.
- **Operational Systems:** the core is a deployed, in-use system; you may reveal its name/org.

Pick **one**; a second only for genuinely interdisciplinary work (e.g. a learning-theoretic result
validated by measurement). The wrong track routes you to the wrong reviewers.

## Cheap reconnaissance before committing

```text
[Scope]    scan the last few POMACS issues (dblp, ACM DL) for your subarea and track
           -> several recent papers = a reviewer pool exists; none = opening or mismatch
[Rigor]    does your headline claim reduce to a theorem, a validated model, or a principled
           measurement? -> if not, reconsider SIGMETRICS vs. a systems venue
[Calendar] check the next rolling deadline (winter 2027: abstract 4 Jan, paper 11 Jan 2027) -> route
           to the nearest honest fit rather than forcing a rushed proof/measurement
```

## Decision procedure

```text
[Audience]  who acts differently if the claim holds? -> systems designers/operators/theorists?
[Claim type] queueing/theory / measurement / learning-with-guarantees / operational
[Rigor gate] is there a checkable performance claim (proof / validated model / methodology)?
[Sibling check] built system -> NSDI/OSDI; pure net-measurement -> IMC; learning-theory-only -> NeurIPS
[Verdict]   SIGMETRICS <track> / sibling venue / performance journal, with a one-line reason
```

Run this before the writing skills; a wrong venue or track decision wastes every later step. When
the verdict is SIGMETRICS, continue with `sigmetrics-workflow` for the deadline choice and
`sigmetrics-writing-style` for the paper shape.
