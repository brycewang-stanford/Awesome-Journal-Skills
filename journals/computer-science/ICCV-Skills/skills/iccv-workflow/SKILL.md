---
name: iccv-workflow
description: Use when project-managing an ICCV campaign across the odd-year cycle, covering the autumn fork between CVPR and ICCV, the early-March enrollment, paper and supplement deadlines, the May rebuttal window, June decisions, the October conference with international travel and visa lead times, and the ECCV/CVPR fallback ladder if the paper misses.
---

# ICCV Workflow

An ICCV campaign runs on a spring-deadline, autumn-conference rhythm that only
exists in odd years. The **ICCV 2027** chain is published (Call for Papers and Dates page,
checked 2026-12-27; all dates Anywhere on Earth):

```text
Mar 4, 2027      paper enrollment deadline        (fixed, no extension)
Mar 11, 2027     paper submission deadline        (fixed, no extension)
Mar 18, 2027     supplementary materials deadline
May 5, 2027      reviews released; rebuttal opens
May 5-12, 2027   rebuttal period
Jun 9, 2027      final decisions
Jul 9, 2027      camera-ready deadline
Oct 3-7, 2027    Hong Kong (workshops/tutorials Oct 3-4, main conference Oct 5-7)
```

The ICCV 2027 Author Guidelines were still "not yet available" on that date, so page limit,
template and rebuttal format are known only for ICCV 2025. For comparison, 2025 ran:
registration March 3, paper **and** supplement March 7 (11:59pm HST), reviews May 9, rebuttal
due May 16, decisions June 25, conference October 19–23 in Honolulu.

## The autumn fork (the decision nobody schedules)

The ICCV cycle actually begins the *previous autumn*, when the team must choose
between the imminent CVPR deadline (November) and holding four more months for
ICCV (March). Make the fork an explicit meeting with a written outcome:

- Hold for ICCV when the missing evidence is real (a benchmark, a user study, a
  second domain) and four months genuinely closes it.
- Take CVPR when the paper is submittable now — holding a finished paper four
  months in a field with weekly arXiv turnover is negative-expected-value.
- Never split the difference by submitting to CVPR "as a free review round";
  overlapping CVF reviewer pools remember, and dual-submission windows can trap a
  paper that gets held over.

## Cycle plan with owners (ICCV 2027 dates)

| Window | Milestone | Failure this window causes |
|---|---|---|
| Sep–Oct (year before) | Autumn fork decided; claims frozen in one paragraph | Zombie project drifting between deadlines |
| Nov–Dec | Experiment matrix runs; draft skeleton with figure slots | March becomes an experiments deadline, not a writing one |
| Jan | Full internal draft; outside reader pass | No time to act on feedback |
| Early Feb | Read the submission-limit details (promised by Feb 1) and the Author Guidelines once posted | Lab over the cap, or paper built on the wrong kit |
| By mid-Feb | New OpenReview profiles created (moderation can take up to two weeks) | A coauthor's profile blocks the submission |
| Feb | Baseline-freshness audit; anonymity sweep; supplement drafted **in parallel** | The supplement week becomes a rescue week |
| Mar 4 AoE | Enrollment: title, abstract, full author list, complete OpenReview profiles | Enrollment lapse = no submission |
| Mar 11 AoE | Paper PDF | Fixed date; nothing in the paper changes after this |
| Mar 18 AoE | Supplementary materials | Dangling "see Suppl." pointers in a frozen PDF |
| Mar–May | Coauthors serve reviewer assignments when invited | In 2025, late reviews could desk-reject *your* paper |
| May 5–12 AoE | Reviews land and the rebuttal window opens the same day | Week lost to shock instead of triage |
| Jun 9 AoE | Decision | No plan B drafted |
| Jul 9 AoE | Camera-ready, one month after the decision; artifact release runway to October | Promises to reviewers quietly expire |
| Oct | Conference week abroad | Visa/travel booked too late |

