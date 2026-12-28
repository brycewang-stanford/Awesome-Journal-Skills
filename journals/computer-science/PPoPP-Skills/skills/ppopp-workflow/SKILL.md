---
name: ppopp-workflow
description: Use when planning a PPoPP submission campaign end to end, sequencing the summer paper deadline, the author-response rebuttal window, notification, the post-acceptance artifact-evaluation round, the camera-ready, and the presentation inside the co-located HPCA/CGO/PPoPP/CC week.
---

# PPoPP Workflow

Plan the whole cycle backward from the submission deadline. PPoPP's calendar is entangled with the
co-located **HPCA/CGO/PPoPP/CC** week, so venue and registration are shared, while PPoPP sets its
own paper, artifact, and camera-ready dates. The dates below are the PPoPP 2026/2027 snapshot read
on 2026-12-27 (see `resources/official-source-map.md`); reopen the live Important Dates page first.

## The cycle at a glance

```text
                                      PPoPP 2027 (32nd)      PPoPP 2026 (31st)
Full paper (abstract + PDF), AoE      Aug  3, 2026  past     Sep  1, 2025
Author response (rebuttal window)     Oct 13-15     past     Nov  2-4
Author notification                   Oct 26        past     Nov 10
Artifact submission                   Nov  9        past     Nov 24
Artifact notification                 Dec 14        past     Jan  5, 2026
Final (camera-ready) paper due        Jan 15, 2027  NEXT     Jan  9, 2026
Conference                            Mar 20-24, 2027        Jan 31-Feb 4, 2026
                                      Salt Lake City         Sydney
```

The 2027 call lists **one submission date and no fall round**, although its HotCRP site is named
`ppopp27-summer`. One paragraph of that call still says the response period was October 6–8; its
Important Dates list and the dates page both say **October 13–15**. The next open gate belongs to
PPoPP 2028, whose call was not published on 2026-12-28.

## Backward plan from the deadline

```text
T-0    Submission: 10-page two-column acmart PDF (no appendix) + 100-400 word abstract, double-blind
T-1wk  Freeze the scalability figures; run the double-blind sweep; set PC+ERC conflicts
T-3wk  Final experiments: fill in the core sweep, the strongest baseline, variance bars
T-6wk  Draft complete; run ppopp-writing-style and ppopp-experiments against it
T-3mo  Lock the study design: machines reserved, topology recorded, seeds fixed
```

The unmovable PPoPP-specific risk is **machine time**. Speedup curves, NUMA sweeps, and GPU runs
need reserved, quiescent hardware; a shared cluster the week before the deadline yields noisy,
unrepeatable numbers. Reserve the machine, and record its exact topology, before you need the
final figures.

## The rebuttal window (author response)

- The **author-response period** (PPoPP 2027: 13–15 October 2026) is a fixed three-day window between
  reviews and notification. Treat it as a scheduled deliverable, not a surprise.
- It is short, and the 2027 call states no word limit (read the form); you cannot run a month of new experiments. The experiments that
  answer "does it scale?" and "what about baseline X?" must be **anticipated and pre-run** before
  reviews arrive. See `ppopp-author-response`.

## After notification

- **Accepted for a talk:** proceed to the artifact round and the camera-ready.
- **Automatic poster consideration:** a paper not accepted for a regular presentation is
  **automatically considered for the poster track**, with a **two-page summary in the proceedings** if the poster is accepted
  — a real, citable outcome. Decide in advance whether you would take it.
- **Rejected outright:** reroute via `ppopp-topic-selection` (CGO/PLDI/ASPLOS/SC or a later PPoPP
  round) rather than resubmitting unchanged.

## The artifact round (post-acceptance)

- Artifact submission comes **two weeks after notification** (PPoPP 2027: 9 November 2026, decisions
  14 December 2026). It is **separate from and independent of** the camera-ready.
- For 2027 PPoPP ran its **own** AE committee and HotCRP site (`ppopp27ae.hotcrp.com`); co-located
  CGO ran a separate track. Build the reproducible package now — `ppopp-artifact-evaluation` and
  `ppopp-reproducibility` — not after the camera-ready.

## Camera-ready and presentation

- Camera-ready (**PPoPP 2027: 15 January 2027**) de-anonymizes, completes ACM rights/metadata, and
  fixes the artifact DOI and any earned badges — see `ppopp-camera-ready`.
- Presentation happens inside the co-located week. The 2027 call states no author-registration or
  in-person rule (read 2026-12-28), so read the acceptance email.
  Registration and travel for the HPCA/CGO/PPoPP/CC venue are shared logistics — book early.

## Calibration and reverify

- Confirm the number of submission rounds and every date on the current Important Dates page.
- Confirm the post-acceptance artifact deadline and the exact badge set.
- Do not assume last year's cadence; dates moved within the 2026 and 2027 cycles too.

## Output format

```text
[Cycle target] PPoPP 20XX (edition), submission round, location, co-located family
[Critical path] machine reservation -> experiments -> draft -> double-blind -> submit
[Rebuttal readiness] pre-run experiments for the likely "does it scale / baseline X" asks
[Post-notification] talk / poster (auto-considered) / reroute
[Artifact] AE submission date, badge target; camera-ready separate
```
