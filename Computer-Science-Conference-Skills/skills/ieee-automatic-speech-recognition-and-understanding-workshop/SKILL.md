---
name: ieee-automatic-speech-recognition-and-understanding-workshop
description: Use when targeting IEEE ASLI (IEEE International Conference on Audio, Speech, and Language Intelligence), formerly the IEEE Automatic Speech Recognition and Understanding Workshop (ASRU) until ASRU and SLT merged for 2027, or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for speech recognition and understanding papers.
---

# IEEE ASLI, formerly ASRU (IEEE International Conference on Audio, Speech, and Language Intelligence, formerly IEEE Automatic Speech Recognition and Understanding Workshop)

## Conference positioning

The **IEEE International Conference on Audio, Speech, and Language Intelligence (ASLI)** is, from 2027, the merger of two IEEE workshops: the IEEE Automatic Speech Recognition and Understanding Workshop (ASRU, through ASRU 2025) and SLT. It widens their scope to the full range of audio, speech, and spoken language research. This profile covers the former ASRU side: automatic speech recognition, spoken language understanding, low-resource speech, and speech foundation models. That community rewards a speech-recognition paper with careful decoding, data, and robustness analysis. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names IEEE ASLI, or ASRU / IEEE Automatic Speech Recognition and Understanding Workshop, as the target venue.
- A manuscript in automatic speech recognition needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: automatic speech recognition, spoken language understanding, low-resource speech, and speech foundation models.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ASLI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: For a recognition paper, treat ASLI as a speech venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: automatic speech recognition, spoken language understanding, low-resource speech, and speech foundation models.
- Distinctive fingerprint for reviewer calibration: automatic, speech, recognition, spoken, language, understanding, low-resource, foundation, models, venue-specific, contribution, asru, asli.
- Official anchor domain: 2027.ieeeasli.org (the last ASRU edition is at 2025.ieeeasru.org). Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Route to ASLI (the successor of ASRU) when the paper is centered on automatic speech recognition, speech
  understanding, spoken-language modeling, or ASR evaluation.
- Compare INTERSPEECH for broader speech processing, ICASSP for signal processing, and ACL/EMNLP when language modeling is the core contribution.

## What distinguishes this venue from its closest siblings

- **What ASRU was.** The **IEEE** biennial workshop on **Automatic Speech Recognition and Understanding** — focused, recognition-and-understanding-centered; the last separate edition found is ASRU 2025 (Honolulu, December 2025).
- **vs Interspeech.** Interspeech (ISCA) is the large general speech flagship; ASRU was a smaller, ASR-focused workshop. How ASLI will compare is not yet known.
- **vs SLT.** SLT was the sibling IEEE workshop on **spoken language technologies** (downstream tasks); ASLI brings the two together, so the choice between them no longer arises.

## Method & evidence bar

- Report word or character error rate against current ASR baselines on the same corpora, with the training data, language model, decoding setup, and streaming or latency conditions stated.
- Break errors down by accent, noise, channel, speaking style, or language; one corpus-level error rate does not support a robustness claim.
- For speech foundation models and speech LLMs, check overlap between pretraining audio and test sets, and separate the gain of the acoustic side from that of the language model.
- For low-resource speech, document hours, speakers, recording conditions, transcription protocol, consent, and licensing.
- For the ASRU side of ASLI, the evidence must support the venue-specific signature: a speech-recognition paper with careful decoding, data, and robustness analysis.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the recognition or understanding problem and its acoustic conditions before the model name.
- Tie transcript examples to counted error types such as deletions, hallucinated words, or named entities.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Current status: https://2027.ieeeasli.org/about/ (read 2026-12-27) describes ASLI, the IEEE International Conference on Audio, Speech, and Language Intelligence, as formed by merging the core activities of ASRU and SLT. The IEEE Signal Processing Society's Fall 2026 speech and language newsletter says the same. No separate ASRU 2027 was found.
- Official call to use instead: https://2027.ieeeasli.org/call-for-papers/ (ASLI 2027, read 2026-12-27).
- Verified essentials, ASLI 2027 (first edition, Singapore, 29 November - 4 December 2027), as of that date:
  - Papers due 21 April 2027, with a revision deadline on 28 April; rebuttal 23-30 June; notification 28 July 2027 (AoE).
  - Main text at most six pages in the standard IEEE two-column conference format, with no page limit on references or appendices. The paper must stand on its own: reviewers need not read appendices or the supplementary zip.
  - Top-rated papers go to the Proceedings of ASLI; other accepted papers go to a new Findings of ASLI. Both are to be included in IEEE Xplore, and at least one author must register and present in either case.
  - The call does not say whether review is single- or double-blind and promises detailed instructions later; check this before submitting.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ASLI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle speech recognition papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Error-rate gains on a single read-speech corpus presented as general robustness.
- Baselines trained or decoded with different data or language models, without saying so.
- Speakers shared between training and test sets, or a speech corpus without transcription, consent, or licensing details.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ASLI reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses ASLI's bar, compare against `interspeech` / `ieee-international-conference-on-acoustics-speech-and-signal-processing`; use an ACL-family venue such as `conference-on-empirical-methods-in-natural-language-processing` when language modeling is the core contribution. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Audio, Speech, and Language Intelligence (ASLI; formerly ASRU)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
