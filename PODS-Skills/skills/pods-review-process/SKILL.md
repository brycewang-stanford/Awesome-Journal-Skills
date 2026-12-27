---
name: pods-review-process
description: Use when reasoning about how an ACM PODS submission is evaluated, covering double-blind review, the two-cycles-per-year calendar, the four-day rebuttal phase, the initial notification, the two-week revision and final notification, PACMMOD-track publication, and how PODS differs from SIGMOD's rounds and ICDT's process.
---

# PODS Review Process

Model the pipeline before interpreting any single review. PODS review is done by **database
theoreticians** who will read your proofs, and the process runs **twice a year** with a
**revision** step: each cycle has an initial notification, a revision submission, and a final
notification. The most consequential mental shift for authors arriving from a plain accept/reject
conference is that a **revision** is a real second read inside the same cycle.

What follows is from the PODS 2026-2028 calls (read 2026-12-27). Those calls name no shepherd, no
minor/major split, and no year-long embargo; those terms belong to SIGMOD's research track or to other
venues. Your notification says what is asked of you.

## Process model

- Submission and review run on **EasyChair** with **double-blind** reviewing: author names and
  institutions are omitted, self-citations are third-person, and a conflict-of-interest list is
  provided at submission.
- Reviewers assess the **correctness
  and completeness of the proofs**, the significance and novelty of the result, the precision of the
  model, and the tightness of the bounds.
- Authors get a **rebuttal phase** of four calendar days (PODS 2028 Cycle 1: Jul 26-29, 2027) before the
  initial notification. The calls state no length limit.
- The **initial notification** (Aug 11, 2027) is followed by a **revision submission** two weeks later
  (Aug 25) and a **final notification** (Sep 1).
- Accepted papers publish in the **PACMMOD PODS track** and are invited for presentation at the PODS
  symposium.

## Reading a decision against the categories

| Decision | What it means | Author move |
|---|---|---|
| Accept | The result and proofs hold | Camera-ready + arXiv full version; do not reopen scope |
| Revision | A closeable gap: a proof step to clarify, an unstated assumption, a missing case | Two weeks: complete every requested item before the final notification |
| Reject | Structural: a wrong proof, an un-closable gap, or out-of-scope for a theory venue | Fix fully and route to a later cycle/ICDT/journal — not to the same edition's second cycle unless the notification invites it |

The strategic reading: design the submission so its weakest point is **repairable in a revision** (a
proof step to clarify, an assumption to state, a case to add) rather than **structural** (a main
theorem that is false or unproven). The revision round rewards papers whose gaps are closeable.

## How PODS differs from its siblings

- **vs. SIGMOD/VLDB/ICDE:** those systems flagships judge measured performance; PODS judges proofs.
  Even co-located with SIGMOD, PODS shares neither the acceptance bar nor the evidence type — a
  benchmark cannot rescue a missing proof here.
- **vs. ICDT:** ICDT is PODS's sister theory venue in the EDBT/ICDT federation with an overlapping
  community; the reviewing cultures are close, but the calendars and proceedings differ. Do not assume
  a shared deadline or template.
- **vs. a once-a-year venue:** PODS has two cycles, but a paper rejected in the first cycle of PODS 2028
  may not enter the second unless the notification explicitly invites it. A premature submission costs
  the edition.

## Who reads you

Expect theory reviewers who check the mathematics. They will read the key proofs, may look in the
appendix for the deferred ones (the call leaves that to the committee's discretion), and catch a circular lemma, an unjustified "it is easy to see," or a lower bound
that does not match the claimed upper bound. Because PODS spans logic, complexity, and algorithms, a
paper is matched to reviewers in its subarea — a hand-waved proof is caught, not skimmed.

## Where author leverage actually exists

```text
[Before submission] topic tags + a precise abstract -> reviewer match           (large lever)
[Rebuttal]          correct factual misreadings and pointer errors in the four-day phase; not a place for new proofs
[Revision]          the strongest lever: close the identified gap, resubmit within the two weeks
[After reject]      no appeal; fix fully, then a later cycle / ICDT / journal (no Cycle 1 -> Cycle 2 without an invitation)
```

The rebuttal moves a paper when it shows a reviewer misread a definition or missed an existing appendix
proof; it does not move a paper by arguing taste or promising a proof you have not written. In a
revision, an unaddressed required item is what turns the second read into a reject.

## Reading a review packet

Weight reviews before answering. A review that engages your theorem statements and points to a specific
proof step read the paper closely and will re-check the revision — that reviewer is your
path to acceptance if the fix holds. A review that only discusses significance has left correctness to
the others; answer each reviewer on the axis they raised (correctness, tightness, novelty, modeling).

## Misreadings to avoid

- **Treating a revision as a guaranteed accept** — the second read is real; complete the
  required items, do not do half.
- **Using the rebuttal to add new proofs** — reviewers cannot verify unwritten mathematics in a few days;
  reserve substantive fixes for the revision.
- **Assuming co-location with SIGMOD means a systems-friendly bar** — PODS judges proofs, full stop.
- **Projecting last cycle's calendar** — cycle count and dates are decided per edition.

## Output format

```text
[Process stage] pre-submission / awaiting reviews / rebuttal / revision / final / accepted
[Decision category] accept / revision / reject, with the criterion driving it
[Criterion map] each review point -> correctness | tightness | significance | modeling | clarity
[Leverage plan] the next-stage action that can actually change the outcome (rebuttal fix / revision item)
[Forbidden moves] identity leak / new unverifiable proof in the rebuttal / ignoring a required revision item
```
