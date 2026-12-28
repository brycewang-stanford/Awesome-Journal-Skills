---
name: international-symposium-on-computer-architecture
description: Use when targeting International Symposium on Computer Architecture (ISCA) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for computer architecture.
---

# International Symposium on Computer Architecture (ISCA)

## Conference positioning

ISCA is the annual computer-architecture conference of ACM SIGARCH and the IEEE CS TCCA. It covers processor architecture, memory systems, accelerators, datacenters, and architecture evaluation. It rewards an architecture paper with rigorous simulation or hardware evidence and clear architectural insight. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ISCA / International Symposium on Computer Architecture as the target venue.
- A manuscript in processor architecture needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, resubmission-note, rebuttal/revision, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: processor architecture, memory systems, accelerators, datacenters, and architecture evaluation.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ISCA's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: evidence is weighed against ambition. The 2027 guidelines say that papers opening new areas "with less rigorous evaluation" are equally welcome, and they accept modeling, simulation, prototyping, and real-product evaluation.
- Contribution hook to foreground: a new idea or experimental result in computer architecture; the 2027 call "specifically seeks particularly forward-looking and novel submissions".
- Scope vocabulary to use naturally in the abstract and introduction: processor architecture, memory systems, accelerators, datacenters, and architecture evaluation.
- Official anchor domain: iscaconf.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ISCA when the paper is a flagship computer-architecture contribution with strong
  architectural insight, evaluation, and workload relevance.
- Compare HPCA for architecture on a different yearly cycle, MICRO for microarchitecture, ASPLOS for
  architecture/systems/PL crossovers, and SC for high-performance computing.

## What distinguishes this venue from its closest siblings

- **What ISCA is.** The **ACM SIGARCH + IEEE TCCA** flagship — a broad **computer-architecture** venue covering the full architecture agenda.
- **vs HPCA.** HPCA (IEEE) also takes a wide range of architecture topics, despite the name (its 2027 call says so); choose by cycle and community, not by whether the work is "high-performance".
- **Routing.** Route arch+OS+language co-design to ASPLOS and microarchitecture/implementation to MICRO.

## ISCA-specific routing detail

- Prefer ISCA when the paper targets the flagship computer-architecture community with processor, memory, accelerator, cache, interconnect, or architectural-method contributions.
- Compare HPCA for cycle/community fit, ASPLOS for architecture plus programming languages/OS, and SC when system-scale HPC deployment is the claim.
- ISCA evidence should make architecture novelty, workload representativeness, simulator/hardware credibility, design tradeoffs, and cross-benchmark robustness visible.

## Method & evidence bar

- Model the design far enough to measure it under realistic workloads: a validated simulator, RTL, an FPGA prototype, or real hardware, with the configuration stated.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks, and report the area, power, or timing cost of added hardware.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For ISCA, the evidence must support the venue-specific signature: an architecture paper with rigorous simulation or hardware evidence and clear architectural insight.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://iscaconf.org/isca2027/submit/callforpapers.php and https://iscaconf.org/isca2027/submit/guidelines.php (facts below from the `isca-skills` source map, verified 2026-12-27). Series page: https://iscaconf.org/
- **Edition status:** ISCA 2027 (54th, Atlanta, June 5-9, 2027, with FCRC) closed to main-track papers on November 16, 2026; rebuttal/revision runs February 16 - March 8, 2027. No ISCA 2028 call is published, so the bullets below are **2027** rules.
- **Length and format:** at most 11 pages excluding references, with any appendix inside the limit; ACM `sigconf` template (2026 used IEEE); every reference must list all authors.
- **Review:** double-blind, with a desk check before review. A paper already posted as a preprint needs a different title and a declaration on the form; one already reviewed and rejected, at ISCA or elsewhere, needs a change note. At most 8 main-track submissions per author, and each paper names a senior author as reserve reviewer unless exempt.
- **Cost:** no submission fee is stated; without ACM Open coverage the 2027 APC is $500 (ACM/SIG member) or $750 (non-member).
- For the full workflow install `isca-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, rebuttal/revision format, optional artifact evaluation after acceptance, and camera-ready requirements.
- Confirm the portal: HotCRP, with separate main and industry-track sites in 2027.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ISCA, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent ISCA, HPCA, MICRO, and ASPLOS papers and explains the technical delta.
- [ ] The paper passes the Phase 0 check (page limit with the appendix inside it, legible figure fonts, anonymized links, generative-AI disclosure), and every reference lists all its authors.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Microbenchmark-only evidence, or a simulated configuration that does not resemble a realistic machine.
- No comparison to the strongest published design, or no account of what added hardware costs.
- Performance gains with unclear workload representativeness.
- Breaches of the Phase 0 compliance check, or a resubmission without the required change note or without substantial improvement.
- A contribution framed for a neighboring field while giving ISCA reviewers too little technical or empirical substance.

## Re-routing decision

`ieee-international-symposium-on-high-performance-computer-architecture`, `ieee-acm-international-symposium-on-microarchitecture`, and `architectural-support-for-programming-languages-and-operating-systems` are peers: send a revised paper there for fit or timing, not because it fell short. Better fit elsewhere: `international-conference-for-high-performance-computing-networking-storage-and-analysis` for system-scale HPC, DAC (pack `dac-skills`) for design automation. For a narrower result, consider specialist venues without a profile here: ISPASS (performance analysis), IISWC (workload characterization), PACT (parallel architectures and compilers), or ICCD (computer design).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Symposium on Computer Architecture (ISCA)
[Contribution type] processor or memory design / accelerator / datacenter system / security / modeling or methodology / measurement / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / guidelines / track / deadline / format / anonymity / change note / AI-use / rebuttal and revision / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
