---
name: ieee-international-conference-on-acoustics-speech-and-signal-processing
description: Use when targeting IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for signal processing.
---

# IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)

## Conference positioning

IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP) is the IEEE Signal Processing Society's annual conference on signal processing and its applications, covering speech, audio, image, ML for signals, and communications signal methods. It rewards a signal-processing paper with mathematical framing and reproducible empirical validation. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names ICASSP / IEEE International Conference on Acoustics, Speech and Signal Processing as the target venue.
- A manuscript in signal processing needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, format, disclosure, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: signal processing, speech, audio, image, ML for signals, and communications signal methods.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ICASSP's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: Treat ICASSP as signal processing first: mathematical signal models, audio/speech/image processing, estimation, transforms, communications signals, and reproducible experiments matter. A paper that is only generic deep learning without signal insight will look misplaced.
- Contribution hook to foreground: reviewers score relevance, novelty, technical correctness, experimental validation, clarity, and reference to prior work. Any one of these marks implies rejection: "irrelevant", "has been done before", "has major problems", "insufficient validation", or "does not cite relevant work".
- Official anchor domain: 2027.ieeeicassp.org (each edition has its own `YYYY.ieeeicassp.org` site). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in signal
  processing and the author can say why ICASSP reviewers are the primary audience, not merely
  a convenient deadline.
- Closest roster neighbors to compare before final routing: `interspeech` (Interspeech) and
  `ieee-automatic-speech-recognition-and-understanding-workshop` (IEEE ASLI, formerly ASRU) for speech, and
  `ieee-international-symposium-on-biomedical-imaging` (ISBI) for biomedical images. Break ties
  by contribution type, evidence shape, reviewer community, and the current official CFP from
  2027.ieeeicassp.org.

## Method & evidence bar

- Scope check: a paper fits
  when the contribution changes representation, estimation, filtering,
  source separation, speech/audio modeling, beamforming, coding, image/signal
  restoration, or communications-signal inference. If the manuscript is mainly
  text NLP or generic ML benchmarking with no signal model, it belongs at an
  NLP or ML venue.
- Compare against current strong baselines and explain exactly what changes in the algorithm, objective, data, or inference procedure.
- Report ablations that isolate the claimed mechanism; do not rely on aggregate benchmark wins alone.
- Document data, compute, hyperparameters, model selection, and failure cases so the result can be reviewed as science rather than demo output.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Frame the contribution as a reusable idea: method, theory, benchmark, dataset, system, or socio-technical finding.
- Separate main claims from exploratory results; reviewers discount overclaiming and hidden cherry-picking.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Fit the strongest result and its evidence into the four technical pages: no supplementary upload or reviewed appendix is described for 2027.

## Official-cycle checklist

- Official call: https://2027.ieeeicassp.org/call-for-papers/ ; paper kit: https://cmsworkshops.com/ICASSP2027/papers/paper_kit.php (depth-pack source map, verified 2026-12-27).
- Verified essentials for ICASSP 2027 (Toronto, May 16-21, 2027), as of 2026-12-27; the paper deadline (September 23, 2026) has passed and no ICASSP 2028 call is out:
  - Length: 4 pages with figures and references, plus an optional 5th page that may hold only references, funding acknowledgements and the ethics statement. Abstract about 100-150 words, up to 5 index terms.
  - Single-anonymous review: author names stay on the PDF. Optional rebuttal, read by the chairs and not by the original reviewers. Every author needs an ORCID iD.
  - Required in the paper even when there is nothing to declare: a conflict-of-interest statement and a "Compliance with Ethical Standards" section. AI-generated content is disclosed in the acknowledgments.
  - At most 9 submitted papers per author; an author registers by February 10, 2027 and presents in person.
- For the full workflow install `icassp-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, author-disclosure policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Review workflow and portal: the CMS portal at cmsworkshops.com for ICASSP 2027. Confirm for the current cycle.
- Check whether accepted papers require in-person presentation, separate registration, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ICASSP, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle signal processing papers and explains the technical delta.
- [ ] The submission meets the current official rules on template, length, and named authors (single-anonymous in 2027), and has the conflict-of-interest and ethical-standards sections.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Leaderboard-only novelty with weak explanation of why the method works.
- Unclear data contamination, missing baselines, or evaluation that cannot be reproduced.
- Claims about safety, fairness, health, or society without matching evidence and limitations.
- Formatting, author-list, dual-submission, or page-five content violations under the current-year policy.
- A contribution framed for a neighboring field while giving ICASSP reviewers too little technical or empirical substance.

## Re-routing decision

Better fits elsewhere: `interspeech` or `ieee-automatic-speech-recognition-and-understanding-workshop` for speech, `ieee-international-symposium-on-biomedical-imaging` for biomedical images, and `neural-information-processing-systems`, `international-conference-on-machine-learning`, or `international-conference-on-learning-representations` for general ML methods. The three ML conferences are not fallbacks for a paper that misses ICASSP's bar. For that, consider EUSIPCO (European Signal Processing Conference; not in this roster) or a workshop in the subfield. If four pages are too few, the 2027 call offered an IEEE Open Journal of Signal Processing track with 8+1 pages on the same review timeline.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / author list / ethics and conflict statements / AI-use / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
