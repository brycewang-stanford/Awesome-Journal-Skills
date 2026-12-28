---
name: acm-interactive-surfaces-and-spaces
description: Use when targeting ACM Interactive Surfaces and Spaces (ISS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for interactive surfaces.
---

# ACM Interactive Surfaces and Spaces (ISS)

## Conference positioning

ISS is the ACM conference on interactive surfaces and spaces, with full papers published in PACM HCI. It covers tabletops, spatial interfaces, touch, tangible displays, and collaborative interaction. It rewards an interactive-surface paper where hardware, interaction technique, and user task fit are all visible. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ISS / ACM Interactive Surfaces and Spaces as the target venue.
- A manuscript in interactive surfaces needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, revision-round, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: interactive surfaces, tabletops, spatial interfaces, touch, tangible displays, and collaborative interaction.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ISS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: reviewers are told to weigh the contribution against the paper's length, so a short paper with one focused contribution is welcome. The work must be complete; editors may quick-reject what has little chance in review.
- Contribution hook to foreground: how the work advances the design, development, or use of interactive surfaces and spaces. The 2026 call accepts design, software, hardware, understanding of use, and applications or deployments.
- Official anchor domain: iss.acm.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ISS when the paper is about interactive surfaces, spatial interaction, tangible
  environments, or collaborative physical/digital interaction spaces.
- Compare CHI for broader human factors, UIST for UI systems techniques, TEI for tangible
  embodied interaction, and AVI/VIS for visual-interface or visualization claims.

## What distinguishes this venue from its closest siblings

- **What ISS is.** The **ACM** Conference on **Interactive Surfaces and Spaces** (formerly ITS, Interactive Tabletops and Surfaces) — tabletops, large displays, and spatial interaction.
- **Publication model.** Full papers are reviewed through the **PACM HCI** journal's ISS track, in two rounds a year, and presented at the conference. No conference was held in 2025: for lack of host bids it was postponed to 2026, while the two PACM HCI rounds went ahead and accepted authors were invited to present at ISS 2026 (https://iss.acm.org/2025/).
- **Real neighbors.** CHI, UIST, and TEI (tangible).
- **Routing.** Surface/spatial-interaction here; broad HCI to CHI, systems/UI tech to UIST.

## ISS-specific routing detail

- Prefer ISS when the research depends on interactive surfaces, tabletops, public displays, spatial interaction, touch/pen/mid-air input, or room-scale interface prototypes.
- Route tangible/material interaction to TEI and accessibility-first outcomes to ASSETS (ACM SIGACCESS).
- ISS evidence should include hardware or space setup, interaction technique, physical context, user task, ergonomics, and limitations of the sensing/display environment.

## Method & evidence bar

- Match the evidence to the contribution: controlled study, deployment, hardware/sensing characterization, toolkit, or design method.
- Compare against established interaction techniques or setups, and report participants, tasks, apparatus and analysis in enough detail for HCI review.
- Characterize the sensing/display setup (accuracy, latency, space, viewing and reach constraints) wherever it bears on the claim.
- For ISS, the evidence must support the venue-specific signature: an interactive-surface paper where hardware, interaction technique, and user task fit are all visible.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory observations.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official papers page, ISS 2027 (Banff, November 13-17, 2027): https://iss.acm.org/2027/authors/papers/ (read 2026-12-27: a placeholder with empty deadlines and no rules yet). Latest complete call, ISS 2026 (Turin, November 23-26, 2026): https://iss.acm.org/2026/authors/papers/ (read 2026-12-27).
- Verified essentials from the ISS 2026 call (re-check when the 2027 text appears):
  - Accepted papers are published in PACM HCI. Decisions are accept, minor revision, major revision (resubmit in a later round), or reject, with desk/quick rejects.
  - No minimum or maximum length; 5-15 pages plus references are recommended (submit in single-column format), and typical papers are under 8,500 words.
  - Anonymized submission with your own prior work cited in the third person, never blanked out; a brief ethics-review note is needed for studies with human subjects.
  - Open access: no APC for ACM Open institutions, otherwise an APC unless waived (2026 subsidized rate $250 with an ACM/SIG member, $350 without; it applied to publications appearing in 2026 only). At least one author takes a full conference registration, charged separately.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, minor- and major-revision rules, and camera-ready requirements.
- Portal: PCS (`new.precisionconference.com`) for ISS 2026; round dates for 2027 were not published.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ISS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle interactive surfaces papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, and ethics requirements, and a revised submission carries the required response to the reviewers' comments.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A demo of a surface or space with no contribution to interaction knowledge.
- A user study too small or poorly matched to the interaction claim.
- Incomplete work, or a length out of proportion to the contribution.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ISS reviewers too little technical or empirical substance.

## Re-routing decision

After a rejection the 2026 call encourages a strongly revised version in a future round, but a paper rejected in the first round could not return in that year's second round. A major revision, by contrast, is resubmitted in a later round and then accepted or rejected. Preliminary results and prototypes that are not yet fully tested suit the ISS poster track.

Better fit elsewhere: `acm-international-conference-on-tangible-embedded-and-embodied-interaction` (tangible or material interaction), `acm-conference-on-designing-interactive-systems` (design research), `ieee-international-symposium-on-mixed-and-augmented-reality` (AR/MR/VR as the research object), `international-conference-on-advanced-visual-interfaces` (visual interfaces). `acm-chi-conference-on-human-factors-in-computing-systems` and `acm-symposium-on-user-interface-software-and-technology` suit a broader claim; they are not fallbacks for a weaker paper.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Interactive Surfaces and Spaces (ISS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / round deadlines / format / anonymity / ethics / AI-use / revision rules / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
