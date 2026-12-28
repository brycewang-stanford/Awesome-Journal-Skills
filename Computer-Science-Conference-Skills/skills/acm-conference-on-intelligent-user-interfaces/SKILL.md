---
name: acm-conference-on-intelligent-user-interfaces
description: Use when targeting ACM Conference on Intelligent User Interfaces (IUI) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for intelligent interfaces.
---

# ACM Conference on Intelligent User Interfaces (IUI)

## Conference positioning

ACM Conference on Intelligent User Interfaces (IUI) is the annual ACM conference at the intersection of AI and human-computer interaction. It covers AI-infused interaction, adaptive interfaces, recommender interfaces, explainable interaction, and user modeling. It rewards an intelligent-interface paper where AI behavior and user experience are jointly evaluated. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names IUI / ACM Conference on Intelligent User Interfaces as the target venue.
- A manuscript in AI-infused interaction needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, length, anonymity, invited-rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: AI-infused interaction, adaptive interfaces, recommender interfaces, explainable interaction, and user modeling.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to IUI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the IUI 2027 call encourages each paper to reflect on its practical and societal implications, shortcomings included, and on how the method could be deployed in a realistic setting.
- Contribution hook to foreground: a practical HCI challenge addressed with machine intelligence, discussed from both the computational and the human side, with rigorous evidence that fits the claim (the call names user studies, system evaluation, and computational analysis).
- Scope vocabulary to use naturally in the abstract and introduction: AI-infused interaction, adaptive interfaces, recommender interfaces, explainable interaction, and user modeling.
- Official anchor domain: iui.acm.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in intelligent
  interfaces and the author can say why IUI reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing:
  `acm-chi-conference-on-human-factors-in-computing-systems` (CHI),
  `acm-conference-on-computer-supported-cooperative-work-and-social-computing` (CSCW),
  `acm-international-joint-conference-on-pervasive-and-ubiquitous-computing` (UbiComp),
  `acm-international-conference-on-mobile-human-computer-interaction` (MobileHCI). Break ties by contribution type, evidence shape, reviewer
  community, and the current official CFP from iui.acm.org.

## What distinguishes this venue from its closest siblings

- **What IUI is.** The **ACM** Conference on **Intelligent User Interfaces** — the AI×HCI intersection (adaptive, recommender, mixed-initiative UIs).
- **vs MobileHCI.** MobileHCI centers **mobile** interaction; IUI centers **intelligent/AI-driven** interfaces — overlapping HCI siblings.
- **Real neighbors.** CHI (broad HCI), RecSys (recommenders), UbiComp — route by AI-intelligence vs mobile-context emphasis.

## IUI-specific routing detail

- Prefer IUI when intelligence is embedded in the user interface: adaptive interaction, mixed-initiative systems, explainable assistance, personalization, recommender interfaces, or interactive AI behavior.
- Route mobile-device interaction studies to MobileHCI, crowd workflows to HCOMP, and broad HCI systems to CHI/UIST when intelligent adaptation is not central.
- IUI evidence should show user interaction with the intelligent component, model/interface coupling, usability or decision quality, explanation/failure handling, and realistic task context.

## Method & evidence bar

- Match the contribution type to the evidence: controlled study, field deployment, design inquiry, technical system, dataset, or theory.
- Report participants, recruitment, analysis method, consent/ethics, and limitations with enough detail for HCI review.
- For AI-infused interfaces, evaluate both model behavior and user experience; either alone is usually insufficient.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Explain who benefits, what interaction changes, and what design knowledge the paper contributes.
- Avoid treating users as a decoration for a technical system; the human evidence has to shape the claim.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers, newest edition: https://iui.acm.org/2027/call-for-papers/ (IUI 2027, Helsinki, February 8-11, 2027; read 2026-12-27). The August 2026 abstract and paper deadlines have passed.
- Verified for IUI 2027 only:
  - Length is in words, not pages, with no hard cap stated: authors are encouraged to stay within 8,000 excluding references, captions, and appendices, and papers over 10,000 should add a closing note justifying the length. Single-column ACM template (`manuscript,review,anonymous`).
  - Double-blind on PCS; initial notifications are followed by a rebuttal by invitation only. Undeclared closely related concurrent submissions are desk rejected.
  - Human-subjects work needs a short note to reviewers on ethics review. AI used in the research is described in the methods section; AI writing help need not be disclosed.
  - At least one author must present in person. Authors outside ACM Open institutions pay an APC; the page states only the 2026 rate (USD 250 / 350).
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: IUI 2027 uses PCS (SIGCHI, "IUI 2027 Papers"); confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at IUI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle intelligent interfaces papers and explains the technical delta.
- [ ] The paper meets the current ACM template and length guidance, anonymity, accessibility, and human-subjects ethics note.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Underpowered or poorly matched user study for an ambitious design claim.
- Novel interface demo without contribution to interaction knowledge.
- Ethics, accessibility, or community context handled superficially.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving IUI reviewers too little technical or empirical substance.

## Re-routing decision

If the paper fits better elsewhere: `acm-chi-conference-on-human-factors-in-computing-systems` or `acm-conference-on-computer-supported-cooperative-work-and-social-computing` when the finding is about people or collaboration rather than the intelligent component, `acm-symposium-on-user-interface-software-and-technology` when the interaction technique is the contribution, `acm-conference-on-recommender-systems` when it is the recommender itself. These are not fallbacks for a paper that misses IUI's bar.

For a smaller or earlier result, consider `international-conference-on-advanced-visual-interfaces` (not held every year) or an IUI poster or demo: up to 4 pages plus references, with no anonymization needed, for 2027 (https://iui.acm.org/2027/call-for-posters-demos/; that deadline, November 10, 2026, has passed).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Conference on Intelligent User Interfaces (IUI)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / template / deadline / length in words / anonymity / ethics note / AI-use / concurrent-submission disclosure / invited rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
