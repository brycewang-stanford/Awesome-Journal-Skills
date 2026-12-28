---
name: international-symposium-on-empirical-software-engineering-and-measurement
description: Use when targeting International Symposium on Empirical Software Engineering and Measurement (ESEM) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for empirical software engineering.
---

# International Symposium on Empirical Software Engineering and Measurement (ESEM)

## Conference positioning

ESEM is the annual symposium on empirical software engineering and measurement, held within the Empirical Software Engineering International Week (ESEIW) and published in Dagstuhl LIPIcs since 2026. It rewards an empirical SE paper where study design, validity, and measurement are the main bar. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ESEM / International Symposium on Empirical Software Engineering and Measurement as the target venue.
- A manuscript in empirical SE needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs a study-design, validity, anonymity, Data Availability, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: empirical SE, measurement, experiments, qualitative methods, surveys, and evidence synthesis.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ESEM's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Negative results are welcome when the hypotheses were well motivated and the analysis is deep. Work that is not yet fully developed belongs in the Emerging Results, Vision, and Reflection Papers or Registered Reports track.
- The 2026 call puts strong emphasis on methodology and on assessing the validity of the contribution: position the paper by its research method against established empirical software-engineering frameworks.
- Scope vocabulary to use naturally in the abstract and introduction: empirical SE, measurement, experiments, qualitative methods, surveys, and evidence synthesis.
- Official anchor domain: conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in empirical
  software engineering and the author can say why ESEM reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `mining-software-repositories`
  (MSR), `ieee-international-conference-on-software-analysis-evolution-and-reengineering`
  (SANER), `international-conference-on-software-engineering` (ICSE),
  `acm-international-conference-on-the-foundations-of-software-engineering` (FSE). Break ties by contribution
  type, evidence shape, reviewer community, and the current official CFP from
  conf.researchr.org.

## ESEM-specific routing detail

- Prefer ESEM when the contribution is the empirical design: measurement validity, replicated evidence, developer behavior, software-process inference, qualitative coding, survey methodology, benchmark construction, or evidence synthesis.
- When the novelty is a system or technique itself, use a venue for that kind of system; a study of how developers build or use it can fit ESEM.
- Compare against MSR for repository-mining evidence, ICSE/FSE for broader software-engineering contribution, SANER for maintenance/evolution emphasis, and TOSEM/EMSE when the study needs journal-scale methods detail.

## Method & evidence bar

- Match the method to the research question (experiment, case study, survey, qualitative study, repository mining, or evidence synthesis) and report it to that method's standards.
- For tools, report usability, scalability, false positives/negatives, and reproducible artifact details.
- Define each measure and what it stands for, justify the sample, and foreground validity threats.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the software-engineering or language problem in terms of its consequence for developers, teams, processes, or products.
- State the research questions early and tie each result to one of them.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Newest published call: https://conf.researchr.org/track/eseiw-2026/eseiw-2026-esem---technical-track (read 2026-12-27). Series page: https://conf.researchr.org/series/eseiw (ESEM is part of the Empirical Software Engineering International Week).
- **Edition status:** ESEM 2026 (20th, Munich) has met; abstracts were due May 11 and papers May 18, 2026. ESEM 2027 falls in ESEIW week, Turin, October 4-8, 2027, with no call posted on 2026-12-27. The bullets below are **2026** technical-track rules.
- **Publisher change:** from 2026 the proceedings appear open access in Dagstuhl LIPIcs, no longer with ACM or IEEE. Do not use an ACM or IEEE template from an older call.
- **Length:** 17 pages of main content plus up to 3 pages for the Data Availability statement, references, and acknowledgements (20 in total).
- **Review and required parts:** double-anonymous; structured abstract (Background, Aims, Method, Results, Conclusions); a "Data Availability" section right after the Conclusion, whose absence can mean desk rejection.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, Data Availability and open-science rules, any author-response stage, and camera-ready requirements.
- Confirm the portal: HotCRP in 2026.
- Plan for one author with a full (non-student) registration to present on site; without that, the 2026 rules remove the paper from the proceedings.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ESEM, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle empirical software engineering papers and explains the technical delta.
- [ ] The paper satisfies the current official template and anonymity requirements, has the structured abstract, and shares data and scripts (or justifies not sharing them) in the "Data Availability" section.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- No rigorous empirical method behind the claim; the 2026 call takes any software-engineering topic, but only from an empirical perspective.
- Tool paper without artifact clarity or comparison to current systems.
- Empirical claims without validity analysis or reproducible data pipeline.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ESEM reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `mining-software-repositories` when the evidence comes from repositories; `international-conference-on-software-engineering` / `acm-international-conference-on-the-foundations-of-software-engineering` when the result changes software engineering beyond its empirical method. The last two are harder to enter, not a fallback.

**Fallback:** another ESEM track that suits the maturity of the work, or `ieee-international-conference-on-software-analysis-evolution-and-reengineering` / `ieee-international-conference-on-software-maintenance-and-evolution` when the study is about maintenance and evolution. A design with a fatal validity threat needs a new study, not a new venue.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Symposium on Empirical Software Engineering and Measurement (ESEM)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / data availability / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
