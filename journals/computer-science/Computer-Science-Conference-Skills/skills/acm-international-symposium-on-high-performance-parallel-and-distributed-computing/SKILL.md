---
name: acm-international-symposium-on-high-performance-parallel-and-distributed-computing
description: Use when targeting ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for parallel/distributed computing.
---

# ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC)

## Conference positioning

The ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC) is ACM's annual conference on the design, implementation, evaluation, and use of parallel and distributed systems for high-end computing. It rewards a distributed/HPC paper with performance evidence across realistic distributed settings. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names HPDC / ACM International Symposium on High-Performance Parallel and Distributed Computing as the target venue.
- A manuscript in parallel and distributed computing needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, paper-type, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: parallel and distributed computing, cloud/HPC systems, scheduling, workflows, and data-intensive computing.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to HPDC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the introduction must make an explicit case for relevance to parallel and distributed computing, including a "Relevance to HPDC Community" item; an AI paper that does not explain that connection may be rejected at early screening (2027 call).
- Contribution hook to foreground: for a Regular paper, a new research idea backed by experimental implementation; these are judged primarily on novelty, scientific value, and rigor of evaluation.
- Scope vocabulary to use naturally in the abstract and introduction: parallel and distributed computing, cloud/HPC systems, scheduling, workflows, and data-intensive computing.
- Official anchor domains: www.hpdc.org and hpdc.sci.utah.edu (series site and the 2027 edition). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Route to HPDC when the contribution is parallel or distributed computing infrastructure,
  scheduling, runtime, resource management, or high-performance distributed systems.
- Compare SC for work on supercomputing practice and scale, PPoPP for parallel programming, SIGMETRICS for performance
  modeling, and systems venues when OS/networking is central.

## What distinguishes this venue from its closest siblings

- **What HPDC is.** The **ACM** International Symposium on **High-Performance Parallel and Distributed Computing** — HPC, distributed runtimes, and large-scale computing.
- **Real neighbors.** SC (Supercomputing), PPoPP, and ICS.
- **Routing.** HPC/distributed-computing systems here; parallel-programming models to PPoPP.

## HPDC-specific routing detail

- Prefer HPDC when the core claim is about distributed/HPC execution, scheduling, workflows, cloud/HPC resource management, data-intensive computing, or runtime behavior at scale.
- Route performance-modeling methodology to SIGMETRICS, and broad OS/network architecture to OSDI/NSDI/SIGCOMM when those communities own the main claim.
- HPDC evidence should show scale, workload realism, and resource tradeoffs across distributed settings, not just single-node benchmark gains.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- For a Regular paper, separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff. A Tools, Data, and Operational Experience paper is judged mainly on usefulness, maturity, adoption, and impact; novelty of the underlying ideas is not required, but the paper must offer new insights or capabilities (HPDC 2027 call).
- For HPDC, the evidence must support the venue-specific signature: a distributed/HPC paper with performance evidence across realistic distributed settings.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://hpdc.sci.utah.edu/2027/calls-cfp.html (read 2026-12-27; https://www.hpdc.org/ did not respond that day). HPDC 2027 is the 36th edition, June 7-10, 2027, Atlanta, within FCRC 2027.
- **Dates (AoE):** abstract registration January 11, 2027; paper January 18, 2027 (firm); notification March 30, 2027.
- **Length and format:** at most 11 pages excluding references, ACM `sigconf`, strictly enforced; title, abstract, and introduction must fit within the first two pages, because the PC may screen fit on those alone if submission volume is high. The introduction must argue relevance to the HPDC community. Optional anonymous Artifact Description appendix of up to two pages.
- **Review:** dual-anonymous, with **no rebuttal phase**. The last line of the title states the paper type: Regular, or Tools, Data, and Operational Experience.
- Generative-AI use must be disclosed under ACM policy; the author list is frozen after acceptance. ACM Open covers the APC for participating institutions; otherwise the 2027 rate is $500 (ACM/SIG member) or $750 (non-member).
- Re-check for a new cycle: deadlines, page limit, two-page introduction rule, paper-type line, anonymity and arXiv policy, AI-use policy, and camera-ready rules. HPDC 2027 runs no artifact evaluation and awards no badges; public artifacts are encouraged.
- Confirm the portal: HotCRP, linked from the call.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at HPDC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle parallel/distributed computing papers and explains the technical delta.
- [ ] The paper-type line is in the title, the introduction ends within two pages, and any Artifact Description appendix and its links are anonymous.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving HPDC reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `international-conference-for-high-performance-computing-networking-storage-and-analysis` for HPC applications and supercomputing practice; `acm-sigplan-symposium-on-principles-and-practice-of-parallel-programming` for programming models, compilers, and concurrency; `acm-sigmetrics` for performance theory and modeling.
- **Broader options for a solid but less novel paper:** IEEE IPDPS, IEEE CLUSTER, or ICPP (no profiles in this bundle). A mature open tool, dataset, or production experience may instead suit HPDC's second paper type, which cannot be changed after the deadline.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / paper type / deadlines / format / anonymity / AI-use / AD appendix / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
