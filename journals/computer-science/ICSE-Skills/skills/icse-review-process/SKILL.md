---
name: icse-review-process
description: Use when reasoning about how an ICSE research-track submission is evaluated, covering double-anonymous PC review, the five posted criteria, early rejection, reciprocal reviewing, the Accept / Major Revision / Reject decision model, the revision-and-final-decision timeline, and what recent ICSE acceptance statistics imply for strategy.
---

# ICSE Review Process

Model the pipeline before you interpret any single review. ICSE's process
differs from most CS conferences in one structural way: **Major Revision is a
real decision category**, not a euphemism for rejection, and a large share of
accepted papers arrive through it.

## The five scored criteria

The ICSE 2028 call (read 2026-12-27) evaluates each paper on:

1. **Novelty** — originality of solutions, problem formulations, methodologies,
   theories, or evaluations relative to the state of the art.
2. **Rigor** — soundness, clarity, and depth of the technical or theoretical
   contribution, and thoroughness/completeness of the evaluation.
3. **Relevance** — significance and potential impact on software engineering.
4. **Verifiability and Transparency** — whether the paper contains enough
   information to understand how the innovation works, how data was obtained
   and analyzed, and whether independent verification or replication is
   supported. Any artifact attached to or linked from the paper is checked by
   one reviewer.
5. **Presentation** — the clarity of the exposition (new in 2028; ICSE 2027
   listed only the first four).

Read every review comment as an instance of one of these. "The benchmark seems
small" is a Rigor objection; "practitioners would not use this" is Relevance;
"the prompt templates are not shown" is Verifiability. Diagnosing the criterion
tells you whether the cure is new evidence, new framing, or new packaging;
"the running example is hard to follow" is now a Presentation objection.

## Decision model and 2028 timeline

| Stage (2028 cycle) | Date | What happens |
|---|---|---|
| Submission closes | Jun 30, 2027 AoE | Automatic assignment (no bidding), checked by the chairs |
| Early rejection | Before the response | Papers with all-negative initial reviews are rejected |
| Author response | Sep 28 – Oct 1, 2027 | Posted as three days; authors see reviews and reply (format not stated in the call) |
| First decisions | Oct 22, 2027 | Accept / Major Revision / Reject |
| Revision due | Nov 19, 2027 | Revised paper, latexdiff copy, and "Author Response" document |
| Final MR decisions | Dec 20, 2027 | Accept or Reject, no second revision |
| Conference | Apr 29 – May 7, 2028 | Waikoloa, Hawaii; main conference May 3–5 |

Two consequences. First, a Major Revision gives you roughly **four weeks** to
execute, with one extra page — reviewers expect the revision plan to be
feasible in that window, so promising a new user study is self-defeating. Second, the December decision is
terminal for the cycle: there is no minor-revision escape hatch after it.

## What the recent numbers say

ICSE 2026 (the last two-cycle year) reported, per its HotCRP page:
Cycle 1 — 660 submissions, 60 direct accepts, 101 accepted after Major
Revision; Cycle 2 — 809 submissions, 72 direct accepts, 88 accepted after
Major Revision; 321 of 1,469 total (~22%). The strategic reading: **direct
acceptance is rare (~9%)** — the modal successful path runs through Major
Revision. Write the initial submission so that its weaknesses are *revisable*
(missing analysis, unclear framing) rather than structural (wrong population,
no baseline), because the process is built to reward repairable papers.

## Who reads you

Reviews come from a large research-track Program Committee working
double-anonymously, organized by area chairs across eight research areas
(authors choose one, optionally a second). In
2028 the PC is augmented by **reciprocal reviewers** — each submission
nominates one qualified potential reviewer, and approved nominees may be
assigned papers. ICSE also runs a Shadow PC in some years (2027 posted one, for papers whose authors opt in;
none is listed for 2028 as of 2026-12-27)
where early-career researchers review in parallel for training — their reviews
do not decide outcomes but signal how a non-expert reads your paper. Expect
reviews with SE-empiricist instincts (the 2028 call does not state how many
per paper): they will look for the threats-to-
validity section, check whether claims outrun evidence, and often open the
replication package.

## Where author leverage exists

```text
[Before submission]   area + topic tags -> automatic assignment (largest lever)
[Initial reviews]     one positive review keeps you out of early rejection
[Author response]     factual corrections, criterion-targeted evidence
[Major Revision]      the strongest lever in the system: a tracked-change
                      revision + response letter reviewed by the same PC members
[After final reject]  no appeal lane; reroute (FSE/ASE/ISSTA or journals)
```

Author response moves borderline papers when it corrects a factual
misreading or supplies a number a reviewer said was missing. It does not move
papers when it argues taste. Major Revision moves papers when every requested
change is either made or explicitly declined with a reason — silent omissions
are what turn December into a rejection.

## Reading a review packet

Weight reviews before answering them. Look for: **specificity** — a review
citing your section numbers and exact tables was read closely and will be
read closely again in December; **criterion coverage** — a review that only
discusses novelty has left rigor and verifiability to the others, so answer
those reviewers on those axes; **the question list** — reviewers often end
with explicit questions, and the September response is scored heavily on
whether each got a direct answer. A short, vague, positive review is worth
less protection than a long, critical, specific one: the latter's author is
your likely advocate if the response holds up.

## Misreadings to avoid

- **Treating Major Revision as a soft accept.** ICSE 2026 reports
  189 accepts after MR but not how many MR papers were rejected, and the
  December reject is real; budget the four weeks
  like a deadline, not a formality.
- **Treating the response as a debate stage.** The PC discussion after the
  response is where decisions form; your text is evidence for an advocate, not
  a closing argument to a jury.
- **Assuming reviewer unanimity is required.** Discussion consensus, guided by
  the criteria, decides — one enthusiastic champion with answers to the other
  reviews can carry a paper.
- **Projecting the two-cycle rhythm forward.** 2025 and 2026 ran two cycles;
  2027 and 2028 post one. Never infer next year's calendar from last year's.
- **Assuming every paper reaches the response.** In 2028 a paper whose
  initial reviews are all negative is rejected before the response phase.

## Output format

```text
[Process stage] pre-submission / awaiting reviews / response / major revision / final
[Criterion map] each review point -> novelty | rigor | relevance | verifiability | presentation
[Decision forecast] direct accept / MR-likely / reject-risk, with reasons
[Leverage plan] what to do at the next stage that can actually change the outcome
```
