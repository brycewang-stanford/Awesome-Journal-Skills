---
name: webconf-workflow
description: Use when planning a team's calendar around the Web Conference (WWW) annual cycle — the autumn abstract/paper deadlines, the December rebuttal, January decisions, the short-paper and resource windows inside the same edition, venue-volatility contingencies, and rerouting after rejection.
---

# Web Conference Workflow

The Web Conference runs one research-tracks cycle per year, anchored in early
autumn, with the conference the following spring or summer. Two planning lessons
stand out: each edition offers **later submission windows** after the research
deadline (short papers, resources), and the 2026 conference **moved by ten weeks
mid-cycle** (April 13-17 → June 29 - July 3, 2026), so travel and money plans need slack.

## The 2027 cycle (with 2026 for comparison)

| Milestone | 2027 edition | 2026 edition |
|---|---|---|
| Abstract (research/industry) | Oct 18, 2026 | Sep 30, 2025 |
| Full paper | Oct 25, 2026 | Oct 7, 2025 |
| Short papers abstract / paper | Nov 9 / Nov 16, 2026 | Nov 10 / Nov 17, 2025 |
| Rebuttal window | Dec 15-20, 2026 | Nov 24 - Dec 1, 2025 |
| Resource papers | Dec 17, 2026 | no separate call found |
| Notification (long and short) | Jan 4, 2027 | Jan 13, 2026 |
| PhD symposium papers | Jan 6, 2027 | — |
| Final version | Jan 31, 2027 | Jan 25, 2026 |
| Conference | May 10-14, 2027, Dublin | Jun 29 - Jul 3, 2026 |

WWW 2028 is announced for Edmonton, Canada, with no date or call yet (checked
2026-12-27). Every date above is an anchor for *shape*, not a prediction: pull the current
edition's important-dates page before committing the team.

## Backward planning from the abstract deadline

```text
T-12w  Claim set frozen; datasets acquired; ethics/ToS posture settled
        (data-access negotiations are the long pole for web papers)
T-8w   Experiment matrix running (webconf-experiments); baselines reproduced
T-6w   First full draft; web-native framing test (webconf-writing-style)
T-4w   Internal review by someone from the track's *other* discipline
T-2w   Freeze authors + track; sweep co-author OpenReview profiles;
        count per-author submissions against the cap of 7 per type
T-1w   Page-zone audit, anonymity sweep (webconf-submission)
T+0    Abstract registered -- author list now immutable
T+1w   Paper in, with hours of margin (deadlines are strict, AoE)
```

Two locks distinguish this venue's timeline: the **author-list freeze at T+0** and
the **track choice**, both irreversible a week before the paper itself is due.

## The intra-edition fallback tree

A miss or a weak draft at the research deadline is not a lost year here:

1. **Short papers** (abstract +3 weeks in 2027; 4 pages including references and
   appendix; double-blind) —
   right when the core idea is sound but the full evidence program isn't.
   Compressing an 8-page draft to 4 is a rewrite, not a trim; decide by T+1w.
2. **Resource Track** (+8 weeks in 2027; 4 pages, named authors, Companion
   Proceedings) — right when the dataset, tool or service *is* the contribution. The
   2026 Web4Good track is not offered in 2027.
3. **Workshops / companion venues** (per-workshop deadlines, companion
   proceedings) — visibility and feedback without burning the idea's archival slot.
4. **Hold for the next edition** — WWW 2028 (Edmonton) has no published dates; the
   last two research deadlines fell in October.

Each fallback has different proceedings placement and prestige; choose by what the
paper needs (archival main-proceedings status vs. fast feedback), not by sunk cost.

## Capacity planning quirks

- The rebuttal window sits at the end of term (December 15-20 in 2027's cycle, late
  November in 2026's) and now includes live discussion with reviewers; name the
  responding author *at submission time* and check their calendar.
- Notification-to-camera-ready was twelve days in 2026 and is 27 in 2027; pre-draft
  the de-anonymized version and the artifact deposit before notification
  (`webconf-camera-ready`).
- Authors can be asked to review in 2027; budget for it, since ignored reviews can
  lead to desk rejection of the author's own paper.
- Budget approvals for registration + travel should start at notification, not at
  the registration deadline — and the 2026 postponement shows dates can move after
  booking, so prefer refundable fares and watch official channels, not rumor.

## Portfolio planning under the cap

Groups submitting several papers per cycle hit constraints individuals never see.
The 7-per-author cap (per submission type in 2027) binds on senior authors first: an
advisor on nine long drafts must drop off two *before* abstracts are registered, which is an authorship-integrity
decision, not a bookkeeping one — being removed to dodge the cap while continuing
to contribute violates the spirit of both the cap and the authorship policy.
Rebuttal week is the second portfolio bottleneck: five papers times a six-day
window means five simultaneous response drafts; assign one owning author per
paper at submission and let the PI review rather than write. Track collisions are
the third: two similar papers from one group in one track invite the panel to
compare them against each other — differentiate their framings deliberately or
route one to a different track or venue.

## After rejection

Route by the review packet's agreement structure (`webconf-review-process`): a
converged evidence objection means running the missing experiments and returning
next edition; a fit objection means the sibling circuit — WSDM (autumn deadline,
web mining methods), CIKM (spring, broad IR/KM), SIGIR (winter, retrieval), KDD
(winter/summer dual-cycle, mining) — inherits the paper with modest reframing.
Never resubmit unchanged into an overlapping reviewer pool; panels remember.

## Cycle-shape volatility to plan around

Three shape changes the series has actually made, which a multi-year plan should
treat as live possibilities rather than history:

- **Conference month moves.** Recent editions ran in late April/early May
  (Sydney 2025) or mid-May (Singapore 2024, Dublin 2027) while 2026 landed in late
  June/early July after its postponement — the *submission* window has stayed
  autumn-anchored, so plan
  research capacity around September-October and treat the conference date as the
  flexible end.
- **Platform switches** (OpenReview 2024-25 → EasyChair research tracks 2026 →
  OpenReview 2027)
  change co-author onboarding costs; budget a week for profile wrangling whenever
  a new edition's call names a different system.
- **Special-track churn** (Web4Good in 2026, dropped for 2027; "Brave New Ideas"
  added in 2027) means the fallback tree
  must be rebuilt from the current edition's calls page each year, not reused.

## Output format

```text
[Cycle position] T<±n>w relative to current-edition abstract deadline
[Locks ahead] author freeze / track choice / cap count -- dates
[Fallback decision] research long / short / resource / workshop / next edition
[Capacity flags] rebuttal-week owner, camera-ready pre-work, travel slack
[Next actions] <this week's moves, with owning author>
```
