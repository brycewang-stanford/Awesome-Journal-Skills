---
name: international-conference-on-software-engineering
description: Use when targeting International Conference on Software Engineering (ICSE) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for software engineering.
---

# International Conference on Software Engineering (ICSE)

## Conference positioning

International Conference on Software Engineering (ICSE) is the annual general conference on software engineering research, held under joint ACM and IEEE policies. It rewards an SE paper with clear contribution type, rigorous empirical design, and tool or theory relevance. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICSE / International Conference on Software Engineering as the target venue.
- A manuscript in software engineering methods needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: software engineering methods, tools, empirical SE, testing, maintenance, requirements, and developer productivity.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICSE's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as SE researchers. Empirical validity, artifacts, developer relevance, and real-project evidence matter.
- Contribution hook to foreground: a new insight for software engineering. Of the call's eight areas, choose the one where the paper brings the most new insight; work that concerns software engineering only peripherally, such as pure hardware verification, is less relevant or out of scope.
- Scope vocabulary to use naturally in the abstract and introduction: software engineering methods, tools, empirical SE, testing, maintenance, requirements, and developer productivity.
- Official anchor domain: conf.researchr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile when the paper teaches something about building, testing, or evolving software; AI for
  SE and SE for AI are part of every area of the 2028 call.
- Closest roster neighbors: `acm-international-conference-on-the-foundations-of-software-engineering`
  (FSE) for the same general scope and
  `ieee-acm-international-conference-on-automated-software-engineering` (ASE) for automation.

## Method & evidence bar

- Use real programs, benchmarks, proofs, developer studies, or artifacts matched to the contribution type.
- For tools, report usability, scalability, false positives/negatives, and reproducible artifact details.
- For theory, provide precise definitions and complete proofs; for empirical SE, foreground validity threats.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the software-engineering or language problem in terms of developer, program, proof, or runtime consequence.
- Keep examples small but nontrivial, then scale evidence to realistic code or formal benchmarks.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://conf.researchr.org/track/icse-2028/icse-2028-papers (facts below from the `icse-skills` source map, re-verified 2026-12-27). Series page: https://conf.researchr.org/series/icse
- **ICSE 2028:** 50th edition, Waikoloa, Hawaii, main conference May 3-5, 2028. Single submission cycle: mandatory abstract June 23, 2027, paper June 30, 2027 (AoE), as the call read on 2026-12-27. ICSE 2027 has closed; the two-cycle calendar of 2025-2026 no longer applies.
- **Length and format:** 10 pages of main text including figures, tables, and appendices, plus 2 pages of references only; ACM `sigconf` with `review,anonymous`. ICSE 2027 used the IEEE template, so check the template every year.
- **Review:** double-anonymous; five criteria (novelty, rigor, relevance, verifiability and transparency, presentation); Accept / Major Revision / Reject; papers whose initial reviews are all negative are rejected before the response phase. Each submission must nominate one qualified potential reviewer.
- **Required conduct:** share artifacts or explain in the paper why not; disclose AI-generated content in the Acknowledgements; fabricated references are desk-rejected.
- For the full workflow install `icse-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: HotCRP; the ICSE 2028 call still said the site "will be available soon" on 2026-12-27.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICSE, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle software engineering papers and explains the technical delta.
- [ ] The paper meets the current template and anonymity rules, links an anonymized artifact or explains its absence, discloses AI-generated content, and names a potential reviewer.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Toy examples with no evidence on real programs or benchmarks.
- Tool paper without artifact clarity or comparison to current systems.
- Empirical claims without validity analysis or reproducible data pipeline.
- Altered template spacing or fonts, identity leaks, concurrent submission, or fabricated references.
- A contribution framed for a neighboring field while giving ICSE reviewers too little technical or empirical substance.

## Re-routing decision

Peers, for fit or an earlier deadline rather than as a fallback: `acm-international-conference-on-the-foundations-of-software-engineering`, `ieee-acm-international-conference-on-automated-software-engineering`, and, for testing and analysis, `acm-sigsoft-international-symposium-on-software-testing-and-analysis`. Use `acm-sigplan-conference-on-programming-language-design-and-implementation` only when the contribution is a language or compiler result.

After a rejection, a specialized venue is more realistic: `ieee-international-conference-on-software-maintenance-and-evolution` for maintenance, `ieee-international-conference-on-software-analysis-evolution-and-reengineering` for program analysis and reengineering, `international-symposium-on-empirical-software-engineering-and-measurement` for empirical studies, `mining-software-repositories` for repository mining. A study that does not fit 10 pages belongs in EMSE, TSE, or TOSEM.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Software Engineering (ICSE)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / reviewer nomination / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
