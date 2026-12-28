---
name: architectural-support-for-programming-languages-and-operating-systems
description: Use when targeting ACM International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for architecture/systems/PL.
---

# ACM International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS)

## Conference positioning

ACM International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS) is the annual ACM conference on multidisciplinary computer-systems research spanning hardware, software, and their interaction. It rewards a substantive advance in architecture, operating systems, or programming languages, and above all a cross-layer paper where evidence from several of them reinforces the claim. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ASPLOS / ACM International Conference on Architectural Support for Programming Languages and Operating Systems as the target venue.
- A manuscript in computer architecture needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: computer architecture, operating systems, programming languages, compilers, and cross-layer systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ASPLOS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: The first round reads only the first two pages. They must stand alone and show which discipline the work advances, and how.
- Contribution the 2027 call asks for: a substantive advance in at least one of four "pillars": computer architecture, operating systems, programming languages, or an entirely new domain tied to them. Work that advances several fits best; single-pillar work is welcome when its results are a breakthrough. Advances in other fields do not count toward acceptance.
- Scope vocabulary to use naturally in the abstract and introduction: computer architecture, operating systems, programming languages, compilers, and cross-layer systems.
- Official anchor domain: www.asplos-conference.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the paper advances architecture, operating systems, or programming
  languages, and the author can say why reviewers from the other two should care.
- Closest roster neighbors to compare before final routing: `international-symposium-on-computer-architecture`
  (ISCA), `ieee-acm-international-symposium-on-microarchitecture` (MICRO),
  `acm-sigplan-conference-on-programming-language-design-and-implementation` (PLDI),
  `usenix-symposium-on-operating-systems-design-and-implementation` (OSDI). Break ties by where the main
  insight lies and by the current official CFP from www.asplos-conference.org.

## ASPLOS-specific routing detail

- Prefer ASPLOS when the contribution crosses architecture, programming languages, compilers, runtimes, and operating systems rather than living cleanly in one silo.
- Route pure architecture to ISCA/HPCA, pure PL/compiler language design to PLDI/POPL, OS systems to SOSP/OSDI, and HPC-scale systems to SC when those communities own the main claim. ASPLOS still welcomes a single-pillar paper with a breakthrough result.
- ASPLOS evidence should expose the mechanism, implementation, workloads, hardware/software assumptions, and, for cross-layer work, why joint architecture/PL/OS reasoning is necessary.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers: https://www.asplos-conference.org/asplos2027/cfp/ (ASPLOS 2027, Heraklion, Crete, April 11-15, 2027). Source: the `asplos-skills` depth pack's official source map, verified 2026-12-27.
- Verified essentials, as of that date:
  - Both ASPLOS 2027 deadlines (April 15 and September 9, 2026) have passed and no ASPLOS 2028 call was published; the rules below are 2027 rules.
  - Length: 11 pages of single-spaced two-column text including figures, tables and footnotes; references and appendices are outside the count. Template: `[sigplan,anonymous,review,nonacm]{acmart}`.
  - Review: double-blind, starting with a rapid round that considers only the first two pages. Papers rejected in one cycle may not go to the next (a paper withdrawn after its reviews are released counts as rejected, and there the call says the next two cycles), and an author may have at most 4 submissions per cycle.
  - Generative-AI use must be disclosed in the paper; without ACM Open coverage the 2027 APC is $500 (ACM/SIG member) or $750 (non-member).
- For the full workflow install `asplos-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: HotCRP, one site per submission cycle, with the ACM `acmart` template and voluntary post-acceptance artifact evaluation.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ASPLOS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle architecture/systems/PL papers and explains the technical delta.
- [ ] The PDF is anonymous and uses the call's `acmart` options, generative-AI use is disclosed, and what has and has not been implemented is stated.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ASPLOS reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere (peers, not fallbacks):** `international-symposium-on-computer-architecture`, `ieee-acm-international-symposium-on-microarchitecture`, or `ieee-international-symposium-on-high-performance-computer-architecture` for architecture; `acm-sigplan-conference-on-programming-language-design-and-implementation` for compilers and languages; `acm-symposium-on-operating-systems-principles` or `usenix-symposium-on-operating-systems-design-and-implementation` for operating systems.

**If the paper misses ASPLOS's bar:** `usenix-annual-technical-conference` (now run by ACM SIGOPS) for practical systems work, `acm-international-symposium-on-high-performance-parallel-and-distributed-computing` for parallel and distributed systems, or PACT and CGO (no profiles here) for parallel architecture and code generation.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
