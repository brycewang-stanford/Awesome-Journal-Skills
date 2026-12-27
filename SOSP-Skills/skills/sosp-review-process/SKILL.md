---
name: sosp-review-process
description: Use when reasoning about how a SOSP submission is evaluated — double-blind HotCRP reviewing, PC-chair-audited conflicts, the pre-PC-meeting author response, the PC meeting where final decisions are made, notification, and shepherded acceptance outcomes.
---

# SOSP Review Process

Use this to model what happens to a SOSP paper between the April upload and the July
decision, and to time author-side actions to the phases that actually move outcomes.
Anchors below are from the 2026-cycle CFP and the `sosp26.hotcrp.com` schedule
(re-checked 2026-12-27): submission April 2026, author response June 22-24, 2026, ahead of
the PC meeting, notification **July 3, 2026**.

## The pipeline

| Phase | Who acts | What authors can do |
|---|---|---|
| Conflict screening (from abstract registration) | PC chairs audit declared conflicts, add or **remove** entries | Declare defensibly; chairs treat strategic conflicts as misconduct-adjacent |
| Early reviewing (typical practice, not stated in the CFP) | A subset of the PC reads every paper | Nothing — the paper speaks alone |
| Later-round reviewing (typical practice, not stated in the CFP) | Papers still alive draw additional reviews | Nothing; the SOSP 2026 pages do not describe rounds or review counts (待核实 per cycle) |
| Author response | Authors correct factual errors, answer posed questions | The one sanctioned intervention (see `sosp-author-response`) |
| PC meeting | Final consideration of the papers at a program committee meeting | Nothing — but the response was written for this room |
| Decision + shepherd assignment | Chairs notify July 3; accepted papers get a shepherding PC member | Camera-ready planning begins (see `sosp-camera-ready`) |

Two structural facts do most of the explanatory work. First, plan as if
reviewing were **staged**, as is common at systems venues (the SOSP CFP does not say): a
paper that reads as unsound in a first pass may never reach the reviewers most
likely to appreciate a subtle contribution, so the opening pages must survive a
skeptical fast read (see `sosp-writing-style`). Second, decisions are made **in a
meeting**, not by score averaging: one convinced advocate who can defend the paper
against live objections beats four mildly positive scores.

## Reading SOSP reviews

Systems reviews concentrate their weight in predictable places:

- **Soundness attacks** ("the evaluation doesn't isolate the claimed mechanism",
  "this workload can't show the tail behavior claimed") are the score-drivers.
  Address these first in any response.
- **Positioning complaints** ("how is this different from X at OSDI two years ago")
  signal a related-work gap the meeting will replay (see `sosp-related-work`).
- **Taste judgments** ("incremental", "not SOSP-worthy") rarely change through
  argument; they change when an advocate reframes the paper's principle at the
  meeting — which your response can quietly arm with one crisp sentence.

```text
Post-review triage sheet (fill before drafting anything)

For each review R1..Rn:
  overall lean:        champion / positive / neutral / negative / kill
  score-driving issue: <one sentence>
  type:                factual error | missed content | posed question | judgment
  response-eligible?:  yes (types 1-3) / no (type 4)
Meeting risk:          <the objection an advocate could not answer alone>
```

## Confidentiality and integrity edges

- Reviews and PC discussion are confidential; reviewers are anonymous forever, and
  guessing at reviewer identity in the response reads badly (reviews are anonymous
  in both directions).
- Double-blind binds the submission itself. The CFP explicitly permits prior or concurrent
  arXiv posting, technical reports, talks and social media, but then the submission must
  use a different, anonymized system name.
- HotCRP is the channel of record. Deadline-adjacent questions go to the PC chairs
  through it, not to PC members you happen to know — that is a conflict violation
  in a culture that audits conflicts.

## Calibrating expectations

SOSP is a low-acceptance venue where most submissions are competent; rejections
routinely carry reviews that would be accepts elsewhere. The
SOSP 2026 site lists its accepted papers but states no submission count or acceptance rate
(待核实; try the proceedings front matter).
Practical consequences of the meeting-centric model:

1. A rejected paper with one strong champion review is often a revise-and-retarget
   candidate for the next systems deadline, not a redesign candidate.
2. Reviews written for the meeting compress; a terse negative review may encode a
   long live discussion. Mine every sentence — each one survived an argument.
3. Because SOSP and its sibling OSDI both now run annually, the cost of a rejection
   is measured in months, not years (see `sosp-workflow` for the retargeting map).

## Output format

```text
[Phase] where the paper sits in the pipeline now
[Review map] per-review lean + score-driving issue + response eligibility
[Meeting risk] the one live objection to defuse
[Action] respond / wait / prepare retarget
[Integrity check] anonymity holds? all contact via HotCRP?
```
