---
name: recsys-workflow
description: Use when planning an ACM RecSys project timeline from venue fit through abstract, full paper, the anonymous repository, rebuttal, decision, ACM camera-ready, registration, and presentation, with backward-planning offsets for an offline-evaluation recommender paper and per-track date awareness (Main, Reproducibility, Industry, Resource, R&P Notes).
---

# RecSys Workflow

Use this as the project-management skill for a RecSys submission. Replace all dates with the
current official timetable and work backwards from the submission-system cutoffs.

RecSys is a conference, not a journal: it has no standing editor-in-chief. Since ACM's move to
full open access (January 1, 2026), papers whose corresponding author's institution is outside
ACM Open carry an article-processing charge unless a waiver applies: **$500 ACM/SIG member / $750
non-member at the 2027 subsidised rate** (up from $250 / $350 in 2026; checked 2026-12-27). The
rotating leadership is the per-edition General Chairs and Program Chairs (2027 General Chairs:
Christine Bauer, Joeran Beel, Bamshad Mobasher; Program Chairs: Mounia Lalmas, Rodrygo Santos,
Marko Tkalčič — checked 2026-12-27), and the rest of the cost model is registration fees, with
proceedings in the ACM Digital Library. Chairs rotate yearly, so re-check the current committees
page rather than carrying a name forward.

## RecSys 2027 Main Track calendar (23:59 AoE, read 2026-12-27)

| Date | Milestone |
|---|---|
| Mon Mar 1, 2027 | Submission opens (EasyChair) |
| Thu Apr 1, 2027 | Abstract due; complete ordered author list and affiliations frozen for good |
| Thu Apr 8, 2027 | Paper due; one co-author designated as potential reviewer |
| May 13–20, 2027 | Author clarification period (up to 500 characters) |
| Thu Jun 24, 2027 | Notifications |
| Thu Jul 8, 2027 | Camera-ready due; an author registered and the presenter named |
| Thu Jul 15, 2027 | TAPS completion and recorded video due |
| Aug 23–27, 2027 | Conference, Honolulu (main sessions Aug 24–26) |

The same dates apply to long and short papers.

## Per-track dates are not the same

Only the Main Track has a 2027 call. The other tracks' 2027 dates are **not published**; the 2026
cycle ran them on **different** timetables, so do not assume the Main Track dates apply.

| Track (2026, AoE) | Abstract | Paper | Notification | Camera-ready |
|---|---|---|---|---|
| Main (long/short/PPF) | Apr 14 | Apr 21 | Jul 9 | Jul 27 |
| Reproducibility | Apr 28 | May 5 | Jul 9 | Jul 27 |
| Industry | (site Mar 2) | May 21 | Jul 9 | Jul 27 |
| Resource / Dataset | Apr 28 | May 5 | Jul 9 | Jul 27 |
| R&P Notes / Demos | — | Jul 15 | Aug 10 | Aug 17 |

This table is history. RecSys 2027 meets about five weeks earlier than 2026 did, so other tracks'
2027 deadlines may also move earlier; watch the call page.

## Milestones

- Venue fit: confirm the contribution is genuinely a recommendation result (see
  `recsys-topic-selection`).
- Evidence lock: freeze datasets, the split protocol, tuned baselines, seeds, ablations, and the
  anonymous repository contents.
- Abstract deadline: submit the real title and abstract, topic areas, and the **final** ordered
  author list with affiliations; settle authorship before this date, not after acceptance.
- Paper deadline: upload the anonymous PDF with its in-paper anonymous repository link, declare
  PC/SPC conflicts, and designate the co-author reviewer.
- Clarification period: write up to 500 anonymous characters correcting factual errors only.
- Decision: archive reviews, clarification, and the submitted version.
- Acceptance: prepare the ACM camera-ready, rights form, registration, presentation, and the
  public artifact release.

## Backward plan from the paper deadline

| Weeks before Apr 8, 2027 (heuristic) | Offline-evaluation recommender milestone |
|---|---|
| 8+ | Datasets, versions, and split protocol frozen |
| 6 | Baselines tuned under an equal budget; grids logged |
| 4 | Ablations and the off-policy/simulator bridge complete, seeds logged |
| 3 | Full draft in the ACM two-column template |
| 2 | Internal mock review by a reproducibility-minded reader |
| 1 (Apr 1) | Abstract submitted and author list frozen; anonymity sweep; anonymous repository builds on a clean machine |
| 0 (Apr 8) | Full paper, conflicts, and reviewer designation in EasyChair |

These offsets are planning heuristics only — anchor them to the current official timetable.

## Failure modes by stage

- Baselines still on default configs at week 3 forces an unfair-comparison reject in the making.
- Leaving template conversion to the final week surfaces two-column overflow late.
- Skipping the mock review forfeits the only chance to hear "this split leaks the future" from a
  friend instead of a reviewer.
- Building the anonymous repository under deadline pressure is how commit-author leaks ship.

## Coordination notes

- Assign one owner for the tuning-and-seeds protocol and another for the anonymity sweep.
- Archive the exact submitted PDF and repository state, since the clarification must rest on them.
- Settle author order, affiliations, and the designated reviewer in March; the first two cannot be
  repaired after April 1, 2027.

## Output format

```text
[Current stage] idea / experiments / writing / abstract / submission / clarification / accepted
[Track + next deadline] <track> - <date and source, or unknown>
[Critical path] <three tasks that determine readiness>
[Risk register] <baseline tuning / split / anonymity / repository / author-list freeze / presentation>
[Owner map] <task -> person or role>
```
