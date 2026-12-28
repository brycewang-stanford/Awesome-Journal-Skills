---
name: emnlp-workflow
description: Use when planning an EMNLP project calendar end to end — choosing the ACL Rolling Review cycle that feeds the conference, backward-planning experiments and annotation to the ARR deadline, scheduling the author response window, deciding commit versus revise-and-resubmit, and mapping camera-ready and presentation logistics for the EMNLP edition you target.
---

# EMNLP Workflow

Use this as the project-management skill for an EMNLP paper. The defining fact: EMNLP has
no direct paper deadline of its own. The clock that matters is the ARR cycle aligned with
the conference, and missing it usually means committing from an *earlier* cycle or waiting
for the next conference. Re-anchor every date below against the live calendar.

## EMNLP 2027: the dates that exist

Checked 2026-12-27 on 2027.emnlp.org:

- **ARR submission deadline: April 5, 2027** (long and short papers).
- **Conference: November 2-7, 2027**, Barceló Maya Riviera.
- Author response, meta-reviews, commitment, notification, camera-ready: all TBA. The call for
  papers is "announced soon", and ARR's own calendar does not list an April cycle yet.

Do not fill the gaps by shifting 2026's dates. Use the 2026 table only for the order and rough
spacing of the steps.

## The 2026 spine (completed cycle, for shape only)

| Date (2026) | Event | Owner |
|---|---|---|
| May 25 | ARR May cycle submission deadline | ARR |
| May 27 | Author registration form (EoD AoE) | ARR |
| Jul 6 | Reviews due from reviewers | ARR |
| Jul 7-13 | Author response + author-reviewer discussion | ARR |
| Jul 30 | Meta-reviews released | ARR |
| Aug 2 | Commitment deadline for EMNLP | Conference |
| Aug 20 | Acceptance notification (Main / Findings / reject) | Conference |
| Aug 30 | Camera-ready | Conference |
| Oct 24-29 | EMNLP 2026, Budapest (hybrid) | Conference |

Parallel option: in 2026 the Industry Track took direct OpenReview submissions until June 16 —
a genuinely different pipeline (see `emnlp-topic-selection` for routing). No 2027 track call is
out; the industry and demo pages reachable under 2027.emnlp.org are leftover 2026 text.

## Backward plan from the ARR deadline

NLP papers die on data and annotation lead times more often than on modeling. Working
back from the ARR deadline (April 5, 2027 for EMNLP 2027, so ten weeks out is late January):

- **10+ weeks out** — task definition frozen; annotation guidelines drafted and piloted;
  if human evaluation is planned, the protocol and pay budget approved now.
- **8 weeks** — datasets licensed and downloaded; contamination check on every
  evaluation set you intend to use with pretrained or API models.
- **6 weeks** — main experimental grid running; baselines reproduced *first*, because a
  baseline you cannot reproduce invalidates the comparison you were about to run.
- **4 weeks** — error analysis begun on real outputs; this is content, not garnish, and
  it cannot be written the night before.
- **4 weeks, in parallel** — service contributor agreed and checked against ARR's qualification
  tool for the paper's track; every co-author has an OpenReview profile with ORCID.
- **2 weeks** — full draft in the ACL template; internal read by someone outside the
  project hunting for unscoped claims.
- **1 week** — Responsible NLP checklist answered against the actual draft; anonymization
  sweep; citation-resolution pass.
- **Deadline week** — freeze, upload; checklist form and service-contributor form filed within
  48 hours of the deadline.

## The commitment decision — the step other venues do not have

Between meta-review (Jul 30) and commitment (Aug 2) sits a real strategic choice with a
72-hour fuse in 2026:

- **Commit** when the meta-review is positive or mixed-positive: SACs read the reviews,
  scores, and your response, and can accept to Main or Findings.
- **Revise and resubmit** to a later ARR cycle when reviews identify repairable gaps —
  the paper returns to the same reviewers where possible, so superficial edits are
  visible. But a later cycle means a later conference: check which venue the next cycle
  feeds before choosing patience.
- **Rework from the ground up** when reviewers rejected the framing, not the execution. It still
  counts as a resubmission: link the old version and, if justified, request new reviewers. Do
  not press "withdraw" after the meta-review; ARR says it is unnecessary, and it blocks later
  commitment or resubmission until the paper is restored.

Draft the commit/revise decision tree *before* meta-reviews are released. Three days, as in
2026, is enough to execute a decision, not to have the argument.

## Coordination structure

```text
Role map for a 4-author EMNLP submission
- Evidence owner: experiment grid, seeds, significance tests, error analysis
- Data owner: licenses, contamination checks, annotation pipeline, agreement stats
- Compliance owner: template, checklist, anonymization, citation resolution
- Response owner: drafts the author response, tracks each reviewer thread
- Service contributor: qualified reviewer/AC for this cycle, on at most 2 submissions
(One person may hold two roles; no role may have zero owners.)
```

Archive the exact submitted PDF and checklist on deadline day — the author response must
quote them precisely, and the camera-ready diff will be audited against them.

## If the aligned ARR deadline slips

Because ARR runs continuously, missing the aligned cycle is a detour, not a year lost —
but the detour has geometry worth knowing in advance:

- The EMNLP 2026 call accepted commitments of papers reviewed in the May cycle **or an earlier
  ARR cycle**. If the EMNLP 2027 call repeats this, a paper reviewed in the January 2027 cycle
  could be committed too. Confirm in the call before relying on it.
- A paper that misses the aligned cycle entirely waits for the **next** cycle, which feeds whatever
  conference it is aligned with — possibly not EMNLP. Check the alignment table on the
  ARR dates page before promising the group "we'll just catch the next one."
- The Industry Track's own direct deadline (June 16 in 2026) is not an overflow valve for main-track
  papers; it reviews against deployment criteria and will bounce a mis-routed research
  paper.

## The week-of-deadline load profile

Plan for the fact that several clocks tick in the same week: the paper PDF (final at the
deadline), then the Responsible NLP checklist form and the service-contributor form (48 hours
later), then complete OpenReview profiles with ORCID for every author (one week later). A
contributor covers at most 2 submissions and reviews up to 5 papers for each, so a
multi-paper group needs several contributors and will owe real reviewing time in the weeks
after the deadline. Put that on the same calendar as the submission, with a named owner.

## Failure modes by phase

- Annotation started at week 6 delivers labels at week 1 with no time to measure
  agreement — the reviewers will ask for kappa you cannot compute.
- Skipping baseline reproduction until late converts "our method wins" into "our method
  wins against a baseline we misconfigured," the most common EMNLP rebuttal disaster.
- Treating the author-response window as vacation: it is the only synchronous contact with
  reviewers in the entire pipeline.
- Forgetting that Findings acceptance may carry no presentation slot (EMNLP 2026 had an optional
  Findings poster session) — decide before
  commitment whether Findings satisfies the project's goals (funding reports, degree
  requirements, visibility) or whether a revise-and-resubmit aims higher.

## Output format

```text
[Current phase] scoping / data / experiments / writing / submitted / response / commitment / accepted
[Next hard deadline] <date + owner (ARR vs conference) + source URL>
[Critical path] <three tasks gating the next deadline>
[Commitment posture] commit / revise-resubmit / undecided — with rationale
[Role gaps] <unowned roles from the role map>
```
