---
name: icassp-camera-ready
description: Use when preparing an accepted ICASSP paper for IEEE Xplore publication, covering the final 4+1 PDF, embedded fonts and IEEE PDF requirements, the IEEE electronic copyright form, integrating reviewer-requested fixes without changing the accepted claim, registration and in-person presentation, and the difference between the proceedings and OJSP routes.
---

# ICASSP Camera Ready

Use this after acceptance. Reopen the current ICASSP camera-ready instructions, the paper kit,
the copyright-form flow, and the registration and presentation pages before
advising authors. Because ICASSP is single-blind, there is **no de-anonymization step** — the
work is mostly compliance and polishing, not identity restoration.

## Camera-ready audit

- Apply the final format. ICASSP stays at the **4+1** shape for camera-ready in recent cycles;
  confirm the current page rule rather than assuming an extra page appeared.
- Meet the kit's IEEE PDF requirements: all fonts embedded and subset, no security settings, no page
  numbers. The ICASSP 2026 and 2027 pages do not mention PDF eXpress; use it only if the acceptance
  email asks for it.
- Complete the **IEEE electronic copyright form (eCF)**, linked from the confirmation page after the
  final upload (2027: accepted papers only); without it the paper cannot enter Xplore.
- Fold in reviewer and committee fixes **without changing the accepted contribution** beyond
  normal clarification — camera-ready is not a place to add a new claim the reviewers never saw.
- Confirm the title, author list, affiliations, and metadata exactly match what registration and
  Xplore will index.

## What changes from submission to camera-ready

| Element | Submission | Camera-ready |
|---|---|---|
| Author block | Present (single-blind) | Unchanged — verify spelling, order, affiliations |
| Acknowledgements / funding | Funding disclosed when there is any; may sit on page 5 | Finalize |
| Statements | Conflict of interest and ethical standards present | Still present; add AI disclosure if it applies |
| PDF check | Portal staff inspect the file | Fonts embedded again on the final file |
| Copyright | Not yet | IEEE eCF signed and attached |
| Reviewer fixes | n/a | Integrated within the accepted claim |
| Data/code links | May be present | Finalize public, citable links |

## Integrating a reviewer fix (worked example)

A reviewer asked that the operating SNR range be stated in the main text rather than left to a
figure. Camera-ready move: add one sentence to the experimental section naming the range, keep
the figure, and do **not** introduce a new condition or a new number — the accepted result is the
one that was reviewed. If a committee note requested a corrected reference or a clarified
equation, apply exactly that and nothing broader.

## Registration and presentation

- ICASSP requires **in-person presentation by an author**. One author must register at a non-student
  author rate by the author deadline (2027: 10 February), and one registration covers up to four
  papers. Missing the deadline withdraws the paper; a paper nobody presents is not published on IEEE
  Xplore. A proxy presenter needs advance approval from the technical program chairs.
- Prepare both an oral and a poster fallback where the format is not yet fixed, and build slides
  or a poster that a signal-processing audience can read at a glance (one claim, the mechanism,
  the key metric).
- For any audio, image, or video demo, test playback on the venue's hardware and keep a static
  fallback that survives without network or codecs.

## Open-access and publication path

- The standard proceedings paper is published in **IEEE Xplore**, where it is free to read from 30 days
  before the conference to its last day. No paid open-access option for a proceedings paper is
  described on the 2027 pages.
- If the work followed the **OJSP-ICASSP** track instead, publication is open-access in the IEEE
  Open Journal of Signal Processing and the paper is presented but **not** in the proceedings —
  a different copyright and camera-ready flow.
- Release the code, data, and any pretrained artifacts publicly and cite them from the final
  paper; single-blind review means the repository could already carry your name.

## Final checklist

```text
[Camera-ready status] ready / needs fixes / blocked
[Final package] PDF with embedded fonts / IEEE eCF / metadata / public artifacts
[Format] 4+1 confirmed for this cycle
[Reviewer-change map] <concern -> exact final edit within accepted claim>
[Registration] author registered / presentation format / demo fallback
[Publication path] Xplore proceedings / OJSP-ICASSP
```

## Currency note

The 4+1 shape, PDF rules, copyright flow, registration and no-show policy were read on 2026-12-27
from the ICASSP 2027 pages (see `../../resources/official-source-map.md`). Registration pricing,
copyright mechanics, and exact camera-ready dates change every cycle — confirm against the
decision email and the current author kit.
