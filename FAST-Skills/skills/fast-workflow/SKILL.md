---
name: fast-workflow
description: Use when planning a USENIX FAST project timeline from venue fit through choosing a Spring or Fall deadline, double-blind submission, the author-response period, shepherding or a one-shot revision, artifact evaluation, and the open-access camera-ready, with backward-planning offsets tuned to storage evaluation and honest handling of the two-deadline cycle.
---

# FAST Workflow

Use this as the project-management skill for a FAST submission. Replace every date with the current
official timetable and work backwards from the deadline you choose. FAST — the USENIX Conference on
File and Storage Technologies — runs **two deadlines a year**, has an **author-response** period,
and can issue a **one-shot revision** that spans into the next deadline, so plan for a longer arc
than a plain accept/reject conference.

FAST is a USENIX conference: it has **no standing editor-in-chief** and **no article-processing
charge**. Rotating leadership is the per-edition Program Co-Chairs and the program committee, and
the cost is one full-price (non-student) author registration per accepted paper; USENIX membership is
not required, and proceedings are open access. Chairs and the
Artifact Evaluation Committee rotate yearly; re-check the current committee page rather than carrying
a name forward (FAST '28 Program Co-Chairs: Ali R. Butt and Danny Harnik; its PC and AEC were still TBA
on 2026-12-27).

## Choose the deadline, then plan backward

FAST '28 (preliminary call) offers **Spring** (submit 16 Mar 2027, response 17-19 May, notify 3 Jun
2027, final files 27 Jul 2027) and **Fall** (submit 7 Sep 2027, response 15-17 Nov, notify 7 Dec 2027,
final files 25 Jan 2028). Pick by *evidence
readiness* — storage measurements at steady state on real, aged devices take real calendar time —
not by whichever is nearest. As of 2026-12-27 both FAST '27 rounds are decided (accepted Fall papers
owe final files by 26 Jan 2027) and the live target is the **FAST '28 Spring deadline, 16 Mar 2027**.

## Milestones

- **Venue fit:** confirm FAST over OSDI/ATC/EuroSys and that the core lesson is storage
  (`fast-topic-selection`).
- **Evidence lock:** freeze the testbed (devices, firmware, kernel), the workloads/traces, the
  device-state protocol (aging, fill, TRIM), the baselines, and the metrics.
- **Registration:** enter real title, abstract, authors, topics, and conflicts on the *correct*
  Spring/Fall HotCRP instance. There is no separate abstract deadline, but FAST '28 freezes the author
  list at submission and caps each person at 4 submissions.
- **Submission:** upload the anonymized, double-blind PDF and the availability statement.
- **Author response:** during the response window, answer reviewer questions with existing evidence
  or a concrete, feasible plan.
- **Decision:** Accept (always shepherded) / **One-shot Revision** / Reject.
- **Shepherding or one-shot revision (if issued):** make the required changes; a one-shot revision
  may demand *new experiments* and is resubmitted at the next deadline.
- **Acceptance:** prepare the open-access camera-ready, pursue USENIX artifact badges on the AEC's
  own timeline, register (at least one author at the full, non-student rate), and present — in person
  only for FAST '28.

## Backward plan from the submission deadline

| Weeks out (heuristic) | Storage-evaluation milestone |
|---|---|
| 12+ | Testbed fixed: device models/firmware, kernel, mkfs options; workloads/traces chosen |
| 10 | Device-state protocol locked (aging/preconditioning, fill level, TRIM); baselines built and tuned |
| 8 | Measurement runs complete at steady state; device counters (SMART/logs) captured; provenance logged |
| 6 | Analysis done; tail-latency distributions, write-amplification, endurance projections computed |
| 4 | Full draft in the USENIX template; artifact + trace-replay scripts assembled and anonymized |
| 3 | Internal mock review by a storage reader |
| 2 | Caveats hardened, related-work delta sharpened, page limit met |
| 1 | Double-blind sweep on PDF and artifact; availability statement final |
| 0 | Upload to the correct HotCRP instance; author list final |

These offsets are planning heuristics only — anchor every one to the current Important Dates block,
never to a previous cycle's calendar. Note that storage runs (aging a drive, replaying a long trace,
an endurance test) can dominate the schedule; size them explicitly.

## The two-deadline reality and one-shot revision

- **Missing one deadline is not a lost year.** The other FAST deadline is months away — but so is a
  sibling (OSDI/ATC/EuroSys) date; factor that into routing rather than idling.
- **A Spring reject is out for that edition.** It cannot be resubmitted to the same edition's Fall
  deadline.
- **A one-shot revision is a second full deadline, not a formality.** For FAST '28 only Spring papers
  can receive one, resubmitted in the Fall. Its instructions can require
  specific new experiments, the revised paper is re-read, and it can be rejected. Budget the
  revision window like a fresh submission, and note the paper stays *under review at FAST* during it,
  so it cannot go elsewhere in parallel.

## Failure modes by stage

- **Testbed still moving at week 6** forces last-minute measurements nobody audited — the classic
  storage-soundness reject in the making.
- **Reporting fresh-out-of-box instead of steady-state** numbers invites the "did you precondition?"
  objection that can sink an SSD paper.
- **Leaving the anonymized artifact and trace hosting to the final week** is how a device dump,
  hostname, or personal trace URL leaks identity under double-blind.
- **Treating a one-shot revision as an accept** and under-budgeting its experiments turns a winnable
  revision into a reject.

## Coordination notes

- Assign one owner for the testbed/provenance log and another for the double-blind sweep; shared
  ownership is how both slip.
- Archive the exact submitted PDF, artifact, and (later) the response/revision documents — the
  revision round must quote reviews precisely and stay anonymous.

## Output format

```text
[Current stage] idea / evidence / writing / registration / submitted / response / shepherd-or-revision / accepted
[Target deadline] Spring / Fall <date and source, or unknown>
[Critical path] <three tasks that determine readiness — often measurement-time-bound>
[Risk register] <page limit / anonymity / device state / provenance / tail latency / artifact>
[Owner map] <task -> person or role>
```
