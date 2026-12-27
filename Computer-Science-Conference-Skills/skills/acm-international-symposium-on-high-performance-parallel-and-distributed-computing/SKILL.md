---
name: acm-international-symposium-on-high-performance-parallel-and-distributed-computing
description: Use when targeting ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for parallel/distributed computing.
---

# ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC)

## Conference positioning

ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC) is a top computer-science conference venue for parallel and distributed computing, cloud/HPC systems, scheduling, workflows, and data-intensive computing. It rewards a distributed/HPC paper with performance evidence across realistic distributed settings. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names HPDC / ACM International Symposium on High-Performance Parallel and Distributed Computing as the target venue.
- A manuscript in parallel and distributed computing needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: parallel and distributed computing, cloud/HPC systems, scheduling, workflows, and data-intensive computing.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to HPDC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat HPDC as a parallel/distributed computing venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: parallel and distributed computing, cloud/HPC systems, scheduling, workflows, and data-intensive computing.
- Distinctive fingerprint for reviewer calibration: parallel, distributed, computing, cloud, scheduling, workflows, data-intensive, venue-specific, contribution, hpdc.
- Official anchor domains: www.hpdc.org and hpdc.sci.utah.edu (series site and the 2027 edition). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to HPDC when the contribution is parallel or distributed computing infrastructure,
  scheduling, runtime, resource management, or high-performance distributed systems.
- Compare SC for flagship HPC, PPoPP for parallel programming, SIGMETRICS for performance
  modeling, and systems venues when OS/networking is central.

## What distinguishes this venue from its closest siblings

- **What HPDC is.** The **ACM** International Symposium on **High-Performance Parallel and Distributed Computing** — HPC, distributed runtimes, and large-scale computing.
- **Real neighbors.** SC (Supercomputing), PPoPP, and ICS — not security venues.
- **Routing.** HPC/distributed-computing systems here; parallel-programming models to PPoPP.

## HPDC-specific routing detail

- Prefer HPDC when the core claim is about distributed/HPC execution, scheduling, workflows, cloud/HPC resource management, data-intensive computing, or runtime behavior at scale.
- Route wireless/mobile threat-model papers to WiSec, performance-modeling methodology to SIGMETRICS, and broad OS/network architecture to OSDI/NSDI/SIGCOMM when those communities own the main claim.
- HPDC evidence should show scale, workload realism, and resource tradeoffs across distributed settings, not just single-node benchmark gains.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; systems reviewers look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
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
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: HotCRP, linked from the call.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at HPDC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle parallel/distributed computing papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving HPDC reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses HPDC's bar, compare against `international-conference-for-high-performance-computing-networking-storage-and-analysis` / `acm-sigplan-symposium-on-principles-and-practice-of-parallel-programming` / `usenix-symposium-on-operating-systems-design-and-implementation` / `usenix-symposium-on-networked-systems-design-and-implementation`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM International Symposium on High-Performance Parallel and Distributed Computing (HPDC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
