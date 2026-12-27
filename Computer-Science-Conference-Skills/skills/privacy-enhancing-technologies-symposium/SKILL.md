---
name: privacy-enhancing-technologies-symposium
description: Use when targeting Privacy Enhancing Technologies Symposium (PETS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for privacy.
---

# Privacy Enhancing Technologies Symposium (PETS)

## Conference positioning

Privacy Enhancing Technologies Symposium (PETS) is a top computer-science conference venue for privacy technologies, anonymity, differential privacy, privacy measurement, and policy-aware systems. It rewards a privacy paper with formal or empirical privacy claims matched to a clear adversary model. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names PETS / Privacy Enhancing Technologies Symposium as the target venue.
- A manuscript in privacy technologies needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: privacy technologies, anonymity, differential privacy, privacy measurement, and policy-aware systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to PETS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat PETS as a privacy venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: privacy technologies, anonymity, differential privacy, privacy measurement, and policy-aware systems.
- Distinctive fingerprint for reviewer calibration: privacy, technologies, anonymity, differential, measurement, policy-aware, venue-specific, contribution, petsymposium.
- Official anchor domain: petsymposium.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in privacy and
  the author can say why PETS reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing: `acm-conference-on-computer-and-
  communications-security` (CCS), `network-and-distributed-system-security-symposium` (NDSS),
  `annual-computer-security-applications-conference` (ACSAC), `european-symposium-on-research-
  in-computer-security` (ESORICS). Break ties by contribution type, evidence shape, reviewer
  community, and the current official CFP from petsymposium.org.

## What distinguishes this venue from its closest siblings

- **What PETS is.** The **Privacy Enhancing Technologies Symposium**, publishing in **PoPETs (Proceedings on Privacy Enhancing Technologies)**, a self-published open-access journal with four submission deadlines a year — privacy as the defining topic.
- **vs ESORICS.** ESORICS is broad European security (Springer LNCS); bring privacy-technology contributions here, general security there.
- **vs ACSAC.** ACSAC is applied security; PETS is privacy-research-specific with its own rolling-issue model.

## PETS-specific routing detail

- Prefer PETS when privacy is the central contribution: anonymous communication, privacy measurement, differential privacy, privacy-preserving systems, surveillance resistance, or privacy policy/technology evidence.
- Route general security to CCS/S&P/USENIX/NDSS/ESORICS, applied operational security to ACSAC, and financial/privacy mechanisms to FC when finance is the main domain.
- PETS evidence should foreground privacy threat model, attacker knowledge, leakage measurement, usability/deployment tradeoffs, ethics, and limits of protection.

## Method & evidence bar

- Define the threat model, attacker capabilities, disclosure posture, and ethics review before presenting results.
- Use realistic targets, baselines, and measurement methodology; avoid sensational claims unsupported by evidence.
- For defenses, evaluate adaptive attacks and deployment costs; for attacks, document responsible handling.
- For PETS, the evidence must support the venue-specific signature: a privacy paper with formal or empirical privacy claims matched to a clear adversary model.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Make the security claim precise: vulnerability class, adversary model, defense guarantee, or measurement finding.
- Explain impact without overstating exploitability beyond the tested conditions.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official call and author guidelines: https://petsymposium.org/cfp27.php and https://petsymposium.org/authors-2027.php (read 2026-12-27). PETS 2027, the 27th edition, is in Delft, July 19-24, 2027.
- **Next deadline: Issue 4, February 28, 2027 (AoE, firm)**; rebuttal April 10-16; notification May 1, 2027. Papers rejected after review (Early Reject or Reject) must skip one full issue before resubmission.
- **Length:** 12 pages for the main body, in the mandatory 2027 LaTeX template; references, appendices, and the three required sections (ethical considerations, open science, AI use) are extra. A Revise decision or acceptance allows 13.
- **Scope gate:** the first page must state the relevance to real-world privacy applications; tests only on synthetic or non-privacy datasets such as MNIST need a marked paragraph explaining why they carry over.
- **Review and fees:** double-blind; accept, revise (up to four months with a revision editor), or reject; 250-word rebuttal per review; at most four submissions per author per issue; no submission or publication charge. Reviews from an earlier rejection at any venue must be supplied; a summary of changes is mandatory for PoPETs resubmissions, and the author page is inconsistent on whether it is for papers rejected elsewhere, so include one.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: https://submit.petsymposium.org/, named in the 2027 call.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at PETS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle privacy papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving PETS reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses PETS's bar, compare against `ieee-symposium-on-security-and-privacy` / `usenix-security-symposium` / `acm-conference-on-computer-and-communications-security` / `network-and-distributed-system-security-symposium`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Privacy Enhancing Technologies Symposium (PETS)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
