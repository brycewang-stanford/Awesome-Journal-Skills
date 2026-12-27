---
name: wacv-workflow
description: Use when planning a WACV campaign calendar across the two-round model, from track and round choice through the Round 1 submission and its Accept/Revise-and-Resubmit/Reject decision, into the revision with its one-page rebuttal, the final decision, camera-ready, and the winter conference — with the branch points that a single-deadline plan misses.
---

# WACV Workflow

Use this to run a WACV campaign end to end. The defining feature is that WACV has **two
rounds with a revision path between them**, so the calendar is a branching tree, not a
single deadline. Dates below are the WACV 2027 timetable read on 2026-12-27; that cycle is now
closed, and no WACV 2028 dates exist yet. Use the structure for planning, not the dates.

## The branching calendar

```text
Track + round decision  ──► R1 enrollment Jun 19 ─► paper Jun 26 ─► supplement Jun 28, 2026
                              │
                              └─ R1 reviews + decision together (Aug 7)
                                   ├─ Accept  ──────────────► camera-ready
                                   ├─ Reject  ──────────────► re-target (not allowed back as a new R2 paper)
                                   └─ Revise & Resubmit ─► revised paper + one-page rebuttal
                                                                │
                                        Aug 28 deadline ◄─ new R2 papers also enter here
                                                           (enrolled Aug 21; supplement Aug 30)
                                                                │
                                        R2 reviews (due Sep 25) ─ (no further response)
                                                                │
                                        Final decision (Oct 9) ─► Accept / Reject
                                                                │
                                        camera-ready (Nov 2) ─► conference, Orlando area (Jan 4-8, 2027)
```

## Phase-by-phase

| Phase | Do this | Skill |
|---|---|---|
| Scope | Decide WACV vs sibling, which of the three tracks, and R1 vs R2 | `wacv-topic-selection` |
| Draft | Write the first page for the chosen track and the two-round reviewer | `wacv-writing-style` |
| Evidence | Build matched-baseline, constraint-aware experiments with uncertainty | `wacv-experiments`, `wacv-reproducibility` |
| Submit R1 | Audit anonymity, profiles, page cap, track field | `wacv-submission`, `wacv-supplementary` |
| R1 decision | Read reviews and decision together; choose revise, withdraw or re-target | `wacv-review-process` |
| R&R lap | Execute the revision as a spec; write the one-page rebuttal, AC-first; sync the artifact | `wacv-author-response`, `wacv-artifact-evaluation` |
| Camera-ready | De-anonymize, finalize for CVF open access + IEEE Xplore | `wacv-camera-ready` |
| Present | Prepare the winter conference talk/poster | `wacv-camera-ready` |

## Branch points a single-deadline plan misses

- **Round choice is a scheduling decision, not just a deadline.** A borderline paper
  belongs in Round 1 (the Revise-and-Resubmit net); a polished one can go to Round 2.
  Deciding this late forfeits the safety net.
- **The Revise-and-Resubmit lap is the main event, not a detour.** Most WACV papers pass
  through it; budget real engineering time for the revision between the R1 decision and the
  R2 deadline (three weeks in 2026), because nothing after it can compensate for a rushed
  revision.
- **Two OpenReview groups.** Round 1 and Round 2 are distinct groups; do not assume a single
  submission carries over automatically — the 2027 Dates page said resubmitted Round 1 papers
  must be registered again by August 21.

## A worked mini-plan (borderline applications paper)

```text
T-3 wk: freeze track = Applications; target Round 1 for the R&R net
T-2 wk: matched-budget baselines re-run; uncertainty over seeds/sessions locked
T-1 wk: anonymity + profile + page-cap audit (wacv-submission)
  R1 deadline: submit
  R1 = Revise & Resubmit: turn the three reviews into a change list; execute; write the page
  R2 deadline: resubmit revised paper + one-page rebuttal
  R2 = Accept: camera-ready; register by the deadline; prep winter poster
```

## Reverify each cycle

- Both round deadlines, the review/decision dates, and the registration deadline.
- Whether the two-round model and the three R1 outcomes still hold.
- The camera-ready deadline and the winter conference dates/location (nothing published for
  WACV 2028 as of 2026-12-27).

## Output format

```text
[Current phase] scope / draft / R1 submit / R1 reviews / R&R / R2 / camera-ready / present
[Round + track] R1|R2 · Applications|Algorithms|Evaluations & Datasets
[Next hard date] <deadline> — <what it gates>
[Branch risk] <the decision that, if made late, forfeits the R&R net>
[Next skill] <which WACV skill to open now>
```
