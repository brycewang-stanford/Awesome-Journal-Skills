---
name: asian-conference-on-machine-learning
description: Use when targeting Asian Conference on Machine Learning (ACML) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for AI/ML.
---

# Asian Conference on Machine Learning (ACML)

## Conference positioning

ACML is an annual machine-learning conference covering methods, theory, and applications, with proceedings in PMLR and a parallel track in the *Machine Learning* journal. Its 2026 call describes an international forum and invites submissions from all parts of the world, not only the Asia-Pacific region. It rewards a rigorous ML contribution seeking a focused but international ML venue. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ACML / Asian Conference on Machine Learning as the target venue.
- A manuscript in machine learning methods needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, track-choice (conference or journal), anonymity, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: machine learning methods, theory, and applications; neither topic nor author location has to be Asia-Pacific.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ACML's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the conference track is reviewed double-blind on a paper of at most 16 pages that already includes references and appendix, and reviewers need not open a supplement. Key proofs and experiments must fit inside.
- Contribution hook to foreground: original research in the theory or practice of machine learning. The 2026 call also solicits frontier research, new ideas, and new paradigms, so a new direction is in scope.
- Scope vocabulary to use naturally in the abstract and introduction: the exact learning problem, method class, theory, or application; the region is not a scope term.
- Official anchor domain: www.acml-conf.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in machine
  learning and the author can say why ACML reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `artificial-intelligence-and-statistics` (AISTATS),
  `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery` (ECML PKDD),
  `uncertainty-in-artificial-intelligence` (UAI), `siam-international-conference-on-data-mining` (SDM). Break ties by contribution type, evidence shape,
  reviewer community, and the current official CFP from www.acml-conf.org.

## Method & evidence bar

- Scope check: the learning method or its analysis has to carry the paper. Keep ACML when the paper advances a learnable objective, model
  class, inference procedure, generalization analysis, benchmark protocol, or
  ML application with reusable method insight. If the work is primarily health
  deployment, data-mining discovery, web search, automated tool construction, or
  lifelong-learning setting design, compare CHIL/ML4H/KDD/WSDM/AutoML/CoLLAs before
  recommending ACML.
- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For ACML, the evidence must support the venue-specific signature: a rigorous ML contribution seeking a focused but international ML venue.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results, and say how results were selected.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers: https://www.acml-conf.org/2026/calls/papers/ (read 2026-12-27). ACML 2026, the 18th edition, was held in Melbourne, December 1-4, 2026; `www.acml-conf.org/2027/` returned 404 that day.
- Verified essentials for ACML 2026, which had two publication tracks:
  - Conference track (deadline July 5, 2026): 16 pages including references and appendix, double-blind, published in PMLR; non-anonymous, over-length or off-format papers are rejected without review.
  - Journal track (deadline June 20, 2026): 20 pages including references and appendices, single-blind, run on the *Machine Learning* journal's review process; it must be submitted to both OpenReview and Springer Nature, and extended versions of published conference papers are not eligible.
  - Each submission had to nominate at least one author as a reviewer (unless an author had served as area chair) or be desk-rejected; an accepted paper is published only if an author presents it at the conference.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: OpenReview for both tracks, plus Springer Nature's system for the journal track.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ACML, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle machine-learning papers and explains the technical delta.
- [ ] The paper satisfies the template, length, and anonymity rules of its track, nominates an author as reviewer, and leaves time for the rebuttal.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ACML reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `artificial-intelligence-and-statistics` (statistical learning), `uncertainty-in-artificial-intelligence` (probabilistic modeling), `european-conference-on-machine-learning-and-principles-and-practice-of-knowledge-discovery` (ML with data mining), `international-conference-on-automated-machine-learning` (AutoML), `conference-on-lifelong-learning-agents` (continual learning). The first three are not easier options.

If the paper falls short at ACML, try a venue whose scope matches a narrower claim: `international-conference-on-pattern-recognition` for recognition tasks, `international-conference-on-discovery-science` for learning from scientific data, or a workshop without proceedings, which leaves a later ACML submission open.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Asian Conference on Machine Learning (ACML)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / author kit / deadline / format / anonymity / reviewer nomination / AI-use / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
