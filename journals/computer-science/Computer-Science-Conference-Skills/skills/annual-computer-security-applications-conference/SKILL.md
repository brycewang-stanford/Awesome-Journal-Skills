---
name: annual-computer-security-applications-conference
description: Use when targeting Annual Computer Security Applications Conference (ACSAC) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for applied security.
---

# Annual Computer Security Applications Conference (ACSAC)

## Conference positioning

ACSAC, styled "IEEE ACSAC" on its official site, is the annual conference on applied computer security: assurance, usable security, systems, and operational defenses. It rewards an applied-security paper with deployable lessons and careful risk framing. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ACSAC / Annual Computer Security Applications Conference as the target venue.
- A manuscript in applied computer security needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, author-response, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: applied computer security, assurance, usable security, systems, and operational defenses.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ACSAC's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: papers are judged on novelty, relevance, technical correctness, quality of the evaluation, and clarity. Reviewers may also look at the availability and quality of artifacts before the decision, so an anonymized repository can help (2026 call).
- Contribution hook to foreground: "results that are demonstrably useful for improving cybersecurity and that address lessons learned from practical applications" (2026 call). A reproduction or replication study must assess and extend the original, not only rerun it.
- Scope vocabulary to use naturally in the abstract and introduction: applied computer security, assurance, usable security, systems, and operational defenses.
- Official anchor domain: www.acsac.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in applied
  security and the author can say why ACSAC reviewers are the primary audience, not merely a
  convenient deadline.
- Closest roster neighbors to compare before final routing:
  `network-and-distributed-system-security-symposium` (NDSS), `privacy-enhancing-technologies-symposium` (PETS),
  `european-symposium-on-research-in-computer-security` (ESORICS),
  `acm-asia-conference-on-computer-and-communications-security` (ASIACCS). Break ties by contribution type, evidence shape,
  reviewer community, and the current official CFP from www.acsac.org.

## What distinguishes this venue from its closest siblings

- **What ACSAC is.** The **IEEE Annual Computer Security Applications Conference** — **applied** and deployment-oriented security research. The 2026 site lists IEEE, the IEEE Computer Society and its security technical committee as sponsors, with Applied Computer Security Associates (ACSA) as a supporter.
- **vs ESORICS.** ESORICS is the broad European research symposium (Springer LNCS); route applied/operational work here.
- **vs PETS.** PETS is privacy-specific; ACSAC spans applied security broadly.

## ACSAC-specific routing detail

- Prefer ACSAC when the security contribution is applied, operational, or deployment-facing: enterprise defenses, usable security in practice, applied measurement, or security engineering lessons.
- Route European research-community general security work to ESORICS, privacy-first work to PETS, finance/cryptocurrency work to FC, and broad flagship submissions to CCS/S&P/USENIX/NDSS.
- ACSAC evidence should include operational assumptions, deployment constraints, realistic adversaries, usability or administrative context, and lessons that transfer to security practice.

## Method & evidence bar

- Define the threat model, attacker capabilities, disclosure posture, and ethics review before presenting results.
- Use realistic targets, baselines, and measurement methodology; avoid sensational claims unsupported by evidence.
- For defenses, evaluate adaptive attacks and deployment costs; for attacks, document responsible handling.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Make the security claim precise: vulnerability class, adversary model, defense guarantee, or measurement finding.
- Explain impact without overstating exploitability beyond the tested conditions.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call for papers: https://www.acsac.org/2026/submissions/papers/ (read 2026-12-27). ACSAC 2026 met in Los Angeles, December 7-11, 2026; ACSAC 43 is announced for Los Angeles, December 6-10, 2027, and its call was not yet posted.
- Verified essentials for ACSAC 2026 (paper deadline May 26, 2026):
  - Length: at most 11 double-column pages excluding references and appendices, appendices at most 5 pages, 16 pages in total; `\documentclass[conference,compsoc]{IEEEtran}`, US letter.
  - Review: double-blind in two rounds with early rejection, then an author response; outcomes are accept, minor revision (shepherded), or reject.
  - Required when applicable: an Ethical Considerations section, and an "LLM Usage Statement" at the end of the paper (outside the page limit); undisclosed LLM use is grounds for desk rejection.
  - Accepted authors are expected to submit artifacts for evaluation; reproduction and replication papers carry the title prefix "R+R:".
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, author-response dates, and camera-ready requirements.
- Confirm the review workflow and portal: the submission site linked from the current call, plus its ethics, LLM-use and artifact rules.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ACSAC, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle applied security papers and explains the technical delta.
- [ ] The paper satisfies the current official template and anonymity rules, includes the Ethical Considerations section and LLM Usage Statement where they apply, and declares whether artifacts will be submitted.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ACSAC reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `privacy-enhancing-technologies-symposium` for privacy work, `financial-cryptography-and-data-security` for payments and blockchains, `acm-conference-on-security-and-privacy-in-wireless-and-mobile-networks` for wireless. IEEE S&P, USENIX Security, CCS, and NDSS are broader and more selective, not a fallback.

**If the topic fits but ACSAC declines:** `acm-asia-conference-on-computer-and-communications-security`, `european-symposium-on-research-in-computer-security`, or `international-symposium-on-research-in-attacks-intrusions-and-defenses`. An early rejection comes with reviews, so revise before sending the paper on.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Annual Computer Security Applications Conference (ACSAC)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics section / LLM Usage Statement / artifact / author response / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
