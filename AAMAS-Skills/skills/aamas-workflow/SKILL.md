---
name: aamas-workflow
description: Use when planning an AAMAS project timeline from venue fit through abstract, reciprocal-reviewer nomination, paper upload, supplementary material, the double-blind rebuttal, decision, IFAAMAS camera-ready, registration, and presentation, with track-specific deadlines and backward-planning offsets for a game-theory-plus-experiments paper.
---

# AAMAS Workflow

Use this as the project-management skill for an AAMAS submission. Replace every date with the
current official timetable and work backward from the OpenReview cutoffs.

AAMAS is a conference owned by IFAAMAS, not a journal: it has no editor-in-chief and no
article-processing charge. Each edition is run by rotating General and Program Chairs, the cost
model is registration, and accepted papers are published open-access by IFAAMAS. Re-check the
current CFP and organization page rather than carrying names or dates forward. AAMAS 2027
(Hanoi, 3-7 May 2027) ran on abstract 1 October 2026, paper 8 October 2026, rebuttal 20-24
November, notification 21 December, camera-ready 25 January 2027; those dates do not carry over to
AAMAS 2028, which had no call as of 2026-12-27.

## Milestones

- Venue fit: confirm that agents are the research object, settle whether the claim is multiagent or
  single-agent, choose the area of interest, and choose the track
  (main, AAAI, JAAMAS, Blue Sky, Demo, Competitions).
- Evidence lock: freeze the game, agent objectives, theorems, opponent sets, experiments, and
  supplement contents.
- Abstract deadline: submit the short plain-text abstract, authors, keywords, and the reciprocal
  reviewer or exemption (one week before the paper in 2027; every author needs an OpenReview
  account two weeks earlier). These fields cannot change in substance afterwards.
- Paper deadline: upload the double-blind PDF and OpenReview fields.
- Supplement deadline: upload the anonymized zip within the size cap (same deadline as the paper in
  2027).
- Rebuttal window: respond to preliminary reviews with anonymous, evidence-anchored text; avoid new
  results (house advice; the 2027 pages state no such rule).
- Decision: Proceedings, Findings, or reject (2027). Archive reviews, rebuttal, and the submitted
  version; in 2026 accepted papers' reviews became public.
- Acceptance: prepare the IFAAMAS camera-ready, register, plan the in-person presentation, and
  release the public artifact.

## Backward plan from the paper deadline

| Weeks out (heuristic) | Game-theory-plus-experiments milestone |
|---|---|
| 8+ | Game defined, solution concept fixed, theorems proved |
| 6 | Self-play and opponent sets designed against each claim |
| 4 | Population runs complete, seeds logged |
| 3 | Full draft in AAMAS two-column format |
| 2 | Internal mock review by a game-theory-minded reader |
| 1 | Anonymity sweep, supplement assembly, deviation-test check |
| 0 | Abstract then paper on OpenReview; supplement by its own cutoff |

These offsets are planning heuristics only - anchor each to the current official timetable, and
remember the AAAI, JAAMAS, and Blue Sky tracks have *different* deadlines.

## Failure modes by stage

- Theory or the game still moving at week 3 forces last-minute definition edits nobody has
  re-verified - the classic AAMAS correctness reject in the making.
- Leaving format conversion to the final week surfaces two-column overflow of game figures late.
- Skipping the mock review forfeits the only chance to hear "this multiagent claim is really single-agent" from a
  friend instead of a reviewer.
- Building the supplement under deadline pressure is how anonymity leaks and missing opponent
  sets ship.

## Coordination notes

- Assign one named owner for the anonymity sweep and another for the opponent/seed logging;
  shared ownership is how both slip.
- Archive the exact submitted PDF, supplement, and any deviation-test harness, since rebuttal
  replies must quote them precisely and the record may become public.

## Output format

```text
[Current stage] idea / experiments / writing / abstract / submission / supplement / rebuttal / accepted
[Track + next deadline] <track and date/source, or unknown>
[Critical path] <three tasks that determine readiness>
[Risk register] <page / anonymity / interaction evidence / supplement / presentation>
[Owner map] <task -> person or role>
```
