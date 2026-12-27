---
name: ieee-spoken-language-technology-workshop
description: Use when targeting IEEE ASLI (IEEE International Conference on Audio, Speech, and Language Intelligence), formerly the IEEE Spoken Language Technology Workshop (SLT) until SLT and ASRU merged for 2027, or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, rebuttal posture, and desk-reject risks for spoken language technology. SLT 2026 was the final standalone SLT.
---

# IEEE ASLI, formerly SLT (IEEE International Conference on Audio, Speech, and Language Intelligence, formerly IEEE Spoken Language Technology Workshop)

## Conference positioning

The **IEEE International Conference on Audio, Speech, and Language Intelligence (ASLI)** succeeds the IEEE Spoken Language Technology Workshop (SLT), whose final standalone edition was SLT 2026, and also absorbs ASRU. This profile covers the former SLT side: spoken language understanding, dialogue, speech translation, synthesis, and audio-language systems. That community rewards a spoken-language paper that ties modeling choices to speech-specific interaction or deployment. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names IEEE ASLI, or SLT / IEEE Spoken Language Technology Workshop, as the target venue.
- A manuscript in spoken language understanding needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, anonymity, artifact, rebuttal, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: spoken language understanding, dialogue, speech translation, synthesis, and audio-language systems.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to ASLI's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; stale comparisons are a common early-review weakness.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Reviewer lens: For a spoken-language paper, treat ASLI as a speech venue whose reviewers expect the scope and evidence to match its own community. Do not submit a generic CS paper until the introduction names the exact subcommunity, contribution type, and proof or empirical standard.
- Contribution hook to foreground: the venue-specific contribution bar.
- Scope vocabulary to use naturally in the abstract and introduction: spoken language understanding, dialogue, speech translation, synthesis, and audio-language systems.
- Distinctive fingerprint for reviewer calibration: spoken, language, understanding, dialogue, speech, translation, synthesis, audio-language, venue-specific, contribution, technology, asli.
- Official anchor domains: attend.ieee.org/slt-2026 for the last SLT, 2027.ieeeasli.org for its successor ASLI. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the manuscript's central contribution is genuinely in spoken
  language technology and the author can say why ASLI reviewers are the primary audience, not
  merely a convenient deadline.
- Closest roster neighbors to compare before final routing: `interspeech` (INTERSPEECH) and `ieee-
  international-conference-on-acoustics-speech-and-signal-processing` (ICASSP). For the
  recognition side of ASLI, read `ieee-automatic-speech-recognition-and-understanding-workshop`.
  Break ties by contribution type, evidence shape, reviewer community, and the current ASLI call.

## What distinguishes this venue from its closest siblings

- **What SLT was.** The **IEEE** **Spoken Language Technology** workshop, historically biennial — downstream spoken-language tasks (dialogue, understanding, spoken-language applications).
- **Status: succeeded by ASLI.** The IEEE Signal Processing Society describes SLT 2026 as the final standalone SLT. SLT and ASRU merge into the **IEEE International Conference on Audio, Speech, and Language Intelligence (ASLI)**, whose first edition is in Singapore, November 29 - December 4, 2027. New work should be planned for ASLI, not for a next SLT.
- **vs ASRU.** ASRU was the sibling IEEE workshop centered on **ASR/understanding**; SLT centered **spoken-language technologies** built on top. Both feed into ASLI.
- **vs Interspeech.** Interspeech (ISCA) is the broad speech flagship; SLT was a focused IEEE workshop. How ASLI will compare is not yet known.

## Routing detail for the former SLT community

- Prefer ASLI when the paper is spoken language technology: ASR, speech translation, spoken dialogue, speech generation, spoken language understanding, or speech resources.
- Route broad speech science and engineering to INTERSPEECH or ICASSP, and general NLP without speech signals to ACL-family venues.
- Evidence should specify speech data, acoustic/language conditions, evaluation metrics, speaker/language coverage, and robustness to real spoken input.

## Method & evidence bar

- Match the metric to the spoken task: slot or intent accuracy for understanding, task success for dialogue, translation quality and latency for speech translation, listening tests for synthesis.
- Compare end-to-end systems with a strong cascade (recognizer plus text model), and show results on recognizer output as well as clean transcripts.
- For audio-language models, test whether the audio is used at all, for example with a transcript-only control, and check training overlap with the benchmark.
- For listening tests and dialogue studies, report raters, instructions, sample selection, agreement, and compensation; for corpora add speakers, consent, and licensing.
- For the SLT side of ASLI, the evidence must support the venue-specific signature: a spoken-language paper that ties modeling choices to speech-specific interaction or deployment.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- Open with the spoken interaction or deployment setting, then the system design that answers it.
- Trace dialogue or translation examples back to a measured failure, such as a recognition error, turn-taking, or prosody.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main paper, not only in the appendix or supplement; reviewers should not have to reconstruct the contribution.

## Official-cycle checklist

- Successor venue, and the open deadline: ASLI 2027 (Singapore, November 29 - December 4, 2027), https://2027.ieeeasli.org/call-for-papers/ (read 2026-12-27):
  - Regular papers due April 21, 2027, with revisions until April 28; rebuttal June 23-30; notification July 28.
  - Main text of at most six pages in IEEE two-column format, with no page limit on references or appendices. Reviewers need not read appendices or supplementary files.
  - Papers accepted but not selected for the main conference go to a new Findings of ASLI volume; both volumes are included in IEEE Xplore.
  - The call does not state the anonymity rule or the submission portal, and the organizers said in the Fall 2026 SLTC newsletter (https://signalprocessingsociety.org/community-involvement/speech-and-language-processing/newsletter/fall-2026-edition-speech-and-language-processing-technical-committee-sltc-newsletter) that the review process was still being shaped. Do not assume SLT's rules carry over.
- Last SLT call: https://attend.ieee.org/slt-2026/call-for-papers/ and https://attend.ieee.org/slt-2026/authors-instructions/ (SLT 2026, Palermo, December 13-16, 2026, now past; read 2026-12-27). Regular papers had double-blind review on OpenReview, six pages plus up to two for references, and a rebuttal of at most 2,000 characters; demo and challenge papers were single-blind and limited to three pages plus one.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, rebuttal/author-response format, and camera-ready requirements.
- Confirm the ASLI 2027 review workflow and portal on its own site; SLT 2026 used OpenReview.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at ASLI, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest current-cycle spoken language technology papers and explains the technical delta.
- [ ] The paper satisfies the current official template, anonymity, ethics, artifact, and rebuttal requirements.
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- A text-only method with synthetic speech attached and no test on real spoken input.
- Synthesis or dialogue claims resting on demo samples or an undescribed listening test.
- Claims for many languages or speaker groups when only one was tested.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving ASLI reviewers too little technical or empirical substance.

## Re-routing decision

If the paper misses ASLI's bar, compare against `interspeech` / `ieee-international-conference-on-acoustics-speech-and-signal-processing` / `conference-on-empirical-methods-in-natural-language-processing` / `annual-meeting-of-the-association-for-computational-linguistics`. Re-route based on contribution type, not prestige: theory to a theory venue, systems to a systems venue, application-heavy work to a domain venue, and early ideas to workshops or shorter tracks when the official CFP supports them.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] IEEE International Conference on Audio, Speech, and Language Intelligence (ASLI; formerly SLT)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / anonymity / ethics / AI-use / artifact / rebuttal / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
