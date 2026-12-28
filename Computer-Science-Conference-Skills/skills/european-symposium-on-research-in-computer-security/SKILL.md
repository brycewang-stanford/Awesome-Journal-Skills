---
name: european-symposium-on-research-in-computer-security
description: Use when targeting European Symposium on Research in Computer Security (ESORICS) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for security.
---

# European Symposium on Research in Computer Security (ESORICS)

## Conference positioning

ESORICS is the annual European research event in computer security, started in 1990 and published in Springer LNCS. It covers privacy, systems, cryptography, and applications. It rewards an original security result, argued completely within the paper body; its audience is academic and industrial, and not only European. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ESORICS / European Symposium on Research in Computer Security as the target venue.
- A manuscript in computer security research needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, page-budget, review-cycle, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: computer security research (from any region; the venue is European, the topic need not be) across privacy, systems, cryptography, and applications.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ESORICS's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: committee members need not read the appendices, and the chairs warn against moving substantial sections there. The threat model, main argument, and key evidence must fit in the 16-page body.
- Scope vocabulary to use naturally in the abstract and introduction: computer security research across privacy, systems, cryptography, and applications.
- Official anchor domain: www.esorics2027.org (each edition has its own site). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in security and
  the author can say why ESORICS reviewers are the primary audience, not merely a convenient
  deadline.
- Closest roster neighbors to compare before final routing: `privacy-enhancing-technologies-symposium` (PETS), `annual-computer-security-applications-conference` (ACSAC), `acm-asia-conference-on-computer-and-communications-security` (ASIACCS), `international-symposium-on-research-in-attacks-intrusions-and-defenses` (RAID). Break ties by contribution type,
  evidence shape, reviewer community, and the current official CFP from the edition site.

## What distinguishes this venue from its closest siblings

- **What ESORICS is.** The **European** computer-security research symposium (Springer **LNCS** proceedings), broad security scope.
- **vs PETS.** PETS is **privacy-specific** (publishes in PoPETs); route privacy-enhancing-technology work there and general security here.
- **vs ACSAC.** ACSAC is **applied** security; reserve ESORICS for research contributions, and remember the big-four flagships are IEEE S&P, USENIX Security, ACM CCS, NDSS.

## ESORICS-specific routing detail

- Prefer ESORICS for general computer-security research: systems security, privacy, applied crypto, formal security, or network security with full research evidence.
- Route operational security practice to ACSAC, privacy-first protocol or measurement work to PETS, and finance/cryptocurrency security to FC when those communities are the natural audience.
- ESORICS evidence should present a rigorous threat model, security argument, empirical validation, and positioning against related work from the main security venues.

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

- Official call: https://www.esorics2027.org/call-for/papers (ESORICS 2027, read 2026-12-27).
- Verified essentials, ESORICS 2027 (32nd edition, Vienna, 13-17 September 2027), as of that date:
  - Two review cycles, both still open: Winter due 8 January 2027 (notification 10 March), Spring due 20 April 2027 (notification 12 June); deadlines are firm and AoE. An author may submit at most 6 papers to the Winter Cycle.
  - Submissions are **not** anonymous: review is single-blind, so author names and affiliations are shown. The 2026 call said the same.
  - At most 16 pages in Springer LNCS format excluding bibliography and marked appendices, and at most 20 pages in total; do not alter the template margins. PDF through EasyChair.
  - Springer LNCS proceedings; the conference is in-person only and accepted papers need a full registration.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, and camera-ready requirements. The 2027 call mentions neither a rebuttal nor artifact evaluation.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ESORICS, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle security papers and explains the technical delta.
- [ ] The paper uses the unmodified LNCS template, names its authors (single-blind in 2027), and is intelligible without the appendices.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Vague threat model or unhandled ethical risk.
- Defense evaluated only against weak or non-adaptive attacks.
- Measurement paper with biased sampling and no validation.
- Altered LNCS margins, too many pages, or substantial overlap with a published or concurrent submission.
- A contribution framed for a neighboring field while giving ESORICS reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `privacy-enhancing-technologies-symposium` for privacy as the main contribution, `financial-cryptography-and-data-security` for payments and blockchains. When the topic fits but ESORICS declines, compare `acm-asia-conference-on-computer-and-communications-security` for general security, `annual-computer-security-applications-conference` for applied work, and `international-symposium-on-research-in-attacks-intrusions-and-defenses` for attacks and defenses. The four flagships (IEEE S&P, USENIX Security, CCS, NDSS) are a step up, not a fallback.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] European Symposium on Research in Computer Security (ESORICS)
[Contribution type] attack / defense / measurement / protocol or crypto / formal analysis / system / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / cycle and deadline / LNCS format / page limit / author disclosure / ethics / AI-use / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
