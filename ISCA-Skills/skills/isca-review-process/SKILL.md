---
name: isca-review-process
description: Use when reasoning about how an ISCA submission is evaluated — the compliance check, the two-round review structure with winter and February reviewer waves, what the combined rebuttal-and-revision window means for decisions, PC-meeting dynamics at a flagship architecture venue, and how to read the eventual outcome.
---

# ISCA Review Process

Knowing the pipeline changes author behavior at three points: how the paper is
written (for two waves of readers), how the February window is used (it permits
revision, not just argument), and how the decision is interpreted. The stage
structure below is the published ISCA 2027 calendar and review plan; internal committee mechanics
are described as community-typical practice, labeled as such, because programs
rarely publish them.

## The 2027 pipeline as published

| Stage | 2027 dates (2026 in brackets) | Author-visible? |
|---|---|---|
| Abstract registration | Nov 9, 2026 [Nov 10, 2025] | yes — HotCRP |
| Paper submission | Nov 16, 2026 [Nov 17, 2025] | yes |
| Phase 0 compliance check | after submission | desk rejection only |
| Round 1 reviews written | due Jan 5, 2027 [Jan 8, 2026] | no (delivered later) |
| Round 2 reviews written | due Feb 5, 2027 [Feb 13, 2026] | no |
| Rebuttal + revision window | Feb 16 - Mar 8, 2027 [Feb 16 - Mar 6, 2026] | yes — the pack's pivot point |
| Decisions released | Mar 26, 2027 [Mar 27, 2026] | outcome only |
| Conference | Jun 5-9, 2027, Atlanta [Jun 27 - Jul 1, 2026, Raleigh] | yes |

**Phase 0** is not a formality: formatting (including figure and table font size), page
limit, anonymity, concurrent submission, prior publication, and generative-AI
disclosure are checked, and clear violations are desk-rejected.

## What two rounds imply

The 2027 call states the counts: every compliant paper receives **three** first-round
reviews, no first-round decision rests on fewer, and papers that advance receive **one**
more (four in total) and enter the rebuttal/revision period. Two operational
consequences for authors:

- **The paper must survive a first reading by a possibly non-specialist
  architect.** Round 1 breadth is why the introduction and motivation section
  carry so much weight (`isca-writing-style`): a paper that requires subarea
  fluency to appreciate may not reach the readers who have it.
- **The window is not for everyone.** Only papers that advance from round one enter
  it, so an open window already means the committee thinks the paper is viable. A
  paper can be rejected on its first three reviews.

## The combined rebuttal/revision window

The distinctive verified fact of the 2026 and 2027 cycles: authors get a **three-week
window (Feb 16 - Mar 8, 2027)** described as a rebuttal/revision period — long enough
to run experiments and change the PDF, not merely to file 500 words of protest.
Venues design such windows so the committee can *conditionally* like a paper:
reviewers name concrete deficiencies, authors demonstrate the fix is real, and
the PC judges the demonstrated fix rather than a promise. Strategy and mechanics
for the author side live in `isca-author-response`; the process-level points:

- Reviews arriving at window-open are the *complete* input you will get; there
  is no later dialogue round to clarify misreadings. Everything must land in
  this window's artifacts.
- Reviewers reconvene (online discussion, then a PC meeting) with your response
  and any revision in front of them. The audience is the whole paper's
  discussion group, including reviewers who liked it and need ammunition to
  defend it.

## Inside the committee room (typical practice, not CFP text)

Flagship architecture PCs conventionally work discussion lists ordered by
average score, with each paper championed or buried in minutes of conversation.
Patterns worth internalizing:

- A paper without a **champion** — one reviewer willing to spend social capital —
  rarely survives discussion regardless of decent scores. Rebuttals should be
  written to arm the champion, not to defeat the detractor.
- **Expertise asymmetry is normal:** the most negative review is often the least
  expert. The committee usually knows this; a calm, factual response lets them
  discount it. An irritated response makes the room defend its colleague.
- **Methodology objections travel well** in the room ("the baseline is untuned"
  fits in one sentence); nuanced defenses do not. This is why methodology rigor
  up front (`isca-experiments`) is cheaper than any rebuttal.
- Conflicted members leave the room; your conflict declarations are what make
  that machinery work (`isca-submission`).

## Reading the outcome

```text
ACCEPT            -> isca-camera-ready + isca-artifact-evaluation immediately;
                     June presentation logistics.
ACCEPT-with-shepherd (if used) -> the shepherd's list is a contract; satisfy it
                     completely and visibly in the camera-ready.
REJECT, reviews engage the mechanism -> the idea was heard; fix the named
                     deficiencies and retarget (MICRO spring / HPCA summer)
                     with the reviews as a to-do list.
REJECT, reviews dispute the premise -> the community doesn't buy the problem;
                     more results won't help — reframe or re-venue
                     (isca-topic-selection).
REJECT, reviews are thin/confused   -> often a routing casualty; check whether
                     your abstract-step topics steered assignment badly before
                     blaming the idea.
```

The 2027 call and guidelines name no outcome categories beyond accept and reject and do not
mention shepherding; the guidelines say "There will be no target acceptance rate" (read
2026-12-28). Nothing is published yet for ISCA 2028.

## Confidentiality and conduct

Submissions are confidential review material: do not publicize reviews, do not
contact suspected reviewers, and route irregularities (leaked identity, hostile
review, suspected conflict violation) to the program chairs through official
channels only. Public deadline-week complaints are read by exactly the community
that reviews your next five papers.

## Author-side calendar hooks

- At submission: file the five hardest anticipated objections with pre-computed
  answers (`isca-workflow` makes this a named role).
- Window-open minus one week: environment resurrection drill — the simulator
  tree, configs, and workloads must run (`isca-reproducibility`).
- Window-open: triage day (see `isca-author-response`); no experiments before
  triage completes.
- Decision day: run the outcome tree above within 48 hours while morale allows
  planning.

Calendar facts from `../../resources/official-source-map.md` (verified
2026-12-27); committee-mechanics paragraphs are labeled community practice and
should be re-weighed against any process description the chairs publish.
Whenever a live reviewer-instructions page appears for the edition, it supersedes every
"typical practice" paragraph in this file — update the source map first, then
this skill.
