---
name: ieee-international-requirements-engineering-conference
description: Use when targeting IEEE International Requirements Engineering Conference (RE) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for requirements engineering.
---

# IEEE International Requirements Engineering Conference (RE)

## Conference positioning

IEEE International Requirements Engineering Conference (RE) is the annual IEEE conference on requirements engineering. It rewards a requirements paper with stakeholder, process, or modeling evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names RE / IEEE International Requirements Engineering Conference as the target venue.
- A manuscript in requirements engineering needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, data-availability, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: requirements engineering, elicitation, modeling, traceability, validation, and stakeholder-centered software work.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to RE's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Theme: the 2027 edition particularly encourages papers on "The Human Element in RE", meaning how skills, judgment, and teamwork change as people work with AI systems.
- Contribution the RE 2027 criteria ask for, in both paper categories: novelty, a clear and convincing potential impact on research and practice, soundness (stated research questions, threats to validity), and verifiability (shared data and software, replication guidance). Evaluation-focused papers are also asked whether the setting was representative.
- Scope vocabulary to use naturally in the abstract and introduction: requirements engineering, elicitation, modeling, traceability, validation, and stakeholder-centered software work.
- Official anchor domain: conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in requirements
  engineering and the author can say why RE reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing:
  `acm-ieee-international-conference-on-model-driven-engineering-languages-and-systems` (MODELS),
  `international-conference-on-software-engineering` (ICSE),
  `international-symposium-on-empirical-software-engineering-and-measurement` (ESEM). Break ties by
  contribution type, evidence shape, reviewer community, and the current official CFP from
  conf.researchr.org.

## What distinguishes this venue from its closest siblings

- **What RE is.** The **IEEE** International **Requirements Engineering** Conference — elicitation, specification, modeling, and validation of requirements.
- **vs ASE.** ASE is about **automated** software engineering broadly; bring requirements-specific contributions here.
- **vs ICSE/FSE.** The SE flagships absorb requirements work too; pick RE when the requirements-engineering community is the primary audience.

## RE-specific routing detail

- Prefer RE when the paper studies requirements: elicitation, specification, prioritization, traceability, stakeholder negotiation, compliance, validation, or requirements quality.
- Route automated program analysis/testing/repair to ASE and general SE process or empirical studies to ICSE/FSE when requirements are only background.
- RE evidence should show stakeholder context, artifact quality, requirements lifecycle position, traceability or validation method, and how the approach changes requirements practice.

## Method & evidence bar

- Use real requirements artifacts, public or industrial data, or studies with practitioners and stakeholders, matched to the contribution type.
- For tools, report usability, scalability, false positives/negatives, and reproducible artifact details.
- For theory, provide precise definitions and complete proofs; for empirical SE, foreground validity threats.
- For RE, the evidence must support the venue-specific signature: a requirements paper with stakeholder, process, or modeling evidence.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the requirements problem in terms of its consequence for stakeholders, analysts, developers, or the resulting system.
- Keep examples small but nontrivial, then scale evidence to realistic requirements documents, models, or projects.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://conf.researchr.org/track/RE-2027/RE-2027-papers (read 2026-12-27); series page: https://conf.researchr.org/series/RE
- Verified essentials for the RE 2027 Research Track (35th edition, Milan, August 23-27, 2027), as of that date:
  - Abstract due February 22 and paper March 1, 2027; notification May 14; camera-ready June 14.
  - 10 pages plus up to 2 pages for references, IEEE format; abstract at most 200 words covering context, objectives, methods, results and conclusions.
  - Double-blind; overlength, misformatted or non-anonymized papers are desk rejected.
  - Choose a category: solution-focused (a preliminary evaluation is enough) or evaluation-focused (an empirical study; replications welcome). Each has its own review criteria.
  - A Data Availability Statement at the end of the paper is mandatory; AI-generated content is disclosed in the acknowledgments (both from https://conf.researchr.org/attending/RE-2027/Conference+Policies).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Review workflow and portal: EasyChair for RE 2027. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at RE, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle requirements engineering papers and explains the technical delta.
- [ ] The PDF is anonymous, uses the IEEE format, is entered in the right category (solution- or evaluation-focused), and ends with a Data Availability Statement.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy requirements examples with no evaluation, not even the preliminary one expected of a solution-focused paper.
- Tool paper without artifact clarity or comparison to current systems.
- Empirical claims without validity analysis or reproducible data pipeline.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving RE reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-ieee-international-conference-on-model-driven-engineering-languages-and-systems` for modeling languages, `ieee-acm-international-conference-on-automated-software-engineering` for automation where requirements are only the input. ICSE and FSE take requirements work but are not easier.

**If the paper misses the RE Research Track bar:** RE's own RE@Next! and Industrial Innovation tracks, `international-symposium-on-empirical-software-engineering-and-measurement` for empirical studies, or REFSQ (no profile here), another conference dedicated to requirements engineering.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Requirements Engineering Conference (RE)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / data availability / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
