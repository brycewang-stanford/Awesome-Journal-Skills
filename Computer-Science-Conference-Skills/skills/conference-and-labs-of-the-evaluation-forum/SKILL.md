---
name: conference-and-labs-of-the-evaluation-forum
description: Use when targeting Conference and Labs of the Evaluation Forum (CLEF) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for evaluation forum.
---

# Conference and Labs of the Evaluation Forum (CLEF)

## Conference positioning

CLEF is the annual conference of the CLEF Initiative on information-access evaluation, held together with its evaluation labs; it covers shared tasks, multilingual retrieval, and benchmark methodology. It rewards a paper whose value comes from benchmark design, shared-task analysis, or rigorous evaluation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, and AI-use policy every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CLEF / Conference and Labs of the Evaluation Forum as the target venue.
- A manuscript in IR/NLP evaluation campaigns needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, methodology-version, paper-type, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: IR/NLP evaluation campaigns, shared tasks, multilingual retrieval, and benchmark methodology.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CLEF's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: relevance, originality, importance, and clarity. The 2026 call says the final decision does not depend on positive results or on beating a baseline.
- Contribution to show: new insight demonstrated on information-access test collections, an analysis of collections or evaluation measures, or a concrete proposal that pushes the boundaries of Cranfield-style evaluation (2026 call).
- Scope vocabulary to use naturally in the abstract and introduction: IR/NLP evaluation campaigns, shared tasks, multilingual retrieval, and benchmark methodology.
- Official anchor domain: www.clef-initiative.eu. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in information-access
  evaluation and the author can say why CLEF reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `acm-sigir-conference-on-research-and-development-in-information-retrieval` (SIGIR), `european-conference-on-information-retrieval` (ECIR),
  `text-retrieval-conference` (TREC), `acm-sigir-conference-on-human-information-interaction-and-retrieval` (CHIIR).
  TREC takes system runs, not research papers. Break ties by contribution type, evidence shape,
  reviewer community, and the current official CFP from www.clef-initiative.eu.

## Method & evidence bar

- State the hypothesis and the experimental design before the results; the CLEF 2026 call asks for rigorous hypothesis testing, whether the outcome is positive or negative.
- Use shared-task or evaluation-forum collections, name the lab, year, and runs, and compare with the lab's own baselines and best participant runs.
- For multilingual or multimodal claims, report each language or modality separately instead of a pooled average.
- For a new collection or measure, document topics, ground-truth creation, assessor agreement, reuse terms, and how system rankings change.
- When an LLM produces runs or judgments, disclose prompts and versions and check for contamination from published lab data.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Write the method so that a reader could rerun it without seeing the results; the 2026 review used a methodology version without results.
- Explain what the shared task teaches about evaluation, not only where the system ranked.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official pages: CLEF 2027 (Bucharest, September 7-10, 2027) dates https://clef2027.clef-initiative.eu/dates/; its call for conference papers was not yet posted, so the latest rules are https://clef2026.clef-initiative.eu/calls/papers/ (all read 2026-12-27).
- Verified essentials:
  - CLEF 2027 dates: conference papers May 18, 2027; lab registration November 18, 2026 to April 16, 2027; lab runs April 30; participant papers May 21, 2027.
  - CLEF 2026 conference papers: long 12 pages, short 6, or "Past, Present, Future" up to 12, plus references, in Springer LNCS format; anonymous; submitted on EasyChair.
  - CLEF 2026 review was results-blind and in two stages: long and short papers are submitted as a methodology version with no results and as a complete version. Negative results are explicitly welcome.
  - Lab participants' working notes are a separate route: CEUR-WS proceedings, at least 5 pages in CEURART format, no maximum.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, anonymous sharing of code and data, and camera-ready requirements. The 2026 call describes no rebuttal.
- Confirm the review workflow and portal: EasyChair in 2026, with separate tracks for the methodology and experimental versions; re-check when the 2027 call appears.
- Check whether accepted papers require in-person presentation, separate registration, or a copyright form.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CLEF, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle papers on shared-task and test-collection evaluation and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, and methodology-version requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A lab-participation report sent as a research paper; system descriptions belong in the CEUR-WS working notes.
- A leaderboard position with no hypothesis, analysis of runs, or lesson about the evaluation.
- A methodology version that still reveals results, if the two-version review of 2026 is kept.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CLEF reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `european-conference-on-information-retrieval` when a retrieval method, not the evaluation, is the contribution; `text-retrieval-conference` only for taking part in a track with system runs. `acm-sigir-conference-on-research-and-development-in-information-retrieval` and `conference-on-empirical-methods-in-natural-language-processing` are more selective, not fallbacks.

**Smaller formats at CLEF:** a short paper (6 pages in 2026) for a position or discussion, or the CEUR-WS working notes for a lab participant's system description.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference and Labs of the Evaluation Forum (CLEF)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / methodology version / code and data repository / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
