---
name: acm-symposium-on-virtual-reality-software-and-technology
description: Use when targeting ACM Symposium on Virtual Reality Software and Technology (VRST) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for VR software.
---

# ACM Symposium on Virtual Reality Software and Technology (VRST)

## Conference positioning

ACM Symposium on Virtual Reality Software and Technology (VRST) is an ACM symposium on extended-reality (XR) software and technology, with its 32nd edition in 2026. It covers VR software, immersive systems, interaction techniques, rendering systems, and virtual environments. It rewards a VR systems paper with software contribution and immersive-performance evidence. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names VRST / ACM Symposium on Virtual Reality Software and Technology as the target venue.
- A manuscript in VR software needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, ethics-reporting, conditional-acceptance, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: VR software, immersive systems, interaction techniques, rendering systems, and virtual environments.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to VRST's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution hook to foreground: a strong contribution to the broader XR community, in theory, methods, engineering, design, or evaluation. The VRST 2026 reviewing guidelines require validation, but not necessarily a user study (https://vrst.acm.org/vrst2026/paper-reviewing-guidelines/).
- Scope vocabulary to use naturally in the abstract and introduction: VR software, immersive systems, interaction techniques, rendering systems, and virtual environments.
- Official anchor domain: vrst.acm.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in VR software
  and the author can say why VRST reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing:
  `ieee-conference-on-virtual-reality-and-3d-user-interfaces` (IEEE VR), `ieee-international-symposium-on-mixed-and-augmented-reality` (ISMAR),
  `acm-symposium-on-user-interface-software-and-technology` (UIST),
  `acm-international-conference-on-tangible-embedded-and-embodied-interaction` (TEI).
  Break ties by contribution type, evidence shape, reviewer community, and the current
  official CFP from vrst.acm.org.

## VRST-specific routing detail

- Prefer VRST when the main artifact is an immersive system, VR software architecture, interaction technique, rendering/performance method, or virtual-environment tool whose value is visible in an embodied or real-time experience.
- Compare with IEEE VR, ISMAR, CHI, UIST, and SIGGRAPH-style venues when the strongest evidence is perceptual, HCI, graphics, or interaction-design depth rather than VR software/tooling.

## Method & evidence bar

- Match evidence to the contribution type: system or latency measurement, interaction-technique comparison, perception or presence study, or demonstration of new functionality.
- For systems built from known techniques, state and demonstrate the new functionality they enable; the VRST 2026 author guide tells reviewers to judge that novelty.
- For user studies, report participant demographics and limits of the sample; replications of earlier XR findings are welcome when they add clear scientific value.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the XR problem in terms of its consequence for the user, the developer, or real-time performance.
- Show the system running in a realistic immersive scenario, then report the measurements that support the claim.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the supplement (VRST 2026 allowed no appendices in the paper); reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call and author guidelines: https://vrst.acm.org/vrst2026/cfp/ and https://vrst.acm.org/vrst2026/authorguide/ (read 2026-12-27). VRST 2026, the 32nd edition, met in Sendai, November 16-18, 2026; `vrst.acm.org/vrst2027/` returned 404 that day, so no 2027 rule is known.
- Verified essentials for VRST 2026:
  - Length: LaTeX 4 to 9 double-column pages excluding references (`[sigconf,review,anonymous]{acmart}`), or about 8,000 words in Word; no appendices in the paper; supplementary files at most 50 MB. The abstract was due seven days before the paper.
  - Review: double-blind, on PCS, with no rebuttal; conditionally accepted papers are revised under a shepherd before the final decision; the author guide asks each senior author on a submission to register to review at least one paper.
  - Human-participant studies: report the ethics board, protocol title and number, and approval date in the submission system; if the institution has no formal board, say so and give a detailed ethics statement. Incorrect reporting is a desk rejection.
  - Accepted papers are presented orally in person and published in the ACM Digital Library; authors outside ACM Open institutions paid a subsidised 2026 APC of $250 (ACM/SIG member) or $350 (non-member).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, any author-response stage, and camera-ready requirements.
- Confirm the review workflow and portal: PCS (Society SIGCHI, then the VRST edition) in 2026; re-check for the next edition.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at VRST, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle VR software papers and explains the technical delta.
- [ ] The paper meets the current template, length, anonymity, ethics-approval reporting, and supplementary-material rules.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Listed in the VRST 2026 desk-reject policy (https://vrst.acm.org/vrst2026/desk-reject-policies/): author names in the file, under 4 or over 9 LaTeX pages, over 8,000 words in Word, appendices in the main paper, wrong template, incomplete or out-of-scope submissions, and public promotion that reveals the authors.
- A claimed immersive capability with no working system, measurement, or study behind it.
- System paper without clear new functionality or comparison to current XR techniques.
- Human-participant study with missing or incorrect ethics reporting.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving VRST reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `ieee-conference-on-virtual-reality-and-3d-user-interfaces` for perception, presence, and 3D interaction studies, `ieee-international-symposium-on-mixed-and-augmented-reality` for AR and MR, `acm-symposium-on-user-interface-software-and-technology` for a technique not tied to XR, `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` for real-time rendering. Do not treat them as fallbacks.

A working system or partial study that misses the paper bar can go to VRST posters and demos; the 2026 deadline (September 4) came after paper notification (August 28).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Symposium on Virtual Reality Software and Technology (VRST)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author guide / deadline / length / anonymity / ethics approval / supplementary files / desk-reject policy / revision after conditional acceptance / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
