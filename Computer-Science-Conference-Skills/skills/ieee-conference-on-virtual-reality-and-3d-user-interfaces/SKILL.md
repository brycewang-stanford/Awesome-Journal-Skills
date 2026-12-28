---
name: ieee-conference-on-virtual-reality-and-3d-user-interfaces
description: Use when targeting IEEE Conference on Virtual Reality and 3D User Interfaces (IEEE VR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for virtual reality.
---

# IEEE Conference on Virtual Reality and 3D User Interfaces (IEEE VR)

## Conference positioning

IEEE VR is the annual IEEE conference on virtual, augmented, and mixed reality and 3D user interfaces. It covers VR systems, 3D interaction, immersive analytics, perception, haptics, and user studies. It rewards a VR paper that connects technical novelty to measured immersive user experience. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names IEEE VR / IEEE Conference on Virtual Reality and 3D User Interfaces as the target venue.
- A manuscript in VR systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, ethics-reporting, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: VR systems, 3D interaction, immersive analytics, perception, haptics, and user studies.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to IEEE VR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: reviewers are asked to treat participant diversity, relative to how general the claims are, as a first-order concern. A general claim resting on a severely imbalanced sample can count against the paper.
- Contribution hook to foreground: which one or more of the call's four categories the paper contributes to. Methodological papers advance theory or methods, technical papers algorithms or devices, application papers solve a domain problem in a novel way, and system papers integrate techniques and report lessons learned.
- Official anchor domain: ieeevr.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to IEEE VR when the contribution is virtual reality, 3D user interfaces, immersive
  interaction, perception in VR, or VR system evaluation.
- Compare ISMAR for mixed/augmented reality, I3D/SIGGRAPH for graphics, and CHI/UIST for
  interaction techniques.

## What distinguishes this venue from its closest siblings

- **What IEEE VR is.** The IEEE Conference on **Virtual Reality and 3D User Interfaces** — VR/AR, perception, interaction, and 3D UIs. The top accepted papers go to a special issue of IEEE TVCG; the others appear in the IEEE VR proceedings on IEEE Xplore.
- **vs I3D.** I3D (ACM SIGGRAPH) is **real-time rendering / interactive 3D graphics**; IEEE VR is VR/3DUI-centered.
- **vs SIGGRAPH.** SIGGRAPH covers all of computer graphics; a rendering or animation advance with no VR/3DUI claim goes there.

## IEEE VR-specific routing detail

- Prefer IEEE VR when the research object is virtual, augmented, or mixed reality: immersion, presence, 3D user interfaces, perception, interaction techniques, tracking, or embodied evaluation.
- Route real-time graphics algorithms without VR/AR interaction claims to I3D, and route broad HCI studies to CHI/UIST when immersive technology is not central.
- IEEE VR evidence should include headset/device context, user-study protocol, perceptual or interaction measures, latency/sickness considerations, and immersive-task realism.

## Method & evidence bar

- Evaluate the contribution itself (user study, benchmark, or comparison with existing systems or techniques); the 2027 call asks every paper for this.
- Keep the anonymous submission self-contained; external material should follow the current-cycle policy exactly.
- For generated or foundation-model outputs, show robustness, data provenance, and evaluation beyond cherry-picked visuals.
- For IEEE VR, the evidence must support the venue-specific signature: a VR paper that connects technical novelty to measured immersive user experience.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Lead with the immersive-interaction problem and the insight; then support it with the evaluation.
- Make figures do work: pipeline, qualitative wins/failures, and compact quantitative comparisons.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://ieeevr.org/2027/contribute/papers/ (IEEE VR 2027 papers, read 2026-12-27).
- Verified essentials, IEEE VR 2027 (Melbourne, February 27 - March 3, 2027), as of that date:
  - The paper deadline has passed (abstract August 24, paper August 31, 2026). No IEEE VR 2028 site was found.
  - One submission process with three outcomes: IEEE TVCG paper, IEEE VR conference paper, or reject. Authors do not choose the track. Rejected papers are not converted to posters automatically.
  - 4-9 pages of text, figures, tables and appendices in IEEE VGTC conference format, plus at most 2 pages of references; breaking either limit means desk rejection.
  - Double-blind, through PCS. Ethics-board status and participant demographics must be reported for human-subject studies, and all senior authors are expected to volunteer as reviewers.
  - Papers with little or no VR/AR/MR/3DUI literature may be desk-rejected. AI-generated content must be disclosed in the acknowledgments; in-person presentation is expected.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, the conditional-acceptance and revision steps, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at IEEE VR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle virtual reality papers and explains the technical delta.
- [ ] The paper satisfies the template, page-limit, and anonymity rules, and reports ethics approval and participant demographics; the 2027 call describes no rebuttal, so likely objections are answered in the paper.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Few or no references to VR/AR/MR/3DUI literature; the 2027 call says such papers may be desk-rejected.
- No evaluation of the contribution, or a comparison across unmatched devices, tasks, or techniques.
- Ethics-board status reported incorrectly, which the 2027 call desk-rejects, or participant demographics missing.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving IEEE VR reviewers too little technical or empirical substance.

## Re-routing decision

Closest alternatives: `ieee-international-symposium-on-mixed-and-augmented-reality` covers AR, MR, and VR with a similar process and the same journal, and `acm-symposium-on-virtual-reality-software-and-technology` suits VR software and systems work.

Smaller results or work in progress: the IEEE VR poster track takes two-page extended abstracts, submitted separately (the 2027 deadline, December 7, 2026, has passed). Without an immersive claim, route by contribution: `acm-siggraph-symposium-on-interactive-3d-graphics-and-games` for real-time graphics, `acm-chi-conference-on-human-factors-in-computing-systems` for general HCI findings.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE Conference on Virtual Reality and 3D User Interfaces (IEEE VR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics approval / demographics / AI-use / reviewer duty / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
