---
name: icdt-review-process
description: Use when reasoning about how an ICDT (International Conference on Database Theory) submission is evaluated, covering the two-submission-cycle model, the rebuttal window listed for the second cycle, the absence of a revision round, anonymous review since 2024, the cross-cycle resubmission restriction, proof-correctness scrutiny by a database-theory PC, and how ICDT's process differs from PODS and from the co-located EDBT systems track.
---

# ICDT Review Process

Model the pipeline before interpreting any single review. ICDT's process is built around **two
submission cycles per year** with **no revision round**, and the reviewing bar is
**proof correctness**: the referees are database theorists who will check the argument, not just
weigh the idea. The most consequential mental shift for authors arriving from a systems venue is
that a wrong or incomplete proof is not a fixable detail — it is often a reject, because the
contribution *is* the theorem.

## Process model

- Submission and review run on **Microsoft CMT** with **anonymous** review (regular track, since
  2024): the PC does not see author identities.
- Each cycle has an **abstract deadline** then a **paper deadline** about a week later; the PC bids
  and is assigned from the registered abstracts.
- **Each cycle ends with one notification.** The ICDT 2026 and 2027 calls describe no "revise"
  decision. The three-way accept/reject/revise notifications on the shared EDBT/ICDT site are the
  **EDBT** track's.
- **Cycle 2 of ICDT 2027 had a rebuttal window** (3-7 November 2026); none is listed for Cycle 1.
- A paper **rejected in Cycle 1 cannot be submitted to Cycle 2 unless the reviewers explicitly
  request it** — the cycles are not two independent lotteries.
- **Desk rejection** is announced for out-of-scope papers, undeclared or spurious conflicts of
  interest, and integrity issues.
- Accepted papers publish **open access in LIPIcs** (Schloss Dagstuhl), so camera-ready proof
  completeness and metadata matter as much as the verdict.

## Reading a decision against the categories

| Decision | What it means | Author move |
|---|---|---|
| Accept | The theorem holds and the advance is real; polish only | Camera-ready; finalize the full-version proofs; do not reopen scope |
| Reject with an invitation to Cycle 2 | A fixable gap: a case in a proof, a missing bound, an unclear model | Fix each identified point, then submit to Cycle 2 as the reviewers asked |
| Reject | Structural: a broken proof, a known result, a model with no consequence | Do not resubmit to Cycle 2 uninvited; repair deeply or reroute (PODS / a journal) |

The strategic reading: an ICDT referee distinguishes **a gap you can close** (a missing lemma, a
special case) from **a claim that is wrong** (the main theorem fails). Write so that any weakness a
referee finds is of the first kind — an argument you can supply in a rebuttal — not the second.

## How ICDT differs from its siblings

- **vs. PODS:** PODS is the *other* database-theory flagship, but North-American-leaning, co-located
  with **SIGMOD**, and now published in ACM **PACMMOD**. ICDT is the European venue, co-located with
  **EDBT**, and published **open access in LIPIcs**. Both run two cycles a year, but the **PODS 2027
  and 2028 calls list a rebuttal and a revised submission in each cycle, while ICDT lists no
  revision**. The scope overlaps heavily; the calendar, publisher, and revision mechanics do not. Never assume a shared deadline or template.
- **vs. EDBT (the co-located systems track):** EDBT reviews systems and experimental data-management
  work with reproducibility expectations; ICDT reviews theorems. Being in the same building and the
  same week does not mean the same reviewer culture — an ICDT referee wants a proof, not a benchmark.
- **vs. LICS / ICALP / STACS:** these EATCS-adjacent theory venues share ICDT's proof rigor but not
  its data-management framing; ICDT rewards a result whose *consequence for querying, constraints,
  or data* is clear, not theory for its own sake.

## Who reads you

Expect referees from your subarea of database theory — query languages, finite model theory,
complexity of query evaluation, consistent query answering, provenance, or data-integration theory.
They will **read the proofs**, look for the model of computation and the exact complexity class,
check whether upper and lower bounds match, and notice an unstated assumption that makes a theorem
easier than advertised. Vague "it can be shown that" statements are caught, not skimmed.

## Where author leverage actually exists

```text
[Before submission]  precise abstract + subject areas -> the right referees   (largest lever)
[Cycle choice]       submit only when the proof is finished; no revision round will repair it
[Rebuttal window]    where the cycle has one: supply the missing argument, correct misreadings
[After reject]       no uninvited Cycle-2 carry; reroute to PODS or a journal (TODS/LMCS/TheoretiCS)
```

A rebuttal succeeds when it **supplies the specific argument the referees missed**; it fails when it
argues that the gap does not matter or leaves an identified missing case unanswered.

## Misreadings to avoid

- **Expecting a "revise" decision** — ICDT's recent calls have none; EDBT and PODS do.
- **Treating Cycle 2 as a retry lane** — the cross-cycle rule blocks uninvited resubmission of a
  Cycle-1 reject.
- **Assuming every cycle has a rebuttal** — ICDT 2027 lists one for Cycle 2 only, and the ICDT 2026
  call lists none; confirm the current cycle's author-interaction rules.
- **Confusing ICDT with PODS process** — different publisher and calendar, and only PODS revises.

## Output format

```text
[Process stage] pre-submission / awaiting Cycle-N decision / rebuttal / final / accepted
[Decision category] accept / reject (invited to Cycle 2?), with the criterion (correctness | novelty | consequence)
[Referee map] each point -> proof gap | model unclear | known result | bound not tight | scope
[Leverage plan] the next-stage action (which gap to close) that can change the outcome
[Forbidden moves] uninvited Cycle-2 resubmission / identity leak / unproved claim left standing
```
