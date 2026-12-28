---
name: hri-workflow
description: Use when planning an ACM/IEEE HRI campaign backward from the full-paper deadline through the abstract-then-paper two-step, the rebuttal, the program-committee meeting, camera-ready, and the March conference, coordinating the parallel Short Contributions, alt.HRI, Late-Breaking Reports, video, and Student Design deadlines.
---

# HRI Workflow

HRI runs an **annual** cycle that lands the conference in **March**, with the full-paper deadline the
previous **early fall**. The trap is that the study — a human-subjects study of an embodied robot —
takes far longer than the writing, and IRB approval plus participant recruiting cannot be
compressed in the final weeks. Plan backward from the deadline and start the study early. Dates
below are the **HRI 2027** cycle (see `resources/official-source-map.md`), whose full-paper deadline has
passed. The next target is **HRI 2028** (Sapporo, Japan, March 13-17, 2028); its call is not published
as of 2026-12-27, so do not project these dates.

## The cycle, backward from the deadline

- **Abstract deadline (HRI 2027: September 11, 2026, AoE)** — mandatory for *every* full paper, a
  week before the paper. Title, abstract, and authors must be complete; the track is confirmed by the
  paper deadline. No abstract → no paper slot.
- **Full-paper deadline (HRI 2027: September 18, 2026, AoE)** — the anonymized 8-page PDF plus any
  supplement and video, via **PCS**.
- **Reviews + rebuttal (HRI 2027: reviews October 28, rebuttal November 3, 2026, AoE)** — you receive
  three external reviews and a 1AC meta-review and write one rebuttal of up to 5000 characters. See
  `hri-author-response`.
- **Discussion + PC meeting (November)** — reviewers discuss online; a 2AC joins; the program committee
  meets and makes decisions.
- **Decisions (HRI 2027: November 30, 2026)**.
- **Camera-ready (HRI 2027: December 18, 2026)** — de-anonymize, complete ACM+IEEE metadata, finalize
  the video. See `hri-camera-ready`.
- **Conference (HRI 2027: March 8-12, 2027, Santa Clara)** — at least one author registers (by February
  8, 2027) and presents.

Everything after the deadline is short and fixed; only the **pre-deadline study window** is yours to
manage — so protect it.

## Backward planning that actually matters

Count backward from the **paper deadline**, not the abstract:

| Work item | Start before deadline | Why it cannot be compressed |
| --- | --- | --- |
| IRB/ethics approval | 8-12+ weeks | Review boards have their own queues; no data collection without it |
| Study design + pilot | 8-10 weeks | A design flaw found after data collection is unfixable |
| Participant recruiting + running | 4-8 weeks | Recruiting real people to interact with a robot is slow; robots break |
| Analysis + effect sizes | 2-3 weeks | Pre-registered analysis, not p-hunting after the fact |
| Writing + video editing | 3-4 weeks | The video is a real artifact, not an afterthought |
| Anonymization sweep | final week | On the *final* PDF, data, and video — see `hri-submission` |

If IRB and recruiting will not finish in time, the honest move is **Late-Breaking Reports** this
cycle and a full paper next — not a rushed study.

## Parallel tracks and their own deadlines

HRI is a multi-track conference; the full paper is one lane. For the 2027 cycle:

- **Short Contributions (October 1, 2026)** — 4 pages on a dataset, code, or a replication study;
  reviewed like full papers.
- **alt.HRI (October 1, 2026)** — bold/unconventional full-length work or pictorials; separate call.
- **Late-Breaking Reports (December 8, 2026)** — 2-4 pages, early-stage; a good newcomer entry and a home
  for a study that is not yet full-paper-complete.
- **Videos & Demos (November 20, 2026)** — a live demo or video of an interactive system.
- **Student Design Competition (November 20, 2026)** — themed design challenge; at least one author
  registers.
- **Workshops & Tutorials + HRI Pioneers** — proposals and applications run on their own earlier
  timelines (2027: October 5 and October 18, 2026); Pioneers is a doctoral-consortium-style workshop held the first day.

Decide up front which lanes you are entering; a study can seed both a full paper (this cycle or
next) and a demo/video.

## Decision branches after notification

- **Accept** → `hri-camera-ready`; finalize video and ACM+IEEE metadata; register a presenter.
- **Accept with shepherding / conditional** (if the edition uses it) → make the required changes and
  clear them before camera-ready. [HRI 2025](https://humanrobotinteraction.org/2025/full-papers/) first accepted 16 of its 100
  papers conditionally; the HRI 2027 pages do not mention it (read 2026-12-27).
- **Reject** → re-route with `hri-topic-selection` (RO-MAN, THRI, next HRI, or CHI), reuse the study,
  and mine the reviews for the resubmission. HRI has no in-cycle major-revision round — a reject is
  a reject for that edition, unless the committee nominates it for the **THRI Revision Option** (opt in
  on the submission form).

## Reverify each cycle

- The exact dates, and whether the abstract-then-paper two-step and its one-week gap persist.
- Whether the edition uses shepherding/conditional acceptance.
- The short-track deadlines (they move independently of the full-paper date and differed from 2026).
- The camera-ready date and the publisher's instructions.

## Output format

```text
[Target edition] HRI <year> (<city>) — full-paper deadline <date>
[Abstract locked] title/authors/track by the earlier abstract deadline? yes/no
[Study readiness] IRB approved? data collected? analysis pre-registered?
[Critical path] <item blocking the deadline> — start-by date
[Parallel lanes] Short Contributions / alt.HRI / LBR / video / Student Design — in or out
[Post-decision] camera-ready date · presenter registered · reroute plan if rejected
```
