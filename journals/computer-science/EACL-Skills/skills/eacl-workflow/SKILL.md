---
name: eacl-workflow
description: Use when planning an EACL project timeline through ACL Rolling Review, covering the last eligible ARR cycle, commitment of papers already reviewed in earlier cycles, backward planning, the rebuttal window, the commitment decision to EACL, notification, and camera-ready and paper registration through ACL Anthology publication, plus re-routing since the next chance is another conference.
---

# EACL Workflow

Use this as the project-management skill for an EACL submission. EACL is a conference routed
through ACL Rolling Review: it has no standing editor-in-chief and no article-processing charge.
The rotating leadership is the per-edition General Chair and Program Chairs (EACL 2027: General
Chair Isabelle Augenstein; Program Chairs Malvina Nissim, Roi Reichart, Sara Tonelli — verified
2026-12-27). The Anthology is open access with no publication charge, but a presented paper needs a
conference registration plus a paper presentation fee.
Replace every date below with the current official timetable.

## The last-cycle calendar (EACL 2027 anchor)

EACL 2027 required papers to enter ARR "at latest" by the **August 2026 cycle** — for a new paper
there was **no later fallback**. Papers with reviews and a meta-review from an earlier ARR cycle could
skip that gate and go straight to commitment. As of 2026-12-27 everything through camera-ready is
past; **paper registration is the live deadline**:

| Milestone | EACL 2027 anchor date | Owner |
|---|---|---|
| ARR submission (last eligible cycle) | August 3, 2026 | ARR |
| Author response | September 14-19, 2026 (reviewers not engaged) | Authors |
| Author-reviewer discussion | September 20-24, 2026 | Authors + reviewers |
| Meta-review released | October 8, 2026 | Action editor |
| Commitment to EACL | October 11, 2026 | Authors |
| Notification | November 12, 2026 | EACL |
| Camera-ready | November 26, 2026 | Authors |
| **Paper registration (main conference)** | **January 11, 2027** (unregistered papers are removed) | Authors |
| Early attendee registration; workshop-paper registration | February 8, 2027 | Authors |
| Conference | March 9-14, 2027, Athens | EACL |

All of these deadlines are 11:59 PM anywhere on Earth (UTC-12); confirm on the live pages.

## Backward-planning offsets

```text
Work backwards from the last eligible ARR deadline (D):
  D-8 weeks: freeze scope; lock experiments (eacl-experiments)
  D-6 weeks: first full draft; run the worked-example arc (eacl-writing-style)
  D-4 weeks: related-work freshness sweep (eacl-related-work)
  D-3 weeks: reproducibility + artifact packaging (eacl-reproducibility, eacl-artifact-evaluation)
  D-2 weeks: Limitations + supplementary placement (eacl-supplementary)
  D-1 week:  checklist, anonymization, page count (eacl-submission)
  D-3 days:  smoke-check archive; submit early
```

## Plan the fallback that is not a next cycle

- The usual *ACL "resubmit next cycle" safety net **does not exist** once an EACL edition's last
  eligible cycle closes. Before the deadline, decide the **re-route plan**: if the paper misses or is rejected,
  which sibling venue (ACL, EMNLP, NAACL, AACL) is next, and the ARR reviews travel with it.
- For a paper leaving EACL 2027 now, the ARR venue table (2026-12-27) shows one open route: ACL 2027,
  final ARR cycle **January 4, 2027**, commitment **March 15, 2027** (both 11:59 PM AoE per the
  ACL 2027 call). ACL 2027 also takes reviews from earlier ARR cycles, so an August 2026 paper can
  commit with its existing reviews within 6 months of the meta-review release, or be revised
  and resubmitted under ARR's post-October-2026 rules (see `eacl-submission`) — not both at once.
- This makes the submit-thin-or-wait decision from `eacl-submission` a real fork — resolve it
  early, not on deadline night.

## At each gate

- **Submission:** run `eacl-submission`; there is no second attempt this edition.
- **Rebuttal:** run `eacl-author-response`; fix what fits the window because you cannot defer.
- **Commitment:** run `eacl-review-process`; weigh main vs Findings vs re-route.
- **Camera-ready:** run `eacl-camera-ready`; author list is frozen from commitment.
- **Paper registration:** register the paper and pay its presentation fee before the paper deadline.

## Cadence caution

- EACL does not run every year and its calendar slot moves; do **not** carry the 2027 timing to
  another edition. Confirm the edition exists and reopen its CFP before planning.

## Output format

```text
[Timeline] <backward-planned dates from the last eligible ARR deadline>
[Last-cycle risk] <readiness for the last gate, or an earlier review set ready to commit>
[Rebuttal plan] <what can be fixed in-window>
[Commitment decision] <main / Findings / re-route>
[Re-route fallback] <named sibling venue + ARR-review carry-forward>
[Camera-ready + logistics] <deadlines, registration, presentation>
```
