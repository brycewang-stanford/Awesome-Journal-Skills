---
name: siggraph-workflow
description: Use when planning a SIGGRAPH or SIGGRAPH Asia Technical Papers campaign backward from the deadline, covering the two annual cycles, the form-then-paper-then-upload submission, the co-author review commitment, the rebuttal window, the Technical Papers Committee decision, conditional-accept second-stage revision, TOG camera-ready, and the in-person presentation.
---

# SIGGRAPH Workflow

SIGGRAPH runs on **two cycles a year** and a compressed single-round calendar with a journal-grade
tail. Planning backward from the right deadline — and knowing which of the two conferences you are
targeting — is the highest-leverage move. Dates below are the SIGGRAPH 2026 / SIGGRAPH Asia 2026
snapshots plus the full SIGGRAPH 2027 calendar (call re-verified 2026-12-27), from
`resources/official-source-map.md`; reopen the live Important Dates page for your cycle first.

## The two cycles

| Cycle | Deadline (approx.) | Conference | Latest instance |
|---|---|---|---|
| SIGGRAPH (North America) | ~January | Summer | **SIGGRAPH 2027, Anaheim, 8-12 Aug 2027** — form 21 Jan, paper 28 Jan, upload + conflicts + review commitment 29 Jan 2027 (22:00 UTC). Previous: SIGGRAPH 2026, Los Angeles, 19-23 Jul 2026 (met) |
| SIGGRAPH Asia | ~May | December | SIGGRAPH Asia 2026, Kuala Lumpur, 1-4 Dec 2026: form 5 May, paper 12 May, upload 13 May 2026 (23:59 AoE). Next: SIGGRAPH Asia 2027, Tokyo, 30 Nov-3 Dec 2027 (no call as of 2026-12-27) |
| TOG direct | rolling | (none; the 2027 call does not say whether a direct TOG paper can be presented) | ScholarOne, outside the conference cycle — less common |

A rejected paper is typically revised against the reviews and resubmitted to the *next* cycle, so
the two deadlines form a natural half-year rhythm. Pick the cycle whose deadline your results can
credibly meet — a rushed submission to the nearer deadline usually loses to a finished one at the
next.

## Backward plan from the upload deadline

```text
T+1d    Upload deadline: files matching MD5 checksums; every co-author's conflicts, keywords AND
        review commitment confirmed in Linklings (one missing field rejects the paper)
T-0     Paper deadline: PDF (or MD5) + supplemental video + representative image on Linklings
T-1wk   Submission form: title/abstract/topics entered, ALL co-authors locked (earlier hard deadline)
T-2wk   Anonymity-policy embargo starts (2027: 14 Jan): no project page, PR or social posts (arXiv allowed)
T-2wk   Freeze results; render the final results video; clear rights on every frame/figure
T-4wk   Final comparisons + timings on stated hardware; ablations complete
T-8wk   Draft complete in acmart (>=2.21); teaser figure locked; internal reviews
T-12wk+ Method + implementation stable; baselines reproduced; scene set assembled
```

The two immovable graphics-specific costs are the **results video** (allow real production time)
and **faithful baseline comparisons** (allow time to build and run others' code). Neither
compresses well in the last week.

## After submission

```text
Your own duty: accept and finish up to N reviews for N submissions (reviews due 5 Mar 2027)
Reviews released (8 Mar 2027) -> you see the full set
Rebuttal window (8-15 Mar 2027): <=1000 words, text only, anonymous, address factual errors
Decisions (5 Apr 2027): conditional Journal Paper / conditional Conference Paper (<=9 pages) / reject
[If conditional] revised paper 4 May -> second-stage verification -> final version 11 May 2027
Camera-ready: TOG metadata, rights/DOI, final video, permanent code archive
Presentation: at least one author presents in person (deferral requests by 19 Apr 2027)
```

## Milestone checklist

- [ ] Cycle chosen (SIGGRAPH vs SIGGRAPH Asia) and its exact UTC cutoffs confirmed on the live page.
- [ ] Length decision made: at most 9 pages excluding references keeps the Conference outcome open
      (SIGGRAPH 2027 has no track choice) — see `siggraph-submission`.
- [ ] Every co-author agrees to the review commitment before the author list locks.
- [ ] Baselines reproduced and running before the writing freeze.
- [ ] Results video scoped and scheduled as a real production task.
- [ ] Submission form completed (authors locked) before its earlier deadline.
- [ ] Rebuttal plan ready the moment reviews land — see `siggraph-author-response`.
- [ ] Conditional-accept change list tracked to the second-stage review.
- [ ] Camera-ready TOG apparatus and permanent archive prepared — see `siggraph-camera-ready`.
- [ ] Presenter and travel confirmed for in-person presentation.

## Reverify each cycle

- Both conferences' exact dates and UTC cutoffs, and whether the year runs the usual two editions.
- The rebuttal window and length, the acmart revision, and the page rule or track model (SIGGRAPH Asia
  2026 was still dual-track with 7 pages; the 2027 Asia call is not out).
- The anonymity policy and its embargo window (2027: double-blind, embargo from two weeks before the deadline).

## Output format

```text
[Target cycle] SIGGRAPH 20XX (Jan) / SIGGRAPH Asia 20XX (May) / TOG-direct
[Countdown] weeks to form deadline / upload deadline
[Critical path] video production + baseline comparisons on track? yes/no
[Post-submission] rebuttal plan / conditional-accept list / camera-ready readiness
[Blockers] <ordered, dated to the UTC cutoff>
```
