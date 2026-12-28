---
name: eurovis
description: Use when targeting EuroVis (EuroVis) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for visualization.
---

# EuroVis (EuroVis)

## Conference positioning

EuroVis is the annual Eurographics Conference on Visualization, covering information visualization, visual analytics, and scientific visualization. It rewards a visualization paper with specialist novelty and clear analytic value. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names EuroVis / Eurographics Conference on Visualization as the target venue.
- A manuscript in visualization research needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, paper-type, supplement, revision-round, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: visualization research (from any region; the venue is European, the topic need not be) across information visualization, visual analytics, and scientific visualization.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to EuroVis's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Empirical work is read broadly: the 2027 call welcomes controlled, semi-controlled (crowdsourced), and uncontrolled studies (field observation, think-aloud, ethnography), and design studies may report deployment and impact.
- Scope vocabulary to use naturally in the abstract and introduction: visualization research across information visualization, visual analytics, and scientific visualization.
- Official anchor domain: www.eurovis.org (redirects to the current edition). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to EuroVis when the contribution is visualization research with specialist visualization
  novelty, whatever region the authors or the data come from.
- EuroVis and IEEE VIS share a field and a two-round review but differ in length limits, journal, and calendar. CHI/UIST/CSCW fit interaction or social-computing claims; AVI fits visual-interface work.

## What distinguishes this venue from its closest siblings

- **What EuroVis is.** The **Eurographics** visualization conference (European), with full papers in **Computer Graphics Forum (CGF)** since 2008.
- **vs IEEE VIS.** IEEE VIS is the larger flagship publishing in **IEEE TVCG**; route by community (Eurographics vs IEEE) and submission cycle, not prestige.
- **Scope.** Scientific, information, and visual-analytics visualization; same field as IEEE VIS, different organizing body and journal pipeline.

## EuroVis-specific routing detail

- Prefer EuroVis when the contribution is visualization research: visual analytics, visualization design, perception/evaluation, systems for visual analysis, or domain visualization methods.
- Interaction techniques for exploring or analyzing data fit EuroVis (the 2027 call lists them); route other visual-interface work to AVI, general interaction techniques and broad HCI to CHI/UIST, and graphics rendering/geometry to Eurographics/SIGGRAPH-family venues.
- EuroVis evidence should make the visualization task, data abstraction, visual encoding, evaluation method, domain assumptions, and insight or decision support clear.

## Method & evidence bar

- Match the evidence to the paper type. The 2027 call lists algorithm/technique, application/design study, systems, evaluation and empirical research, and theory; a user study is not needed for all of them.
- For techniques and systems, compare with existing visualization methods on quality, scalability, and speed, on more than one dataset; for studies, report participants, tasks, analysis method, ethics, and limitations.
- For visual analytics with AI models, evaluate both the model and what analysts learn from the visualization.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Explain which analysis task or data problem the visualization addresses and what the paper adds to visualization knowledge.
- Justify the visual encoding, and let any user or expert evidence shape the claim rather than decorate it.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call: https://eurovis27.github.io/web/submissions/full-papers/ (EuroVis 2027 full papers; https://www.eurovis.org/ redirects to this site; read 2026-12-27).
- Verified essentials, EuroVis 2027 (Stuttgart, May 31 - June 4, 2027), as of that date:
  - The full-paper deadline has passed (abstract Nov 23, paper Dec 2, 2026), and so has the STAR deadline (Dec 7, 2026). Still open: short papers (due Feb 17, 2027) and posters/demos (due Mar 26, 2027), per https://eurovis27.github.io/web/submissions/all-deadlines/; their format rules were not checked.
  - Full papers: at most 10 pages in Computer Graphics Forum style including images and acknowledgements, plus at most 2 pages of references; over-length papers are rejected automatically.
  - Anonymity is optional: authors may submit anonymously or disclose their identity, and the program committee (half of the reviews) can see author names either way. Two review rounds; submission through PCS.
  - Accepted full papers appear in a special issue of Computer Graphics Forum. Substantive AI assistance must be disclosed in the acknowledgements; AI tools may not independently generate claims, findings or text.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, supplementary data and video, second-round revision, and camera-ready requirements.
- Check presentation and registration duties and the Computer Graphics Forum publication forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at EuroVis, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle visualization papers and explains the technical delta.
- [ ] The paper satisfies the current official template and ethics requirements, the authors have decided whether to anonymize (optional in 2027), and time is set aside for the second review round.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Evaluation that does not match the claim, such as an underpowered study or a single hand-picked dataset.
- A visualization demo with no new technique, design rationale, or finding.
- No comparison with existing visual encodings or visual-analytics systems for the same task.
- Over-length papers and full papers without an abstract by the abstract deadline (neither is considered in 2027), or dual-submission and external-link violations.
- A contribution framed for a neighboring field while giving EuroVis reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `ieee-visualization-conference` covers the same field on another calendar, so it suits a paper revised after the reviews. When interaction is the main claim, use `acm-chi-conference-on-human-factors-in-computing-systems` / `acm-symposium-on-user-interface-software-and-technology`.

**Fallback:** EuroVis short papers for one compact result, `ieee-pacific-visualization-symposium`, or `international-conference-on-advanced-visual-interfaces` for visual-interface work (not held every year). If the paper was rejected elsewhere first, EuroVis encourages sending the earlier version with a cover letter on the changes.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] EuroVis (EuroVis)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / supplement / second-round revision / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
