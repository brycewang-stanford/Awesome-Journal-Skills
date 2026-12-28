---
name: ieee-acm-international-symposium-on-microarchitecture
description: Use when targeting IEEE/ACM International Symposium on Microarchitecture (MICRO) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for microarchitecture.
---

# IEEE/ACM International Symposium on Microarchitecture (MICRO)

## Conference positioning

MICRO is the annual IEEE/ACM symposium on microarchitecture, covering processors, accelerators, memory hierarchy, performance, and hardware/software interface. It rewards a microarchitecture paper with careful methodology, baselines, and workload characterization. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names MICRO / IEEE/ACM International Symposium on Microarchitecture as the target venue.
- A manuscript in microarchitecture needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: microarchitecture, processors, accelerators, memory hierarchy, performance, and hardware/software interface.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to MICRO's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Track choice: MICRO 2026 added an Industry Track for "deep technical insights from real-world, production-focused architectural work", with its own review process. Consider it for production designs if the next call keeps it.
- Contribution hook to foreground: a new idea in microarchitecture. The 2026 guidelines also say that "papers that open new areas with less rigorous evaluation are equally welcome and especially encouraged", so state plainly whether the paper improves a known mechanism or opens an area.
- Scope vocabulary to use naturally in the abstract and introduction: microarchitecture, processors, accelerators, memory hierarchy, performance, and hardware/software interface.
- Official anchor domain: www.microarch.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is a microarchitectural mechanism or insight
  and the author can say why MICRO reviewers are its primary audience.
- Closest roster neighbors to compare before final routing: `architectural-support-for-programming-languages-and-operating-systems` (ASPLOS), `international-symposium-on-computer-architecture` (ISCA), `ieee-international-symposium-on-high-performance-computer-architecture` (HPCA), `international-conference-for-high-performance-computing-networking-storage-and-analysis` (SC). Break ties by contribution type, evidence shape, reviewer
  community, and the current official CFP from www.microarch.org.

## Method & evidence bar

- Scope test: the central mechanism must live below or across the ISA,
  core, cache, memory hierarchy, accelerator, interconnect, branch/prefetch,
  scheduling, or hardware/software co-design boundary. If the contribution is a
  deployed OS service, network protocol, or storage system with no new
  microarchitectural mechanism, route to OSDI/SOSP/NSDI/SIGCOMM instead.
- Model the mechanism far enough to measure it under realistic workloads: a validated simulator, RTL, an FPGA prototype, or real hardware, with the configuration stated.
- Use strong current baselines, sensitivity analyses, and workload characterization, and report the area, power, and timing cost of added hardware.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For MICRO, the evidence must support the venue-specific signature: a microarchitecture paper with careful methodology, baselines, and workload characterization.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a measured bottleneck or limitation and show why existing microarchitectural mechanisms do not remove it.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put every result reviewers need inside the main pages: the 2026 rules allowed no appendix.

## Official-cycle checklist

- Official call: https://www.microarch.org/micro59/submit/papers.php and https://www.microarch.org/micro59/submit/guidelines.php (MICRO 2026; taken from the MICRO depth pack's official source map, verified 2026-12-27).
- Verified essentials, MICRO 2026 (59th edition, Athens, October 31 - November 4, 2026), as of that date:
  - That cycle is over (papers were due April 7, 2026) and MICRO 2027 had not been announced; treat the rules below as the last published ones, not as 2027 rules.
  - At most 11 pages excluding references, no appendix, at least 9-point body text, page numbers required; every reference must list all authors ("et al." is grounds for rejection).
  - Double-blind with a rebuttal/revision window; the author list froze at the abstract deadline. The Industry Track was single-blind.
  - Artifact evaluation after acceptance was voluntary but opt-out: accepted papers were enrolled unless withdrawn. No generative-AI policy appeared in the 2026 guidelines.
- For the full workflow install `micro-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at MICRO, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent microarchitecture papers and explains the technical delta.
- [ ] The paper satisfies the current template, page, anonymity (including linked repositories), and full-author-list reference rules.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Microbenchmark-only evidence, or a simulated configuration that is neither close to a current machine nor justified.
- No comparison to the strongest published mechanism, or no account of hardware cost.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving MICRO reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere, at a similar bar: `international-symposium-on-computer-architecture` for broader architecture, `ieee-international-symposium-on-high-performance-computer-architecture` for high-performance systems, `architectural-support-for-programming-languages-and-operating-systems` when the compiler or OS shares the contribution, and `acm-symposium-on-operating-systems-principles` when it sits above the hardware.

Sound but narrower result: PACT or ICS for parallel and high-performance architecture, ISPASS for performance analysis, the journal ACM TACO for a fuller study, or IEEE Computer Architecture Letters for one early idea; none of these is in this bundle.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE/ACM International Symposium on Microarchitecture (MICRO)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / AI-use / rebuttal or revision / post-acceptance artifact evaluation / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