Note the timezone change: 2025's deadline was Hawaii Standard Time; ICCV 2027's is
**Anywhere on Earth** (UTC-12). The 2027 pages give no clock time, so read it off the
OpenReview form rather than from habit.

## Two ICCV-specific project risks

**The supplement deadline moved again.** ICCV 2025 took paper and supplement on the same
day; ICCV 2027 gives the supplement its own deadline, **March 18, one week after the
paper**. Still plan it as a parallel workstream from February with its own owner: the
paper's pointers into it freeze on March 11, and coauthors' review duties may start soon
after.

**Reviewer duty with teeth.** By submitting to ICCV 2027 all authors commit to serve when
the program chairs invite them, with exceptions only for truly exceptional, pre-approved
circumstances; the number of submissions per author "may be restricted" (details by
February 1, 2027; the 2025 cap was 25). The 2025 chairs enforced quality: 25
reviewers were judged highly irresponsible and 29 of their authored papers were
desk-rejected, 12 of which would otherwise have been accepted. Treat coauthor
review assignments as deliverables on the project plan with a senior reviewer
proofreading first-timers' drafts.

## International logistics are part of the plan

ICCV rotates internationally by design — Honolulu in 2025, Hong Kong on October 3–7,
2027. For many team members that means visas, and visa appointment queues in some
countries can exceed the gap between the June 9 decision and October. Do not wait for the
decision:

```text
travel-readiness ledger (start at submission, not at acceptance)
  per author:  passport expiry ≥ 6 months past conference?  visa type needed?
               appointment backlog in their country (weeks)?
  per paper:   who presents if the first author cannot travel?
               funding source confirmed for at least one presenter?
  deadline:    visa paperwork drafted by decision day, filed within a week of it
```

## The fallback ladder (the biennial part)

Missing ICCV costs two years *of ICCV*, but not two years of publishing. Draft the
ladder before decisions arrive:

1. **Reviews were fixable** → ECCV (the following even-year spring) or the next
   CVPR (November): repair every factual objection first; pools overlap.
2. **Reviews said "sound but not exciting"** → in 2025, the new Findings workshop
   accepted technically sound rejected/withdrawn ICCV papers (a post-decision
   outlet — check whether it recurs); or WACV for application-leaning work.
3. **Reviews revealed a missing foundation** → journal track (TPAMI/IJCV) after
   real revision, or back to the bench.
4. **Idea overtaken during review** → salvage the reusable component; do not
   resubmit a superseded comparison table anywhere.

## Multi-paper labs, odd-year edition

In odd years a vision lab may push papers at CVPR (Nov), ICCV (Mar), *and* ICCV
workshops (check each workshop's own CFP) with the same people. Lab-level coordination: one shared
duty roster (a single delinquent reviewer-coauthor endangers every ICCV paper the
lab submitted), one shared compute reservation for rebuttal week in May, and one
person owning OpenReview profile hygiene across all submissions — ICCV 2027 requires
an up-to-date profile for every co-author.

## Reverify before trusting any date here

- https://iccv.thecvf.com/Conferences/2027/Dates, for any change to the chain above
  (enrollment and paper dates are declared fixed) and for the exact clock time.
- The ICCV 2027 Author Guidelines and per-author submission limit, both unpublished on
  2026-12-28.
- Whether Findings runs again in 2027 (not announced as of 2026-12-28).
- Registration and presentation obligations for accepted papers (2025: at least one author
  registers and presents; 2027 rule not published as of 2026-12-28).

## Output format

```text
[Cycle position] autumn-fork / building / deadline-month / in-review / rebuttal / decided / pre-conference
[Next 3 milestones] <date — item — owner>
[Duty roster] coauthor reviewer assignments tracked: yes/no
[Supplement workstream] parallel owner assigned: yes/no
[Travel readiness] visas/funding per presenter: green/amber/red
[Fallback ladder] <ranked next venues with their real deadlines>
```
