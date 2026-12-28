---
name: usenix-conference-on-file-and-storage-technologies
description: Use when targeting USENIX Conference on File and Storage Technologies (FAST) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for storage systems.
---

# USENIX Conference on File and Storage Technologies (FAST)

## Conference positioning

The USENIX Conference on File and Storage Technologies (FAST) is the annual USENIX conference on storage systems: storage, file systems, memory/storage hierarchy, reliability, and data-intensive systems. It rewards a storage paper with realistic workloads, fault model, and performance/reliability tradeoff analysis. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names FAST / USENIX Conference on File and Storage Technologies as the target venue.
- A manuscript in storage needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: storage, file systems, memory/storage hierarchy, reliability, and data-intensive systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to FAST's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: papers are judged on technical merit, significance, relevance, and presentation. A deployed-systems paper is read for lessons from production and "need not present new ideas or results", so choose the category before framing the claim (FAST '28 call).
- Contribution hook to foreground: a significant storage problem, a compelling solution, its benefits and drawbacks, and a clear statement of the advance beyond previous work.
- Scope vocabulary to use naturally in the abstract and introduction: storage, file systems, memory/storage hierarchy, reliability, and data-intensive systems.
- Official anchor domain: www.usenix.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Use this profile when a storage specialist would call the main lesson a storage lesson: how data
  is laid out, written, cached, kept durable, or kept consistent.
- Closest roster neighbors to compare before final routing: `eurosys` (EuroSys),
  `usenix-annual-technical-conference` (now ACM SIGOPS ATC), and, for memory-hierarchy work,
  `architectural-support-for-programming-languages-and-operating-systems` (ASPLOS) or
  `international-symposium-on-computer-architecture` (ISCA).

## What distinguishes this venue from its closest siblings

- **What FAST is.** The **USENIX** Conference on **File and Storage Technologies** — storage systems, file systems, and persistence.
- **Real neighbors.** OSDI / NSDI / EuroSys / ATC (systems family; ATC is run by ACM SIGOPS since USENIX ended its own after 2025).
- **Routing.** Storage/file-system contributions here; networked systems to NSDI, OS to OSDI/SOSP.

## FAST-specific routing detail

- Prefer FAST when the contribution is about file systems, storage stacks, persistence, memory/storage hierarchy, reliability, durability, fault recovery, or storage workload behavior.
- Route broad OS or networked systems to OSDI/SOSP/NSDI.
- FAST evidence should include realistic storage workloads, failure or crash-consistency model, durability/reliability tradeoffs, and comparison to mature storage baselines.

## Method & evidence bar

- Build the artifact or prototype far enough that the core design can be measured under realistic workloads.
- Use appropriate baselines, sensitivity analyses, and workload characterization; look for hidden bottlenecks.
- Separate engineering effort from research contribution: name the abstraction, mechanism, or tradeoff.
- For FAST, the evidence must support the venue-specific signature: a storage paper with realistic workloads, fault model, and performance/reliability tradeoff analysis.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Start from a systems pain point and show why existing abstractions fail.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://www.usenix.org/conference/fast28/call-for-papers (FAST '28, Seattle, February 28 - March 1, 2028; a **preliminary** call, verified 2026-12-27 in the FAST depth pack's source map).
- Verified for FAST '28; reopen the page, since a preliminary call can change:
  - Two deadlines: Spring **March 16, 2027** and Fall **September 7, 2027** (AoE), with no separate abstract deadline. A Spring paper may get a one-shot revision for the Fall; a Spring reject may not return that Fall.
  - Long papers up to 12 pages and short up to 6, excluding references; the limit covers the complete submission, and optional supplemental material goes in one separate PDF that reviewers need not read. Titles of short papers start "Short Paper: " and of deployed systems "Deployed System: ".
  - Double-blind; author response up to 1000 words; at most 4 submissions per author. Using AI to write an entire section is a violation.
  - USENIX open access; USENIX does not charge authors to publish (https://www.usenix.org/supporter-program). Accepted papers must be presented in person.
- For the full workflow install `fast-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: the FAST '28 submission form was not yet open on 2026-12-27; FAST '27 used USENIX HotCRP with one site per deadline, and ran artifact evaluation separately after acceptance.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at FAST, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle storage systems papers and explains the technical delta.
- [ ] The paper is anonymized (supplement included), within the limit for its category, and carries the "Short Paper: " or "Deployed System: " prefix if it applies.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy implementation or microbenchmark-only evidence for a systems claim.
- No comparison to mature systems or no explanation of deployment constraints.
- Performance gains with unclear workload representativeness.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- An early-stage idea sent as a short paper; the FAST '28 call wants short papers complete and evaluated.

## Re-routing decision

- **Better fit elsewhere (not easier):** `usenix-symposium-on-operating-systems-design-and-implementation`, `eurosys`, or `usenix-annual-technical-conference` (now the ACM SIGOPS ATC) when the lesson is about systems in general; `international-conference-on-very-large-data-bases` when the contribution is a database storage engine.
- **Smaller or longer formats:** HotStorage for work in progress, MSST or SYSTOR for solid storage engineering, ACM Transactions on Storage for a study too long for the page limit (none has a profile here).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] USENIX Conference on File and Storage Technologies (FAST)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
