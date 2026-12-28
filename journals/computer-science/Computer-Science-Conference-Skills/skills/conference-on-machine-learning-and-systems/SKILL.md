---
name: conference-on-machine-learning-and-systems
description: Use when targeting Conference on Machine Learning and Systems (MLSys) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for ML systems.
---

# Conference on Machine Learning and Systems (MLSys)

## Conference positioning

The Conference on Machine Learning and Systems (MLSys) is an annual conference on systems for machine learning and machine learning for systems, with its own open proceedings (proceedings.mlsys.org). It rewards a paper where the systems contribution changes ML capability, cost, reliability, or deployment scale. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names MLSys / Conference on Machine Learning and Systems as the target venue.
- A manuscript in machine learning systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: machine learning systems, training/inference infrastructure, compilers, data systems, and hardware-aware ML.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to MLSys's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as systems builders for ML. Training, inference, compilers, accelerators, data pipelines, and deployment constraints must be measured, not only described.
- Contribution hook to foreground: Research-track papers are judged on novelty, quality, and impact together. Industrial-track papers need no new idea but must describe a real system, with its real-world impact and lessons learned (2027 call).
- Scope vocabulary to use naturally in the abstract and introduction: machine learning systems, training/inference infrastructure, compilers, data systems, and hardware-aware ML.
- Official anchor domain: mlsys.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Use this profile when the paper needs both halves: remove the ML workload, or the system, and
  the contribution should no longer stand.
- Closest roster neighbors to compare before final routing: `architectural-support-for-programming-languages-and-operating-systems` (ASPLOS),
  `usenix-symposium-on-operating-systems-design-and-implementation` (OSDI),
  `eurosys` (EuroSys), `usenix-annual-technical-conference` (now ACM SIGOPS ATC). Break ties by contribution type, evidence shape, reviewer community, and the
  current official CFP from mlsys.org.

## MLSys-specific routing detail

- Prefer MLSys when the contribution changes ML training, inference, serving, compiler/runtime behavior, data pipeline, hardware utilization, reliability, cost, or deployment scale.
- Route algorithmic ML without systems constraints to NeurIPS/ICML/ICLR.
- MLSys evidence should include system bottlenecks, throughput/latency/cost/reliability tradeoffs, and realistic ML workloads rather than only benchmark accuracy.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- For a Research-track paper, separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For MLSys, the evidence must support the venue-specific signature: a paper where the systems contribution changes ML capability, cost, reliability, or deployment scale.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://mlsys.org/2027/calls/papers (MLSys 2027; submissions closed October 30, 2026). Rules below come from the source map of the MLSys depth pack, verified 2026-12-27, which read the call in an archive snapshot of 2026-11-27. No MLSys 2028 call exists yet.
- Verified essentials, MLSys 2027 (Bellevue, June 21-25, 2027), as of that date:
  - Submission through OpenReview, double-blind; two-column MLSys style (not a USENIX, ACM or IEEE kit), up to 10 pages excluding references; appendices are uploaded separately and reviewers need not read them.
  - A paper already public on arXiv must use a different system name and title in the submission. An AI Usage Disclosure section after the references is mandatory and outside the page limit.
  - Research and Industrial tracks; for the Industrial track the first author and most authors must be from industry. A per-author quota applies (submissions over it are desk-rejected), at least one author per paper must sign up for reciprocal reviewing, and AI tools screen submissions and write one unscored review; artifact evaluation is voluntary and follows acceptance.
- For the full workflow install `mlsys-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at MLSys, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle ML systems papers and explains the technical delta.
- [ ] The PDF is anonymous (on the Industrial track only author names must be hidden), in the MLSys style, and within 10 pages plus references; the AI Usage Disclosure section is present, the system name and title differ from any public version, and the authors' submission count is within quota.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving MLSys reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `usenix-symposium-on-operating-systems-design-and-implementation` when the systems idea holds beyond ML; `architectural-support-for-programming-languages-and-operating-systems` for hardware/compiler co-design; `international-conference-for-high-performance-computing-networking-storage-and-analysis` (HPC for Machine Learning area) for scaling studies; `neural-information-processing-systems` when the learning method is the result.
- **Broader options:** `usenix-annual-technical-conference` (now ACM SIGOPS ATC) for practical systems work, IEEE IPDPS or ACM SoCC (no profiles in this bundle) for distributed-training or cloud-serving work, or an ML-systems workshop for early results.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Conference on Machine Learning and Systems (MLSys)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track eligibility / deadline / format / anonymity / AI Usage Disclosure / author quota / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
