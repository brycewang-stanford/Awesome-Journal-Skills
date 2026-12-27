---
name: pods-workflow
description: Use when planning an ACM PODS project timeline across its multiple submission cycles per year, from venue fit through the EasyChair abstract-then-paper deadlines, the four-day rebuttal phase, the initial notification and two-week revision, PACMMOD-track publication, the arXiv full version, and presentation — with backward-planning offsets for a theory paper and honest handling of cycle choice.
---

# PODS Workflow

Use this as the project-management skill for a PODS submission. Replace every date with the current
official timetable and work backwards from the **abstract** deadline, which precedes the full-paper
deadline by about a week in each cycle. PODS runs **two submission cycles per year**, and each cycle
has a revision submission between the initial and final notifications, so plan for a possible second
pass, not a single accept/reject.

PODS is a symposium whose papers are journal articles in the **PACMMOD PODS track**: it has **no
standing editor-in-chief**. Rotating leadership is the per-edition PODS Program Chair (2026: Ke Yi;
2027: Dan Olteanu; 2028: Sara Cohen, verified 2026-12-27). PACMMOD is open access: the PODS call
states no charge, but authors outside ACM Open should ask about ACM's article processing charge. Chairs rotate yearly — re-check the
organization page rather than carrying a name forward.

## Choosing a cycle

PODS's two-cycle calendar is a planning lever, not just a constraint. As of 2026-12-27 both PODS 2027
cycles are closed (Cycle 2 took papers until 10 Dec 2026), so the live target is **PODS 2028** (Seoul,
June 17-23, 2028): **Cycle 1 abstract May 26, 2027, paper June 2, 2027**; Cycle 2 abstract Dec 1, paper
Dec 8, 2027.

- **Submit when the proof is complete, not when the cycle is nearest.** A rushed, gap-filled proof
  draws a reject that burns the edition; PODS's next cycle is about six months away, so the cost of
  waiting one cycle is far smaller than at a once-a-year venue.
- **A Cycle 1 reject cannot go to Cycle 2** of PODS 2028 unless the notification explicitly invites it,
  so a premature submission costs the whole edition, not one cycle.
- **Count submissions across co-authors.** PODS 2028 allows each author at most 3 papers per cycle and
  5 per edition; the excess is rejected without review.

## Milestones

- **Venue fit:** confirm PODS over SIGMOD/VLDB/ICDE and over ICDT (`pods-topic-selection`).
- **Result lock:** fix the model, the theorem statements, and complete every proof; the appendix is
  incorporated at submission, so proofs cannot be deferred to a later "full version."
- **Abstract:** register the real title, abstract, and authors by the earlier abstract deadline of the
  chosen cycle, and have the conflict-of-interest list ready for submission.
- **Submission:** upload the anonymized `acmsmall` PDF (body + references + appendix) on EasyChair by
  the full-paper deadline.
- **Rebuttal:** use the four-day phase (Jul 26-29, 2027 for Cycle 1) to correct factual misreadings.
- **Initial notification:** Aug 11, 2027 for Cycle 1.
- **Revision (if invited):** implement the requested items; the revised paper is due two weeks later
  (Aug 25), and the final notification follows a week after that (Sep 1).
- **Acceptance:** prepare the PACMMOD camera-ready, post the **full version on arXiv**, register, and
  present at PODS.

## Backward plan from the paper deadline

| Weeks out (heuristic) | Theory-paper milestone |
|---|---|
| 10+ | Model and problem fixed; main theorem statements conjectured |
| 8 | Core proofs complete; lower-bound/upper-bound gap closed or scoped honestly |
| 6 | Full draft in `acmsmall`; every stated theorem has a complete proof in body or appendix |
| 4 | Appendix assembled and incorporated; anonymity sweep on paper and appendix |
| 3 | Internal read by a theory colleague who checks a proof end to end |
| 2 | Tighten definitions, related-work delta, page budget (15 pp excl. refs) |
| 1 | Final proof-read of the hardest proof; COI list prepared |
| 0 | Abstract by its earlier cutoff, then paper + appendix on EasyChair |

These offsets are planning heuristics only — anchor every one to the current Important Dates page,
never to a previous cycle's calendar.

## Failure modes by stage

- **A proof still open at week 6** forces a "sketch in the appendix" that the reviewers will not
  accept — the classic PODS reject in the making. Close the gap or scope the claim.
- **Leaving the appendix to the final week** produces incomplete proofs and identity leaks under
  double-anonymity (a named system, an acknowledgement).
- **Skipping the colleague read** forfeits the one chance to hear "your Lemma 4 is circular" from a
  friend instead of a reviewer.
- **Treating a revision as automatic** and under-budgeting its two weeks turns a winnable revision
  into a reject at the final notification.

## Coordination notes

- Assign one author to own the proof appendix and its anonymity, and another to own the EasyChair
  fields and COI list; shared ownership is how both slip.
- Archive the exact submitted PDF and appendix — the revision round and the arXiv full version must
  correspond to them precisely.

## Output format

```text
[Current stage] idea / proofs / writing / abstract-registered / submitted / revision / accepted
[Chosen cycle] cycle 1 / cycle 2, with the next official deadline (date + source, or unknown)
[Critical path] <three tasks that determine readiness — usually a proof gap and the appendix>
[Risk register] <open proof / page budget / anonymity / revision window / arXiv full version>
[Owner map] <task -> person or role>
```
