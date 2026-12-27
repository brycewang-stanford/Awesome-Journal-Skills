---
name: ijcai-review-process
description: Use when explaining or planning around IJCAI or IJCAI-ECAI two-phase review, summary rejection, PC/SPC/AC roles, author response visibility, reviewer confidentiality, conflict-of-interest policy, ethics checks, and decision dynamics.
---

# IJCAI Review Process

Use this to reason about review-stage strategy. Reopen the current CFP, FAQ, peer-review
principles, and conflict policy before making process claims.

## Process model

- Phase 1 can be decisive. The IJCAI 2027 CFP keeps the two-phase design: papers with two
  good-quality but insufficiently positive Phase 1 reviews are summarily rejected without
  author response (summary-reject notification February 25, 2027).
- Reciprocal reviewing binds Main Track submissions (special tracks are exempt): if the designated author-reviewer misses Phase 1
  or Phase 2 duties, the IJCAI 2027 submission is desk rejected.
- Papers advancing to full review receive additional review and discussion by PC members. In
  the 2027 CFP the SPC coordinates and writes the meta-review with a recommendation, and an
  AC cross-checks it.
- Special tracks differ: none has an author response, and AI for Social Good also has no
  summary-reject phase.
- The response is concise and visible to the decision group specified by current rules; it is
  not a dialogue with reviewers.
- Ethics concerns can be flagged by reviewers and escalated to the Ethics Chair.
- Conflicts include recent coauthors, advisor/student relationships, same institution,
  current grants/projects, sponsorship, personal relationships, or animosity under the IJCAI
  COI policy.
- Authors must not try to identify or contact reviewers, and reviewers must preserve
  submission confidentiality.

## Decision actors and where leverage lives

| Stage | Who decides | Author leverage | Forbidden |
| --- | --- | --- | --- |
| Phase 1 summary reject | Two PC reviewers, AC | None: a summary-rejected paper gets no response | Treating phase 1 as if a rebuttal will save it |
| Full review | PC, SPC, AC discussion | Concise response on pressing questions and factual errors | New experiments, code links, or scope changes (2026 FAQ; no 2027 response rules yet) |
| Decision | SPC recommends, AC cross-checks, chairs finalize | Clarity already in the paper, ethics flags resolved | Contacting or guessing reviewer identity |
| Ethics escalation | Ethics Chair | Confidential channel for unethical-review concerns | Using ethics box to argue scores |

Because IJCAI spans many AI subcommunities, a paper can draw one in-area and one out-of-area
reviewer; the out-of-area reviewer is often where summary-reject risk concentrates, so the
phase-1 readability of the contribution matters more than at single-topic venues.

## Worked vignette: surviving phase 1

A constraint-reasoning paper gets two competent reviews that are lukewarm because the second
reviewer, from a learning background, could not locate the contribution by page two. Under
IJCAI rules this profile is a summary-reject candidate before any response. The leverage is not
in the rebuttal: it is in writing so a non-specialist PC member sees the novel claim on page
one. Diagnose this risk pre-submission, since phase 1 may give no chance to reply.

## Reviewer pushback and the venue-specific fix

- "Reviewer misread the method." If it is decision-critical, correct it precisely in the
  response with a pointer to the submitted section; do not relitigate the score.
- "Two okay-but-tepid reviews." Recognize this as the classic IJCAI summary-reject pattern and
  fix readability upstream; you cannot count on a response stage.
- "Suspected reviewer is a competitor." Do not investigate; raise a conflict or ethics concern
  through the official channel only.

## Output format

```text
[Current stage] submitted / phase 1 / full review / response / decision
[Decision actors] <PC/SPC/AC/chairs>
[Likely leverage] <paper clarity / factual correction / ethics / reproducibility>
[Forbidden moves] <contact reviewers / new results / identity leakage>
```
