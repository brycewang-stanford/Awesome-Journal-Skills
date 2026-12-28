---
name: acm-chi-conference-on-human-factors-in-computing-systems
description: Use when targeting ACM CHI Conference on Human Factors in Computing Systems (CHI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for HCI.
---

# ACM CHI Conference on Human Factors in Computing Systems (CHI)

## Conference positioning

CHI is ACM SIGCHI's annual conference on human-computer interaction, open to all areas of HCI, including user experience, social computing, accessibility, design, and interactive systems. It rewards an HCI paper with a clear contribution type, rigorous study design, and relevance to human-centered computing. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CHI / ACM CHI Conference on Human Factors in Computing Systems as the target venue.
- A manuscript in human-computer interaction needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, supplementary-material, revise-and-resubmit, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: human-computer interaction, user experience, social computing, accessibility, design, and interactive systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CHI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Read reviewers as human-centered computing researchers. Contribution type, study design, participant context, ethics, and design implication must line up.
- Contribution hook to foreground: the original contribution to HCI, stated in one sentence. The review form asks each reviewer to state it, then to judge originality, correctness, novelty, importance, and clarity of exposition.
- Official anchor domain: chi2027.acm.org for the current edition; each year has its own site. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution is to human-computer interaction, and not
  only to the AI, systems, or application field the work also touches.
- Closest roster neighbors to compare before final routing: `acm-conference-on-computer-supported-cooperative-work-and-social-computing` (CSCW),
  `acm-conference-on-intelligent-user-interfaces` (IUI). Break ties by contribution type, evidence shape, reviewer community,
  and the current official CFP (chi2027.acm.org for 2027).

## CHI-specific routing detail

- Prefer CHI when the paper makes a broad human-centered computing contribution: user behavior, interaction technique, accessibility, social computing, design implication, empirical study, or system impact with strong human evidence.
- Use DIS when the design artifact, design method, critical design inquiry, or making/prototyping contribution is the center of the paper; at CHI the human-centered claim should generalize beyond the artifact.
- Compare with CSCW for collaborative/social systems, UIST for interaction-technique engineering, IUI for intelligent interface behavior, and specialized accessibility/health/education venues when the domain community is the primary audience.

## Method & evidence bar

- Match the contribution type to the evidence: controlled study, field deployment, design inquiry, technical system, dataset, or theory.
- Report participants, recruitment, analysis method, consent/ethics, and limitations with enough detail for HCI review.
- For AI-infused interfaces, evaluate both model behavior and user experience; either alone is usually insufficient.
- For CHI, the evidence must support the venue-specific signature: an HCI paper with a clear contribution type, rigorous study design, and relevance to human-centered computing.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Explain who benefits, what interaction changes, and what design knowledge the paper contributes.
- Avoid treating users as a decoration for a technical system; the human evidence has to shape the claim.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official Papers call, newest edition: https://chi2027.acm.org/authors/papers/ (CHI 2027, Pittsburgh, May 10-14, 2027; rules verified 2026-11-24 in the CHI depth pack's source map). The September 10, 2026 deadline has passed. CHI 2028 is announced for Cape Town, May 8-12, 2028, with no Papers call yet.
- Verified for CHI 2027 Papers only:
  - Length is in words, not pages: 5,000-8,000 encouraged, above 12,000 desk rejected unless strongly justified; abstract 150 words or fewer; single-column ACM template.
  - Anonymized submission on PCS; authors choose descriptors, not a subcommittee. Desk-reject and assisted desk-reject screening come first. After full review a paper is rejected or gets four weeks to submit a revision with an author response; there is no separate rebuttal, and a major revision can still be rejected.
  - All authors need ORCIDs, and each submission carries a duty of four completed reviews.
  - Without ACM Open coverage the 2027 APC is USD 500 (ACM/SIG members) or 750 (non-members).
- For the full workflow install `chi-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, the revise-and-resubmit round, and camera-ready requirements.
- Confirm the review workflow and portal: CHI 2027 uses PCS (Precision Conference), with descriptors instead of subcommittees; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CHI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent HCI papers and explains what this paper adds.
- [ ] The paper satisfies the current template, word-count, anonymity, and ethics-note requirements, and the authors can revise within the four-week window.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Underpowered or poorly matched user study for an ambitious design claim.
- Novel interface demo without contribution to interaction knowledge.
- Ethics, accessibility, or community context handled superficially.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CHI reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere, not easier: `acm-symposium-on-user-interface-software-and-technology` for interface technology, `acm-conference-on-computer-supported-cooperative-work-and-social-computing` for collaborative and social computing, `acm-conference-on-intelligent-user-interfaces` for AI-driven interfaces, `ieee-visualization-conference` for visualization research.

Narrower or earlier results: `acm-international-conference-on-mobile-human-computer-interaction`, `acm-international-conference-on-tangible-embedded-and-embodied-interaction`, or `international-conference-on-advanced-visual-interfaces` when the topic matches, or CHI Posters (extended abstract of at most 4 pages, due January 21, 2027), which are non-archival, so the content can still become a full paper.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM CHI Conference on Human Factors in Computing Systems (CHI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / length / anonymity / ethics / AI-use / supplementary material / revision round / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
