---
name: ieee-international-symposium-on-high-performance-computer-architecture
description: Use when targeting IEEE International Symposium on High-Performance Computer Architecture (HPCA) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer architecture.
---

# IEEE International Symposium on High-Performance Computer Architecture (HPCA)

## Conference positioning

IEEE International Symposium on High-Performance Computer Architecture (HPCA) is an annual IEEE symposium on computer architecture, from processors, memory, and interconnects to accelerators and datacenter systems. It rewards an architecture paper centered on performance, efficiency, and validated design tradeoffs. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names HPCA / IEEE International Symposium on High-Performance Computer Architecture as the target venue.
- A manuscript in high-performance architecture needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: high-performance architecture, accelerators, memory systems, interconnects, and datacenter hardware.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to HPCA's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the 2027 committee set no target acceptance rate and says it judges each paper on its own merits. Work by industry authors on industrial products or processes has a separate Industry Track and call.
- Contribution hook to foreground: say whether the paper builds on significant past work, where a strong evaluation is valued, or opens a new area, where the 2027 call especially encourages papers even with less rigorous evaluation.
- Scope vocabulary to use naturally in the abstract and introduction: high-performance architecture, accelerators, memory systems, interconnects, and datacenter hardware.
- Official anchor domain: hpca-conf.org for the series; the HPCA 2027 call is on conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to HPCA when the contribution is high-performance computer architecture,
  microarchitecture, memory systems, accelerators, or architecture evaluation.
- Compare ISCA for computer architecture at large, MICRO for microarchitecture depth, ASPLOS for
  architecture/systems/PL intersections, and SC for HPC systems.

## What distinguishes this venue from its closest siblings

- **What HPCA is.** The **IEEE** International Symposium on **High-Performance Computer Architecture** — microarchitecture, memory systems, accelerators, and performance.
- **vs ISCA.** ISCA (ACM SIGARCH + IEEE TCCA) has much the same scope: the HPCA 2027 call also covers a wide range of computer architecture topics. Choose by cycle and community, not by whether the work is "high-performance".
- **Routing.** Send architecture+OS+language co-design to ASPLOS and microarchitecture-implementation work to MICRO; HPCA takes architecture contributions of any kind, with evidence for the performance, efficiency, or other tradeoff they claim.

## HPCA-specific routing detail

- Prefer HPCA when the contribution is high-performance computer architecture: microarchitecture, memory hierarchy, accelerators, processor design, architectural simulation, or hardware/software co-design.
- HPCA evidence should include architecture model, workloads, simulator or hardware validation, performance/energy/area tradeoffs, and sensitivity analysis.

## Method & evidence bar

- Evaluate the core design with a model, simulator, prototype, or real hardware suited to the claim, under realistic workloads. The HPCA 2027 call accepts all of these.
- Use appropriate baselines, sensitivity analyses, and workload characterization; check for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://conf.researchr.org/track/hpca-2027/hpca-2027-main-conference (depth-pack source map, verified 2026-12-27); series home: https://hpca-conf.org/
- Verified essentials for HPCA 2027 (33rd edition, Salt Lake City, March 20-24, 2027), as of 2026-12-27; submission closed on July 31, 2026 and no HPCA 2028 call was found:
  - 11 pages of two-column text excluding references; every reference must list all authors, and papers that do not comply are rejected.
  - Double-blind, with one combined revision/rebuttal window. A paper already on arXiv must change its title for HPCA.
  - Title and author list are fixed at registration, one week before the paper deadline.
  - AI-generated content is disclosed in the acknowledgments and in an "AI use" appendix outside the page limit. Artifact evaluation is voluntary, after acceptance, with IEEE badges.
- For the full workflow install `hpca-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: HotCRP for HPCA 2027. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at HPCA, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle computer architecture papers and explains the technical delta.
- [ ] The paper meets the current rules; for 2027: 11 pages plus references, all authors listed in every reference, double-blind, an "AI use" appendix where needed, and, unless the paper is exempt, a senior author named for possible review duty.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Microbenchmark-only evidence for a claim about whole-system or application performance.
- For a proposed design, no comparison to a strong baseline or no account of area, power, and complexity cost.
- Performance gains with unclear workload representativeness.
- References shortened with "et al.", a title, author list, or conflict list that no longer matches the registration, or formatting, anonymity, and dual-submission violations.
- A contribution framed for a neighboring field while giving HPCA reviewers too little technical or empirical substance.

## Re-routing decision

Peers, for fit or timing rather than as a fallback: `international-symposium-on-computer-architecture` for architecture at large, `ieee-acm-international-symposium-on-microarchitecture` for microarchitecture, `architectural-support-for-programming-languages-and-operating-systems` when the idea spans architecture, languages, and operating systems.

After a rejection for scope or significance, look at more specialized venues: `acm-international-symposium-on-high-performance-parallel-and-distributed-computing` for parallel and distributed systems, or, without a profile here, ISPASS (performance analysis), IISWC (workload characterization), PACT (parallel architectures and compilation), and ICCD (computer design). A compact idea fits IEEE Computer Architecture Letters.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Symposium on High-Performance Computer Architecture (HPCA)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / registration and paper deadlines / format / anonymity and arXiv title / AI-use appendix / revision and rebuttal / artifact evaluation / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
