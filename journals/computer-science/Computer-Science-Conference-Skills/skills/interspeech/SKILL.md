---
name: interspeech
description: Use when targeting INTERSPEECH (INTERSPEECH) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for speech processing.
---

# INTERSPEECH (INTERSPEECH)

## Conference positioning

Interspeech is the annual conference of ISCA, the International Speech Communication Association, on speech science and technology. It covers speech recognition, synthesis, paralinguistics, spoken dialogue, audio-language modeling, and speech resources. It rewards a speech paper with audio-specific evaluation, datasets, and error analysis beyond text NLP. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names INTERSPEECH as the target venue.
- A manuscript in speech recognition needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, track-choice, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: speech recognition, synthesis, paralinguistics, spoken dialogue, audio-language modeling, and speech resources.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to INTERSPEECH's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution hook to foreground: regular papers are judged on novelty, technical correctness, clarity, significance, and quality of references; Long Papers on depth of contribution, originality, technical correctness, clarity, references, and potential long-term impact.
- Scope vocabulary to use naturally in the abstract and introduction: speech recognition, synthesis, paralinguistics, spoken dialogue, audio-language modeling, and speech resources.
- Official anchor: the per-edition site (https://interspeech2027.org/ for 2027). www.isca-archive.org is the open-access proceedings archive, not the source of the call. Quote annual rules only after opening the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when speech itself carries the central contribution and the author can say
  why INTERSPEECH reviewers are its primary audience.
- Closest roster neighbors to compare before final routing: `ieee-international-conference-on-acoustics-speech-and-signal-processing` (ICASSP), `joint-international-conference-on-computational-linguistics-language-resources-and-evaluation` (for speech corpora; LREC and COLING now run separate calls), `ieee-automatic-speech-recognition-and-understanding-workshop` and `ieee-spoken-language-technology-workshop` (ASRU and SLT, merged
  into IEEE ASLI from 2027). Break ties
  by contribution type, evidence shape, reviewer community, and the current official CFP from
  the edition site (interspeech2027.org for 2027).

## What distinguishes this venue from its closest siblings

- **What Interspeech is.** The **ISCA** flagship — the broadest **speech** conference (ASR, TTS, speaker, prosody, spoken-language processing).
- **vs ASLI (formerly ASRU / SLT).** ASRU (**ASR and understanding**) and SLT (**spoken-language technology**) were smaller, narrower IEEE workshops. From 2027 they are one conference, IEEE ASLI, with a wider audio scope; how it will compare with Interspeech is not yet known.
- **vs ICASSP.** ICASSP is the broad signal-processing flagship; Interspeech is speech-science-and-technology-centered.

## INTERSPEECH-specific routing detail

- Prefer INTERSPEECH when the contribution is speech science or technology: recognition, synthesis, spoken dialogue, phonetics, paralinguistics, audio-language modeling, or speech evaluation.
- Consider IEEE ASLI for spoken-language technology, and route non-speech NLP to ACL/EMNLP/NAACL.
- INTERSPEECH evidence should make speech modality, corpora, speaker/language variation, acoustic conditions, metrics, and perceptual or linguistic analysis explicit.

## Method & evidence bar

- Use speech baselines and metrics that fit the area: error rate for recognition, equal error rate for speaker work, controlled listening tests for synthesis, statistical models with speaker and item effects for phonetics.
- Keep speakers apart between training and test, and report results by language, accent, noise, or recording condition when the claim depends on them.
- For audio-language and generative models, check pretraining overlap with the test corpora, and pair automatic scores with human listening where perception is the claim.
- For speech resources, document speakers, elicitation, recording setup, transcription, consent, and licensing.
- For INTERSPEECH, the evidence must support the venue-specific signature: a speech paper with audio-specific evaluation, datasets, and error analysis beyond text NLP.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the speech phenomenon, task, or listener outcome before the model name.
- Use spectrograms, samples, and transcripts to explain a measured result, not in place of one.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the paper itself: anonymized supplementary material is allowed for review only and is not published.

## Official-cycle checklist

- Official call: https://interspeech2027.org/calls/call_for_papers/ and https://interspeech2027.org/for_authors/prepare-a-submission/ (both read 2026-12-27).
- **Interspeech 2027:** São Paulo, Brazil, August 29 - September 2, 2027. Portal opens January 19, 2027; paper submission February 9; paper update February 16; rebuttal April 13-20; notification June 2.
- **Length:** regular papers up to 4 two-column pages plus 2 pages for the generative-AI disclosure, references, and acknowledgments; Long Papers up to 8 plus 2, with targeted acceptance below 30%. The same work may not go to both tracks.
- **Format:** the 2027 paper kit is posted and is LaTeX only; there is no Word template, and not using the kit is a desk rejection. A `.bib` file with all references goes in with the PDF.
- **Required statement:** a "Generative AI Use Disclosure" section before the references, whether or not AI was used; leaving it out is a desk rejection.
- **Review and limits:** double-blind, with no anonymity period for preprints; at most two papers per person as first author, counted across the Main and Industry Tracks (https://interspeech2027.org/for_authors/submission-policy/). If any co-author meets ISCA's reviewer criteria, at least one must review. Papers entirely written by AI or citing non-existent references are desk-rejected. Accepted papers are presented in person.
- Accepted papers appear in the open ISCA Archive under CC BY-NC 4.0 (https://isca-speech.org/ISCA-Archive-licence), and each must be covered by one co-author's full registration. For the full workflow install `interspeech-skills`.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the portal: the 2027 site names CMT, but the submission link was not live yet when read on 2026-12-27.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at INTERSPEECH, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle speech processing papers and explains the technical delta.
- [ ] The paper uses the current paper kit, is anonymous, and carries the Generative AI Use Disclosure and the `.bib` file.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A text NLP paper whose speech input makes no difference to the method or the findings.
- Perceptual quality claims without a described listening test, or with automatic scores only.
- The verified 2027 desk-rejection grounds: no Generative AI Use Disclosure, not using the paper kit, more than two papers by the same first author, the same work sent as both a regular and a Long Paper, non-existent references, or a paper written entirely by AI.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving INTERSPEECH reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `ieee-international-conference-on-acoustics-speech-and-signal-processing` when signal processing carries the claim, and `annual-meeting-of-the-association-for-computational-linguistics` / `conference-on-empirical-methods-in-natural-language-processing` when text does. ACL and EMNLP are not a fallback.

Same topic, another general speech and audio venue: IEEE ASLI (see `ieee-automatic-speech-recognition-and-understanding-workshop`). It is a full conference, not an easier option, and its 2027 papers are due April 21, before the Interspeech decision on June 2, so choose one of the two for 2027.

Narrower result, or a specialist audience: an ISCA workshop such as SSW for synthesis or Odyssey for speaker and language recognition; neither is in this bundle.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] INTERSPEECH (INTERSPEECH)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / Generative AI Use Disclosure / reviewing duty / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
