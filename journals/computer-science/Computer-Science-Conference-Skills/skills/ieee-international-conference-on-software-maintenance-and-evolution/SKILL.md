---
name: ieee-international-conference-on-software-maintenance-and-evolution
description: Use when targeting IEEE International Conference on Software Maintenance and Evolution (ICSME) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for software maintenance.
---

# IEEE International Conference on Software Maintenance and Evolution (ICSME)

## Conference positioning

The IEEE International Conference on Software Maintenance and Evolution (ICSME) is the annual IEEE conference on how software is maintained and changed over time; 2027 is its 43rd edition. It rewards a maintenance/evolution paper with real repository evidence and actionable engineering insight. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICSME / IEEE International Conference on Software Maintenance and Evolution as the target venue.
- A manuscript in software maintenance needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: software maintenance, evolution, comprehension, refactoring, technical debt, and empirical SE.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICSME's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the 2027 call has every paper assessed on importance of contribution, originality, presentation, soundness, evaluation (where applicable), and comparison to related work; empirical studies and other evaluated work are also judged on replicability.
- Contribution hook to foreground: say which specific software-engineering goal the results serve and where they sit in the existing literature; the call requires both.
- Scope vocabulary to use naturally in the abstract and introduction: software maintenance, evolution, comprehension, refactoring, technical debt, and empirical SE.
- Official anchor domain: conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Route to ICSME when the contribution is about software maintenance and evolution over time:
  repositories, releases, technical debt, comprehension, refactoring, migration, and
  developer-facing maintenance decisions.
- Do not treat ICSME and SANER as interchangeable. SANER is stronger for analysis/reengineering tooling; ISSTA
  for testing and analysis of defects; ICSE/FSE/ASE for broader SE or automation claims.

## What distinguishes this venue from its closest siblings

- **What ICSME is.** The IEEE conference on **Software Maintenance and Evolution** — maintenance, comprehension, and evolution of deployed software.
- **vs SANER.** SANER leans **analysis/reengineering**; ICSME leans **maintenance/evolution practice** — overlapping siblings, route by community/cycle.
- **vs ICSE/FSE/MSR.** The SE flagships are ICSE/FSE; MSR is repository mining; ICSME is the maintenance-focused venue.

## ICSME-specific routing detail

- Prefer ICSME when the contribution is software maintenance and evolution: change impact, maintainability, refactoring, modernization, release engineering, technical debt, or maintenance practice.
- Route testing and analysis algorithms to ISSTA unless software evolution is the setting (the 2027 call lists regression testing), reverse-engineering and program-analysis tooling to SANER (the ICSME 2027 call lists both topics too, so either can fit), and general software-engineering papers to ICSE/FSE when maintenance is not the central frame.
- ICSME evidence should connect empirical results or tools to maintainers' workflows, project history, change costs, and long-term software quality.

## Method & evidence bar

- Use real programs, benchmarks, proofs, developer studies, or artifacts matched to the contribution type.
- For tools, report usability, scalability, false positives/negatives, and reproducible artifact details.
- For theory, provide precise definitions and complete proofs; for empirical SE, foreground validity threats.
- For ICSME, the evidence must support the venue-specific signature: a maintenance/evolution paper with real repository evidence and actionable engineering insight.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the software-engineering or language problem in terms of developer, program, proof, or runtime consequence.
- Keep examples small but nontrivial, then scale evidence to realistic code or formal benchmarks.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://conf.researchr.org/track/icsme-2027/icsme-2027-papers (depth-pack source map, verified 2026-11-23; re-read 2026-12-27); series page: https://conf.researchr.org/series/icsme
- Verified essentials for ICSME 2027 (Toronto, September 7-11, 2027), as of 2026-12-27:
  - Abstract due February 19 and paper February 26, 2027 (AoE); early decisions April 26, author response April 27-30, final notification May 25.
  - 10 pages including figures and appendices, plus up to 2 pages for references only, IEEEtran conference format; full papers only.
  - Double-anonymous review; the title must differ from any arXiv preprint.
  - Sharing data and replication packages is the default and not sharing must be justified (https://conf.researchr.org/attending/icsme-2027/open-science-policy); AI-generated content is disclosed under IEEE rules.
- For the full workflow install `icsme-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: EasyChair for ICSME 2027 (the link was still "TBD" on 2026-12-27). Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICSME, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle software maintenance papers and explains the technical delta.
- [ ] The title differs from any preprint, the paper is anonymous and within 10+2 pages, and a replication package is shared or its absence justified.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy examples with no evidence on real programs or benchmarks.
- Tool paper without artifact clarity or comparison to current systems.
- Empirical claims without validity analysis or reproducible data pipeline.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ICSME reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `international-conference-on-software-engineering` or `acm-international-conference-on-the-foundations-of-software-engineering` only when the claim reaches well beyond maintenance, not as a fallback for a weaker paper; `mining-software-repositories` when the data or mining method is the result; `ieee-international-conference-on-software-analysis-evolution-and-reengineering` for analysis and reengineering tools.
- **Smaller-scope options:** ICSME's own tracks for tool demonstrations, visions and emerging results, benchmarks and datasets, industry work, or registered reports. The same paper may not go to two ICSME tracks.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Software Maintenance and Evolution (ICSME)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / track / deadlines / format / anonymity and title / open-science policy / AI-use / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
