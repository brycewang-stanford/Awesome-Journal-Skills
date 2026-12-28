---
name: acm-conference-on-fairness-accountability-and-transparency
description: Use when targeting ACM Conference on Fairness, Accountability, and Transparency (FAccT) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for responsible AI.
---

# ACM Conference on Fairness, Accountability, and Transparency (FAccT)

## Conference positioning

FAccT is the annual ACM interdisciplinary conference on responsible, safe, ethical, and trustworthy computing. It covers fairness, accountability, transparency, audits, policy, measurement, and socio-technical AI systems. It rewards a responsible-AI paper whose claims are grounded in technical, empirical, legal, or normative analysis and in social context. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names FAccT / ACM Conference on Fairness, Accountability, and Transparency as the target venue.
- A manuscript in fairness needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, revision-stage, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: fairness, accountability, transparency, audits, policy, measurement, and socio-technical AI systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to FAccT's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the 2027 call puts out of scope any work without "deep engagement with the social components of computational systems" and work focused on purely hypothetical concerns. A strong technical result does not make up for a missing social question.
- Contribution hook to foreground: new analyses, results, theories, methods, data, or perspectives that could influence a discipline, public discourse, policy, or real systems. Reviewers also weigh relevance to the chosen focus area, rigor, and an honest account of limitations.
- Scope vocabulary to use naturally in the abstract and introduction: fairness, accountability, transparency, audits, policy, measurement, and socio-technical AI systems.
- Official anchor domain: facctconference.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in responsible
  AI and the author can say why FAccT reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing: `aaai-acm-conference-on-ai-ethics-and-society`
  (AIES), `acm-conference-on-computer-supported-cooperative-work-and-social-computing`
  (CSCW), `acm-chi-conference-on-human-factors-in-computing-systems` (CHI). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  facctconference.org.

## What distinguishes this venue from its closest siblings

- **What FAccT is.** The **ACM** Conference on **Fairness, Accountability, and Transparency** — sociotechnical fairness/accountability of algorithmic systems.
- **vs AIES.** AIES (AAAI/ACM) is broader **AI-ethics-and-society**; FAccT centers on fairness, accountability, and transparency of real computational systems, across technical, legal, normative, and qualitative work.
- **Routing.** Method-only fairness can fit NeurIPS/ICML; FAccT rewards sociotechnical framing with accountability/transparency at the core.

## FAccT-specific routing detail

- Prefer FAccT when the contribution is fairness, accountability, transparency, governance, audit methodology, sociotechnical evaluation, or harm analysis for algorithmic systems.
- Route broader AI ethics and policy work to AIES, collaboration/social-platform studies to CSCW, and pure ML methods to ML venues unless accountability or fairness is central.
- FAccT evidence should specify stakeholders, harm model, data provenance, audit design, normative choices, and practical governance implications.

## Method & evidence bar

- For papers with a technical method, compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Where a method or model is the contribution, report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- For computational work, document data, compute, hyperparameters, model selection, and failure cases; for qualitative, legal, or normative work, make the sources, method, and argument explicit.
- For FAccT, the evidence must support the venue-specific signature: a responsible-AI paper whose claims are grounded in technical, empirical, legal, or normative analysis and in social context.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; do not overclaim or hide cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official author guide, newest edition: https://facctconference.org/2027/authorguide.html (call: https://facctconference.org/2027/cfp.html; FAccT 2027, Porto, June 21-24, 2027; rules verified 2026-12-28 in the FAccT depth pack's source map). The November 3, 2026 paper deadline has passed; deadlines moved about ten weeks earlier than in 2026.
- Verified for FAccT 2027 only:
  - Up to 14 single-column pages including figures and tables, references unlimited, plus one page for endmatter statements only.
  - A Generative AI Usage Statement is required in every submission, even when no AI was used; an Ethical Considerations statement should be included.
  - Mutually anonymous on OpenReview; decisions are Accept, Revise, or Reject. There is no separate rebuttal: the response goes in with the revision.
  - Archival or non-archival is chosen at abstract registration and cannot change; all authors must sign up to review.
- For the full workflow install `facct-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, revision and rebuttal format, and camera-ready requirements.
- Confirm the review workflow and portal: FAccT 2027 uses OpenReview; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at FAccT, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle responsible AI papers and explains the technical delta.
- [ ] The paper meets the current template and anonymity rules, and its endmatter holds the Generative AI Usage Statement.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A fairness metric or debiasing result with no affected people, setting, or accountability question behind it.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, length, anonymity (including links and endmatter), or concurrent-submission violations; the author guide names these as desk-reject grounds.
- A contribution framed for a neighboring field while giving FAccT reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: a fairness method without a social setting goes to an ML venue such as `neural-information-processing-systems`; a study of how people use a system to `acm-chi-conference-on-human-factors-in-computing-systems`; a study of groups or platforms to `acm-conference-on-computer-supported-cooperative-work-and-social-computing`. If the topic fits but the paper is not selected, `aaai-acm-conference-on-ai-ethics-and-society` is the closest broader venue. A law or social-science paper can also go to a journal in its own discipline.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Conference on Fairness, Accountability, and Transparency (FAccT)
[Contribution type] evaluation or audit / human experience / law and policy / normative / power and practice / system development
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author guide / deadline / format / anonymity / endmatter statements / AI-use / revision stage / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
