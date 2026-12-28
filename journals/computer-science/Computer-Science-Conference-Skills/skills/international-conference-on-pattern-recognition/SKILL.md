---
name: international-conference-on-pattern-recognition
description: Use when targeting International Conference on Pattern Recognition (ICPR) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for pattern recognition.
---

# International Conference on Pattern Recognition (ICPR)

## Conference positioning

The International Conference on Pattern Recognition (ICPR) is the main conference of the International Association for Pattern Recognition (IAPR), covering recognition methods across vision, machine learning, images, speech, language, and sensor data. It rewards a pattern-recognition paper with broad method relevance and careful empirical validation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICPR / International Conference on Pattern Recognition as the target venue.
- A manuscript in pattern recognition needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: pattern recognition, document analysis, biometrics, computer vision, machine learning, and signal patterns.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICPR's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: the mandatory self-review asks for the main contribution, the difference from the closest prior work, the evidence, the limitations, and why the result matters. Draft those answers before the paper; reviewers and chairs may consult them (2027 instructions).
- Contribution hook to foreground: in a Long Paper, a substantial contribution to pattern recognition (method, insight, theory, or an application with a clear methodological advance). A Short Paper makes one complete, focused point; blue-sky, application, and resource papers are welcome there.
- Scope vocabulary to use naturally in the abstract and introduction: pattern recognition, document analysis, biometrics, computer vision, machine learning, and signal patterns.
- Official anchors: iapr.org (society) and the edition site, icpr2027.com for the virtual 2027 edition. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing

- Route to ICPR when the paper advances pattern-recognition methods, representations,
  benchmarks, or applications across vision, signal, document, biometrics, or recognition
  tasks.
- For vision-only work, compare WACV and BMVC as well as CVPR, ICCV, and ECCV.

## What distinguishes this venue from its closest siblings

- **What ICPR is.** The **IAPR** International Conference on **Pattern Recognition** — broad pattern recognition (vision, signals, structural PR).
- **vs CVPR/ICCV/ECCV.** CVPR and ICCV are the IEEE/CVF vision flagships and ECCV is the ECVA-managed one; ICPR is the IAPR general pattern-recognition venue, broader than vision alone.
- **vs ICML.** ICML is general ML; ICPR centers recognition tasks and IAPR community.

## ICPR-specific routing detail

- Prefer ICPR when the paper is about pattern-recognition methodology across images, signals, documents, biometrics, or statistical/structural recognition tasks.
- Route a computer-vision paper to CVPR/ICCV/ECCV when its claim matters mainly to the vision community and its evidence can meet that bar.
- ICPR evidence should emphasize recognition task design, datasets, evaluation protocols, error patterns, and generality across modalities or pattern families.

## Method & evidence bar

- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- For ICPR, the evidence must support the venue-specific signature: a pattern-recognition paper with broad method relevance and careful empirical validation.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; avoid overclaiming and undisclosed cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Official author instructions, newest edition: https://www.icpr2027.com/web/instructions_authors (ICPRv 2027, the 29th ICPR and the first fully virtual one, October 4-6 and 14-15, 2027; read 2026-12-27). Tentative deadlines: paper registration March 1, 2027, paper submission March 8, 2027.
- IAPR runs this virtual edition between its flagship in-person conferences: ICPR 2026 (28th, Lyon, https://icpr2026.org/) and ICPR 2028 (30th, Sydney).
- Verified for ICPRv 2027 only:
  - Long papers up to 15 pages and short papers up to 8, Springer LNCS format, excluding references; both appear in the proceedings.
  - Double-blind, with a provisional rebuttal. (An IAPR newsletter call from July 2026 said single-blind; the conference site now says double-blind.)
  - A mandatory self-review and LLM-usage section at the end of the same PDF, outside the page limit; without it a paper may be desk-rejected. The site conflicts on its length: the author instructions and submission page say 2 pages, while the call and a note in the same instructions say exactly 1. Follow the current template.
- ICPR 2026 differed: single-blind, and 15 pages including references. Do not carry its rules into 2027.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the review workflow and portal: ICPR 2026 and ICPRv 2027 both use Microsoft CMT; confirm for the edition you target.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICPR, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle pattern recognition papers and explains the technical delta.
- [ ] The self-review and LLM-usage answers sit at the end of the same PDF, the paper is in LNCS format and anonymous, and external links do not extend its content.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ICPR reviewers too little technical or empirical substance.

## Re-routing decision

- **Better fit elsewhere:** `winter-conference-on-applications-of-computer-vision` or `british-machine-vision-conference` for vision, `ieee-international-conference-on-acoustics-speech-and-signal-processing` for signals, and ICDAR (no profile in this bundle) for document analysis.
- **Smaller-scope options:** if the evidence supports only one focused claim, recast it as an ICPR Short Paper; otherwise look at regional pattern-recognition meetings such as ACPR or CAIP (no profiles), or a workshop.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] International Conference on Pattern Recognition (ICPR)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / paper category / registration and paper deadlines / LNCS format / blinding / self-review / LLM usage / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
