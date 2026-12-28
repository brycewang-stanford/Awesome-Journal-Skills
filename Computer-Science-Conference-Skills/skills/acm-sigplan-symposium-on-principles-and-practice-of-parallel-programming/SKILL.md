---
name: acm-sigplan-symposium-on-principles-and-practice-of-parallel-programming
description: Use when targeting ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming (PPoPP) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for parallel programming.
---

# ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming (PPoPP)

## Conference positioning

PPoPP is ACM SIGPLAN's annual symposium on parallel and performance programming, held in 2027 together with HPCA, CGO, and CC. It covers parallel programming models, compilers, runtimes, synchronization, and multicore/GPU systems. It rewards a parallel-programming paper with language/runtime insight and quantitative scaling evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names PPoPP / ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming as the target venue.
- A manuscript in parallel programming models needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: parallel programming models, compilers, runtimes, synchronization, and multicore/GPU systems. The 2027 call also lists parallel algorithms, concurrent data structures, theory and models, and formal analysis and verification.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to PPoPP's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: ask whether parallelism is the point or only the setting. If a complete paper remains once the concurrency and scaling story is removed, it belongs at a compiler, language, or architecture venue.
- Contribution hook to foreground: why the problem matters, how the work compares with the existing body of work, and an explicit, precise statement of contributions and results. Experience papers must show general principles or new insights; submissions are judged on technical merit and accessibility.
- Official anchor: each edition has its own site (ppopp27.sigplan.org for 2027), listed on the conf.researchr.org series page. Quote annual rules only after opening the current call.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in parallel
  programming and the author can say why PPoPP reviewers are the primary audience, not merely
  a convenient deadline.
- Closest roster neighbors to compare before final routing:
  `ieee-international-symposium-on-high-performance-computer-architecture` (HPCA),
  `international-conference-for-high-performance-computing-networking-storage-and-analysis` (SC),
  `acm-international-symposium-on-high-performance-parallel-and-distributed-computing` (HPDC),
  `acm-sigplan-conference-on-programming-language-design-and-implementation` (PLDI). Break ties by contribution type, evidence shape, reviewer community, and the
  current official CFP.

## What distinguishes this venue from its closest siblings

- **What PPoPP is.** Parallel programming models, runtimes, and concurrency, with both correctness and measured scaling in view.
- **Real neighbors.** SC, HPDC, ICS (HPC) and PLDI (PL).
- **Routing.** Parallel-programming abstractions here; HPC systems to SC/HPDC.

## PPoPP-specific routing detail

- Prefer PPoPP when the novelty is a parallel programming abstraction, compiler/runtime mechanism, synchronization protocol, memory model, scheduler, or multicore/GPU programming insight.
- Route large-scale distributed/HPC infrastructure to HPDC/SC when programming abstraction is not central.
- PPoPP evidence should expose programmability, correctness or semantics, scaling, workload diversity, and why the abstraction changes how parallel software is written.

## Method & evidence bar

- For a system, compiler, or runtime paper, build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- For algorithm, theory, or verification papers, give precise statements and proofs, and say how the result relates to practice, as the 2027 call asks of papers on foundations; a purely theoretical bound fits a parallel-algorithms theory venue such as SPAA (no profile here) better.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For PPoPP, the evidence must support the venue-specific signature: a parallel-programming paper with language/runtime insight and quantitative scaling evidence, or proofs where the contribution is foundational.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the supplement (PPoPP 2027 allows no appendices, and reviewers need not open supplementary material); reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://ppopp27.sigplan.org/track/PPoPP-2027-papers (depth-pack source map, verified 2026-12-27); series home: https://conf.researchr.org/series/PPoPP
- Verified essentials, as of 2026-12-27:
  - PPoPP 2027 (Salt Lake City, March 20-24, 2027, with HPCA/CGO/CC) is the newest published call; its single deadline, August 3, 2026, has passed. No PPoPP 2028 call was found.
  - At most 10 pages of text and figures excluding references, two-column `acmart` `sigplan` at 10 pt; abstract 100-400 words; appendices are not allowed, supplementary PDF or ZIP is optional.
  - Double-blind with author response; the author list is fixed at submission.
  - Generative-AI use must be disclosed in the Acknowledgments section.
- For the full workflow install `ppopp-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: HotCRP; artifact evaluation is optional, after acceptance, and run by a PPoPP committee separate from CGO's. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at PPoPP, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle parallel programming papers and explains the technical delta.
- [ ] The paper satisfies the current template, page-limit, anonymity, and AI-disclosure requirements, and has no appendix; artifact evaluation comes only after acceptance.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving PPoPP reviewers too little technical or empirical substance.

## Re-routing decision

PPoPP 2027 automatically considers every paper not accepted for a regular talk for a poster; accepted posters get a two-page summary in the proceedings.

Better fit elsewhere: `acm-sigplan-conference-on-programming-language-design-and-implementation` (language or compiler contribution), `architectural-support-for-programming-languages-and-operating-systems` (hardware/software interface), `international-conference-for-high-performance-computing-networking-storage-and-analysis` or `acm-international-symposium-on-high-performance-parallel-and-distributed-computing` (HPC systems and applications). For solid parallel-computing work with a narrower lesson, look at the broader IPDPS, ICPP, or Euro-Par (no profiles here).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming (PPoPP)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / author response / artifact evaluation / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
