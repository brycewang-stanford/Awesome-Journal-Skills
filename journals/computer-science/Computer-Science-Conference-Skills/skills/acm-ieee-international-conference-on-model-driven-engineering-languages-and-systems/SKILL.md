---
name: acm-ieee-international-conference-on-model-driven-engineering-languages-and-systems
description: Use when targeting ACM/IEEE International Conference on Model Driven Engineering Languages and Systems (MODELS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for model-driven engineering.
---

# ACM/IEEE International Conference on Model Driven Engineering Languages and Systems (MODELS)

## Conference positioning

ACM/IEEE International Conference on Model Driven Engineering Languages and Systems (MODELS) is the annual conference on modeling languages and model-driven engineering of software and systems, supported by ACM SIGSOFT and IEEE TCSE. It rewards a modeling paper where language semantics, tooling, and engineering use case are all credible. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names MODELS / ACM/IEEE International Conference on Model Driven Engineering Languages and Systems as the target venue.
- A manuscript in model-driven engineering needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: model-driven engineering, modeling languages, transformations, DSLs, and software/system models.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to MODELS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Choose the track before framing the paper. Foundations papers are scored on originality, soundness, relevance, significance, strength of validation, presentation, and related work; Practice papers primarily on the potential impact of their findings.
- Contribution the MODELS 2027 call asks for: in Foundations, innovative modeling or MDE research that states explicitly what is new against prior work; in Practice, original lessons or insights, even when the application itself is not original.
- Scope vocabulary to use naturally in the abstract and introduction: model-driven engineering, modeling languages, transformations, DSLs, and software/system models.
- Official anchor domain: conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in model-driven
  engineering and the author can say why MODELS reviewers are the primary audience, not merely
  a convenient deadline.
- Closest roster neighbors to compare before final routing: `international-conference-on-software-engineering` (ICSE),
  `ieee-acm-international-conference-on-automated-software-engineering` (ASE),
  `ieee-international-requirements-engineering-conference` (RE).
  Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from conf.researchr.org.

## What distinguishes this venue from its closest siblings

- **What MODELS is.** The **ACM/IEEE** conference on **Model-Driven Engineering Languages and Systems** — modeling languages, transformations, MDE.
- **Real neighbors.** ICSE / FSE / ASE (software engineering) and SLE (language engineering).
- **Routing.** MDE/modeling here; general SE to ICSE/FSE.

## MODELS-specific routing detail

- Prefer MODELS when the contribution is a modeling language, metamodel, transformation, DSL, model analysis, code generation, or model-based engineering workflow with credible semantics and tooling.
- Route general software-engineering studies to ICSE/FSE, automation without a modeling contribution to ASE, and requirements modeling to RE.
- The paper should show that models are the engineering abstraction under study, not merely diagrams used to explain some other method.

## Method & evidence bar

- Validate results by formal proof, rigorous demonstration (case study, simulation), or empirical evaluation (controlled experiment, survey); the MODELS 2027 Foundations Track asks for one of these.
- For the Practice Track, describe the context of the MBE application, its efficacy (ideally against alternatives) and the lessons learned; negative results need a discussion of causes.
- For a MODELS paper on a language or tool, the evidence must support the venue-specific signature: a modeling paper where language semantics, tooling, and engineering use case are all credible.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable modeling idea: language, semantics, transformation, method, tool, or empirical finding.
- Separate main claims from exploratory results, and avoid overclaiming beyond the validation.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official research-papers call, MODELS 2027 (Budapest, 26 September - 1 October 2027): https://conf.researchr.org/track/models-2027/models-2027-research-papers (read 2026-12-27; series page https://conf.researchr.org/series/models).
- Verified essentials, MODELS 2027, as of that date:
  - Abstract March 12, paper March 19, 2027 (AoE, no extensions); author responses May 19-21 (offered only to submissions with enough support to be potentially accepted); notification June 11, 2027.
  - Two tracks: Foundations (double-anonymous review) and Practice (single-anonymous, authors named).
  - Both tracks: at most 10 pages of main text including figures, tables and appendices, plus 2 pages of references only. Extra pages cannot be bought. For Foundations papers the limit applies to the final non-anonymous version, so leave room for the author block.
  - IEEE two-column conference format; the proceedings are published by IEEE (support comes from ACM SIGSOFT and IEEE TCSE). Artifact evaluation is optional, after acceptance.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Portal: EasyChair for MODELS 2027 (`easychair.org/conferences/?conf=models2027`).
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at MODELS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle model-driven engineering papers and explains the technical delta.
- [ ] The paper is in the IEEE format and matches its track: anonymous for Foundations, authors named for Practice.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A modeling language, transformation or tool presented without validation or a clear statement of novelty.
- Exceeding the page limit or violating the IEEE format, which the call desk-rejects without review.
- Hallucinated references or content, which MODELS 2027 says it actively screens for.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving MODELS reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `ieee-international-requirements-engineering-conference` for requirements models, `ieee-acm-international-conference-on-automated-software-engineering` for tooling where models are incidental, SLE (no profile here) for language engineering. ICSE and FSE are broader but not easier.

**If a modeling paper misses the Foundations bar:** recast it for the Practice Track when it has a real application and lessons learned, look at `ieee-international-conference-on-software-analysis-evolution-and-reengineering` for reverse engineering or evolution of models, or start with a MODELS workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM/IEEE International Conference on Model Driven Engineering Languages and Systems (MODELS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
