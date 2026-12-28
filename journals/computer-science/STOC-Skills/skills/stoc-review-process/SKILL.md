---
name: stoc-review-process
description: Use when reasoning about how a STOC (ACM Symposium on Theory of Computing) submission is evaluated — the SIGACT program-committee model with external subreviewers, HotCRP mechanics, confidential reviews of named submissions (STOC 2027 dropped double-blind), conflicts, the November-to-February decision arc, and what best-paper designation and rejection each actually mean.
---

# STOC Review Process

Model for the anchor cycle: STOC 2027 submissions went to HotCRP
(`stoc27.hotcrp.com`) by November 2, 2026, author videos were due two weeks later,
and decisions are emailed on or before February 1, 2027 — a roughly thirteen-week arc
with no author-response stage announced in the CFP (checked 2026-12-27). The PC chair
is Shachar Lovett (UC San Diego); chairs and committees are reconstituted
every year by SIGACT, so treat all names as one-cycle facts.

## Who actually reads the paper

STOC uses the classical theory model, not the ML area-chair pyramid:

- A single program committee of theoreticians (99 members for STOC 2027, per its policy
  document) covers the whole field; each paper is assigned to a handful of PC members.
- PC members widely delegate detailed proof-reading to **external subreviewers**
  — often the postdoc or specialist closest to the sub-area. In practice the
  most technically engaged report on your paper is frequently written by someone
  not on the PC at all.
- The PC member then argues the paper's case (or its dismissal) in HotCRP
  discussion and, for contested papers, at the (physical or virtual) PC meeting.
  Papers near the boundary live or die on whether *one* PC member is willing to
  champion them against the accept-rate arithmetic.

Consequences for authors: write the overview for the cross-area PC member, the
proofs for the specialist subreviewer, and the first page for the five-minute
skim that decides how much attention the rest receives.

## What the committee optimizes

STOC self-defines as the SIGACT flagship for the theory of computation, and its
committee heuristics follow:

| Evaluation axis | The question in the PC discussion |
|---|---|
| Correctness | Has anyone verified the central argument? Any unresolved doubts sink the paper |
| Significance | Does this change what the field knows — barrier broken, problem closed, model clarified? |
| Breadth of interest | Can a non-specialist on the PC see why it matters? (STOC's distinguishing axis vs. specialized venues) |
| Novelty of technique | Will the machinery be reused by others? |
| Presentation | Could the committee actually follow the guaranteed-read pages? |

Note what is absent: no experiments axis, no artifact axis, no checklist score.
And note the STOC-specific weight on breadth — a technically flawless result
whose interest is confined to one subcommunity is precisely the paper that gets
"strong work, better suited to <specialized venue>" at STOC.

## Timeline anatomy (STOC 2027 cycle)

```text
before Nov 2  optional private AI feedback on a registered draft (authors-only output)
Nov 2, 2026   paper deadline, 11:59pm AoE; submissions are then posted publicly
Nov 16, 2026  author video deadline, AoE (some official text says Nov 17)
Nov-Jan       assignment -> subreviews -> PC discussion on HotCRP
              possible chair-mediated author queries (custom, not guaranteed)
<= Feb 1, 2027  accept/reject notification by email
Apr 1, 2027   camera-ready (12 pages, acmart sigconf)
Jun 6-10, 2027  conference (Atlanta, part of FCRC; AI day June 11)
```

No rebuttal round is announced in this arc; `stoc-author-response` covers what to do
instead. Reviews are typically released with the decision, at varying levels of
detail.

## Who sees what: named authors, confidential reviews

- **STOC 2027 submissions are not anonymous.** Reviewers see names and affiliations, and
  the papers themselves are public; reviewer reports and PC deliberations remain
  confidential. (STOC 2026 was double-blind; the next CFP decides again.)
- Conflicts are declared on HotCRP by authors against PC members, limited to the
  categories the CFP lists; incomplete conflict declaration is an integrity issue, not an
  oversight.
- **Reviewers may use LLMs** on the public submission, must disclose that use in the
  review, and remain responsible for it; authors consent to this at submission. The CFP
  says authors' own AI use is not weighed in the evaluation.
- **The video is a review input.** Reviewers are not required to watch it, but the
  instructions permit rejecting a paper with a poor talk solely for that reason.
- Subreviewers stay anonymous to authors — you will likely never learn
  who verified your proofs. Do not fish for reviewer identity on social media
  or at the conference; theory is a small community and this is remembered.

## Where author leverage exists (and doesn't)

Because the process has no author-visible stages between upload and decision
(apart from the 2027 video), all leverage is front-loaded:

- **Bid-stage leverage:** the HotCRP-form abstract and topic selections decide
  which PC members bid; a mis-scoped abstract routes the paper to reviewers
  who will judge it by the wrong sub-area's standards.
- **Assignment leverage:** honest, complete conflict declaration protects the
  paper from a forced late reassignment to a less suitable reviewer.
- **Champion leverage:** the technical overview is written for the PC member
  who must defend the paper in discussion; give that person the three
  sentences they will repeat in the meeting.
- **No leverage:** contacting reviewers, lobbying the chair, or updating the
  preprint with "response to reviews" mid-cycle. None of these reach the
  decision.

## Outcomes and their meanings

- **Accept.** One author of each accepted paper registers and gives a talk. The PC
  may additionally designate up to three **Best Papers** (STOC 2026 and 2027 CFPs; the
  standing SIGACT rules page still says four), chosen by the PC subset without
  submissions. All-full-time-student papers are eligible for the **Danny Lewin Best
  Student Paper Award** ($500) only if the box on the submission form is ticked
  (checked 2026-12-27).
- **Reject.** At a venue accepting a modest fraction of submissions (STOC 2026:
  212 papers from about 800 submissions, roughly a quarter), rejection frequently reads "true and correct, but not
  STOC-scale." The reviews distinguish which axis failed — correctness doubts
  demand repair; significance doubts demand either a stronger result or a
  better-matched venue (`stoc-topic-selection`); breadth doubts often just mean
  SODA/CCC/ITCS was the right first stop.
- Rejected papers commonly resurface at the next FOCS with visible
  improvements; the reviewing pools overlap heavily, and committees notice both
  improvement and its absence (`stoc-workflow` plans this cycle).

## Cycle-volatility warnings

- PC chair, committee, meeting format, review-form wording, and any feedback
  experiments are re-decided annually; private AI feedback ran in both 2026 and 2027.
- Anonymity flipped between consecutive editions (double-blind 2026, named 2027), and
  the 2027 CFP calls its new rules experiments; re-read the live CFP each fall.

## Output format

```text
[Stage] pre-submission / under review / decided
[Reader model] <PC-member story vs subreviewer-proof story both present?>
[Committee axes at risk] correctness / significance / breadth / technique / presentation
[Timeline expectation] <next event and date, from the live cycle>
[If rejected] <axis that failed -> repair, re-scope, or re-route>
```
