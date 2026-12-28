---
name: acm-conference-on-computer-supported-cooperative-work-and-social-computing
description: Use when targeting ACM Conference on Computer-Supported Cooperative Work and Social Computing (CSCW) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for social computing.
---

# ACM Conference on Computer-Supported Cooperative Work and Social Computing (CSCW)

## Conference positioning

CSCW is the annual ACM conference on computer-supported cooperative work and social computing, covering collaboration systems, online communities, social platforms, moderation, organizations, and cooperative work. It rewards empirical, conceptual, or system depth about how people cooperate. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

**Submission is now through a journal.** From CSCW 2027 there is no conference paper deadline: to present, a paper must be accepted by PACM HCI (CSCW track) or by ACM ToCHI if it meets the CSCW scope criteria.

Because CS conferences change deadlines, templates, page limits, review workflow, and AI-use policy, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names CSCW / ACM Conference on Computer-Supported Cooperative Work and Social Computing as the target venue.
- A manuscript in collaboration systems needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from another field's journal style or arXiv style for PACM HCI/CSCW reviewers.
- The author needs an evidence-gap, anonymity, scope-statement, track-choice, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: collaboration systems, online communities, social platforms, moderation, organizations, and cooperative work.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to CSCW's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: papers are grouped by primary research method, and each track has its own guidelines (https://cscw.acm.org/2026/tracks.html). The Qualitative ones, for example, warn reviewers against calling a sample too small or expecting inter-rater reliability by default.
- Contribution to show: new knowledge about how groups, organizations, communities, or networks work with and through technology, built on the CSCW literature. The rolling call (archived copy, 2026-07-30) rules out work that mainly benefits individual users, and system or algorithm papers that leave their cooperative or social side implicit; out-of-scope papers are desk-rejected.
- Scope vocabulary to use naturally in the abstract and introduction: collaboration systems, online communities, social platforms, moderation, organizations, and cooperative work.
- Official anchor domain: cscw.acm.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in social
  computing and the author can say why CSCW reviewers are the primary audience, not merely
  because submission is rolling.
- Closest roster neighbors to compare before final routing:
  `acm-chi-conference-on-human-factors-in-computing-systems` (CHI), `acm-conference-on-intelligent-user-interfaces` (IUI),
  `acm-international-joint-conference-on-pervasive-and-ubiquitous-computing` (UbiComp). Break
  ties by contribution type, evidence shape, reviewer community, and the current official CFP
  from cscw.acm.org.

## CSCW-specific routing detail

- Prefer CSCW when the contribution is social computing or collaborative work: group coordination, platforms, communities, moderation, organizations, online labor, or cooperative technology.
- Route human-centered search and retrieval interaction to CHIIR, fairness/accountability platform analysis to FAccT when governance and harms are central, and ML/data-mining methods to ECML PKDD/KDD.
- CSCW evidence should include social context, participants or trace provenance, qualitative/quantitative method fit, platform dynamics, ethics, and implications for collective work.

## Method & evidence bar

- For papers with a technical method, compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Where a method or model is the contribution, report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- For qualitative and mixed-methods work, report site, participants, recruitment, analysis method, ethics review, and, where it shapes the analysis, researcher position; for computational work, document data, compute, model selection, and failure cases.
- The evidence must support a claim about collaborative or social practice; the track guidelines say qualitative and quantitative papers need not have design implications, but the scope statement in the cover letter (archived rolling call, 2026-07-30) asks how the results help in thinking about the design of technology for collaboration or social interaction.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; do not overclaim or hide cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official submission page: https://cscw.acm.org/2027/submit/ (CSCW 2027, Philadelphia, October 16-20, 2027; rules verified 2026-12-27 in the CSCW depth pack's source map).
- Verified as of that date:
  - Rolling submission to PACM HCI/CSCW with no deadline; a paper accepted before the program is set is invited to CSCW 2027, later ones to the following year.
  - Anonymous review; five tracks: Design/Theory, Mixed Methods, Qualitative, Quantitative, Systems.
  - From the PACM HCI CSCW track page (https://dl.acm.org/journal/pacmhci/tracks/cscw, seen through search renderings): single-column `acmsmall`; no length cap shown, but papers under 5,000 or over 12,000 words get extra scrutiny; a rejected paper waits at least four months before resubmission.
  - From the CSCW 2026 call and an archived copy of the rolling call (2026-07-30), not confirmed on the track page: LLM text beyond editing must be marked.
- For the full workflow install `cscw-skills`.
- Re-check the PACM HCI CSCW track page, author kit, submission system, length guidance, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, and the revision process.
- Portal: Manuscript Central, https://mc.manuscriptcentral.com/pacmhci (track page, via search, 2026-12-27); PCS served the last fixed cycle (May 2025). Confirm the review workflow on the PACM HCI CSCW track page.
- Presenting at the conference is encouraged but not required (https://cscw.acm.org/2026/rolling.html); authors outside ACM Open pay a publication charge unless ACM waives it.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at CSCW, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle social computing papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, LLM-marking, and cover-letter (scope statement, submission history) requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- No account of cooperation, community, or social context, so the paper reads as single-user HCI or generic data mining.
- Data provenance, sampling, or analysis method too thin for reviewers to judge the findings.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving CSCW reviewers too little technical or empirical substance.

## Re-routing decision

**Better fit elsewhere:** `acm-chi-conference-on-human-factors-in-computing-systems` when the individual user is the unit of analysis, `acm-conference-on-fairness-accountability-and-transparency` when governance or harms analysis is the core, `acm-conference-on-designing-interactive-systems` when the argument is the design process, and `aaai-conference-on-human-computation-and-crowdsourcing` (HCOMP, an ACM conference since 2026) for crowdsourcing and human-AI complementarity. CHI and FAccT are not easier targets.

**Right fit, not ready:** the rolling track allows several revision rounds, but a rejected paper must wait at least four months, so strengthen it before submitting. Test early work in a CSCW poster or workshop, if the edition offers them as 2026 did.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] ACM Conference on Computer-Supported Cooperative Work and Social Computing (CSCW)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / cover letter / revision rounds / publication charge
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
