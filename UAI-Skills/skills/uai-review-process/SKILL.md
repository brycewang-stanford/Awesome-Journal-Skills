---
name: uai-review-process
description: Use when reasoning about UAI peer review on OpenReview, including bidding, double-blind evaluation against the correctness, novelty, backing, and clarity criteria, the author-response window, the reviewer-and-area-chair discussion that follows it, decision timing, spotlight versus poster outcomes, and PMLR publication of accepted papers.
---

# UAI Review Process

Use this to model what happens to a UAI submission after upload, and to time author
effort where it changes outcomes. Stage dates below are the published UAI 2027
pipeline (verified 2026-12-27), with 2026 dates where 2027 has none; the shape tends to
persist across cycles, the dates never do.

## The 2027 pipeline, stage by stage

| Stage | 2027 window | Who acts | Author leverage |
|---|---|---|---|
| Submission closes | Feb 26 (AoE) | Authors | Total — last moment anything enters the record |
| Bidding | not posted (2026: Mar 2–9) | SACs, ACs, reviewers | Indirect: title, abstract, subject areas drive matching |
| Review writing | not posted (2026: Mar 21 – Apr 11) | Reviewers | None — the paper speaks alone |
| Reviews out; reviewer/author/AC discussion | Apr 23–30 | Authors, reviewers, ACs | High on misreadings; low on true weaknesses |
| Reviewer–AC/SAC discussion | May 1–7 | Reviewers + (S)ACs | Only via the response already filed |
| Notification | Jun 1 | Program Chairs | None |
| Camera-ready | Jul 8 | Authors | Presentation of accepted content |
| Conference | Aug 16–20, Toronto | Everyone | Talks, posters, corridor conversations — reputation, not decision |

The important-dates page gives one window, April 23 – May 7; the submission instructions split
it as above, with authors named only in the first half. Plan to be finished by April 30.

Note the gaps: reviews are written weeks before authors see them, and the decisive
reviewer–AC conversation happens after authors go silent. Both asymmetries reward
papers and responses that anticipate objections rather than react to them.

## Matching is an author-controlled variable

Bidding means your title, abstract, and subject-area selections are routing decisions.
An abstract that says "probabilistic" but hides the causal-identification core will be
bid on by the wrong reviewers, and misrouted reviews are the hardest to respond to.
Choose OpenReview subject areas to describe what a reviewer must know to verify the
paper, not what makes it sound broad.

## Who reviews at UAI

The pool concentrates on probabilistic inference, graphical models, causality, Bayesian
statistics, decision theory, and learning theory. The 2026 reviewer instructions asked
reviewers to state clearly what clarification they want from authors — expect direct,
technical questions. Planning consequences:

- At least one reader will attempt your proofs or re-derive your estimator. Write
  assumption chains for verification, not persuasion.
- Empirical-only papers face a pool that instinctively asks "where is the uncertainty in
  your uncertainty estimate?" — variance reporting is table stakes.
- Reciprocal reviewing (new in 2027) puts your own team inside someone else's pipeline: each
  submission nominates a qualified author to serve, authors with three or more submissions
  must serve, and a reviewer cannot see reviews of their own papers until their assigned
  reviews are in. Inadequate reviewing risks desk rejection of all their submissions.

## Scale and format context

UAI is a compact meeting by ML-conference standards — each edition fits a single
PMLR volume (2026: v337), far smaller than NeurIPS-scale venues. Practically: your
paper is likelier to be read by people who work on exactly its topic, reviewer
anonymity is thinner in niche subfields (write accordingly), and poster sessions
carry real technical conversation. Session structure and track layout are set per
edition — verify rather than assume.

## Reading a UAI decision

Accepted papers are all presented as posters plus spotlights (physically or remotely, per
the 2027 call), with longer slots for selected papers. So an acceptance may arrive with a
presentation-format distinction; treat a longer slot as a visibility bonus, not a
different publication class — the PMLR volume records all accepted papers identically.

For rejections, extract signal by axis:

```text
Post-decision triage (fill one line per review):
R1: axis=correctness  fixable=yes  action=repair Lemma 2 edge case before resubmission
R2: axis=backing      fixable=yes  action=add multi-seed study + calibration curves
R3: axis=novelty      fixable=no   action=re-scope contribution or change venue
→ If any "novelty, fixable=no" comes from a correct reading, the next venue decision
  matters more than any revision (see uai-topic-selection).
```

## What authors see versus what actually happens

Planning improves when the hidden half of the pipeline is explicit:

- **Visible to authors:** the submission form, the reviews when released, the response
  box, the decision, and (post-decision) the meta-review if issued.
- **Hidden from authors:** bidding outcomes and assignment quality; reviewer
  confidence scores as ACs weigh them; the May reviewer–AC discussion; how borderline
  stacks are ranked at the program level.
- **Consequences:** you cannot fix a bad assignment after bidding — only prevent it
  via abstract and subject areas; you cannot join the May discussion — only arm it
  with a response ACs can quote; you cannot appeal taste — only demonstrable factual
  error, through the chairs.

## Signals to log for the next cycle

Whatever the outcome, the review set is calibration data about how this venue reads
your group's work. Record: which criterion drew the most text; whether the appendix
was demonstrably read; which baselines reviewers asked for unprompted; which
subject-area choices produced well-matched reviewers. Two cycles of such notes
outperform any generic advice about "what UAI wants".

## If the process misfires

- A review that misstates what the paper does (not disputes — misstates) is
  response-window material: quote the submission, politely, with locations.
- A review that appears to have skipped the appendix proofs is still your problem to
  solve: restate the two-line version in the response and point at the full argument.
- Suspected conflicts, plagiarized review text, or conduct issues go to the program
  chairs privately — never into the public forum thread.
- After a final decision, the productive appeal is a better paper at the next venue;
  UAI has no rolling revise-and-resubmit track.

## Confidentiality and conduct boundaries

- Submissions are confidential inputs to the process; do not quote reviews publicly
  while review is open (for accepted papers UAI itself publishes reviews and responses on
  OpenReview after decisions) or contact reviewers. Escalation path is the program chairs
  (uai2027chairs+program at gmail.com for this cycle).
- The AUAI code of conduct covers the review ecosystem, official communication
  channels, and social media, and names fabrication, falsification, and plagiarism as
  misconduct.
- UAI 2027's author policy (verified 2026-12-27): AI tools may assist research and writing,
  cannot be authors, and their use must be declared in a mandatory statement before the
  References. The 2027 reviewer instructions are not posted; in 2026 reviewers and ACs could
  not use LLMs to write reviews or meta-reviews beyond grammar checks. Until the 2027 rule
  appears, default to the confidentiality rule — no feeding others' submissions or
  reviews into external services.

## Output format

```text
[Stage now] pre-submission / under review / response window / awaiting decision / decided
[Days to next transition] <n, from the current official dates>
[Routing quality] subject areas + abstract match actual verifiers? 
[Predicted objection axes] <correctness / novelty / backing / clarity, ranked>
[Process risks] <conflicts, confidentiality, reciprocal-reviewer load>
```
