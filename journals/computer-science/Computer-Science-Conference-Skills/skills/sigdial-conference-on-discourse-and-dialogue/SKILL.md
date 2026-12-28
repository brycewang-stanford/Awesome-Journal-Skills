---
name: sigdial-conference-on-discourse-and-dialogue
description: Use when targeting SIGDIAL Conference on Discourse and Dialogue (SIGDIAL) or deciding whether a computer-science manuscript fits this venue. Encodes conference fit, framing, evidence bar, submission-cycle checks, review process, and desk-reject risks for dialogue systems.
---

# SIGDIAL Conference on Discourse and Dialogue (SIGDIAL)

Formal name on the official call: Annual Meeting of the Special Interest Group on Discourse and Dialogue.

## Conference positioning

SIGDIAL is the annual meeting of SIGdial, the joint ACL and ISCA special interest group on discourse and dialogue, covering dialogue, discourse, conversational agents, interaction, evaluation, and spoken/written communication. It rewards a dialogue paper with interaction-aware evaluation rather than isolated text-generation examples. Treat this skill as a **fit / venue-selection / re-framing** tool for conference submission strategy, not as a substitute for the current year's CFP, author kit, ethics policy, or submission portal.

Because CS conferences change deadlines, templates, page limits, review workflow, artifact rules, AI-use policy, and rebuttal formats every cycle, always verify the live official instructions before making a submission-ready recommendation. Start from the official source anchor recorded for this venue in `../../resources/conference-roster.md` and `../../resources/official-source-map.md`.

## When to trigger

- The author names SIGDIAL / SIGDIAL Conference on Discourse and Dialogue as the target venue.
- A manuscript in dialogue needs a conference-fit read before being formatted or submitted.
- The paper must be re-framed from journal style or arXiv style into a selective CS conference narrative.
- The author needs an evidence-gap, paper-type, anonymity, or re-routing diagnosis for this venue.

## Scope & topic fit

- Core fit: dialogue, discourse, conversational agents, interaction, evaluation, and spoken/written communication.
- Best submissions make a precise contribution type visible: algorithm, theorem, system, dataset, benchmark, empirical finding, design artifact, tool, or socio-technical analysis.
- The paper should explain why the result matters to SIGDIAL's reviewers, not just why it is interesting to the authors' lab or product context.
- Position related work against the most recent conference-cycle papers in this venue and its closest siblings; do not rely on stale comparisons.
- If the contribution is interdisciplinary, state which part is CS research and which part is domain evidence.

## Venue-specific calibration

- Contribution hook to foreground: match the paper type. Long papers report "substantial, original, completed" work, with concrete evaluation and analysis where appropriate; short papers make one focused point, which may be a negative result; demo descriptions show a system, what it does, and why it matters to this community.
- Scope vocabulary to use naturally in the abstract and introduction: dialogue, discourse, conversational agents, interaction, evaluation, and spoken/written communication.
- Official anchor domain: www.sigdial.org. Quote annual rules only after opening that source and the current-year CFP/author kit.

## Close-neighbor routing guardrail

- Use this profile only when the central contribution concerns dialogue or discourse and the author
  can say why SIGDIAL reviewers are its primary audience.
- Closest roster neighbors to compare before final routing:
  `european-chapter-of-the-association-for-computational-linguistics` (EACL),
  `international-natural-language-generation-conference` (INLG),
  `joint-international-conference-on-computational-linguistics-language-resources-and-evaluation`
  (LREC-COLING, a 2024-only joint edition; LREC and COLING now run separate calls),
  `starsem-conference-on-computational-semantics` (*SEM). Break ties by contribution type,
  evidence shape, reviewer community, and the current official CFP from www.sigdial.org.

## What distinguishes this venue from its closest siblings

- **What it takes.** Dialogue systems, conversational modeling, and discourse structure, in text or speech.
- **Real neighbors.** ACL / EMNLP / NAACL (NLP family) and IEEE ASLI, formerly SLT (spoken dialogue).
- **Routing.** Send conversational-AI/discourse work here; general NLP to the ACL family.

## SIGDIAL-specific routing detail

- Prefer SIGDIAL when the contribution is dialogue state, turn-taking, discourse structure, spoken/written interaction, conversational evaluation, or user-facing agent behavior.
- Route generic generation without interaction structure to INLG or ACL-family venues.
- SIGDIAL evidence should evaluate conversation-level behavior, interaction breakdowns, dialogue policy, annotation reliability, and human or simulated-user protocol.

## Method & evidence bar

- Use task-appropriate baselines, multiple datasets or languages when the claim is broad, and error analysis that explains model behavior.
- For LLM work, control for data leakage, prompt sensitivity, evaluation contamination, and human-evaluation reliability.
- For corpora and annotation schemes, document annotation, licensing, quality control, and intended use.
- For SIGDIAL, the evidence must support the venue-specific signature: a dialogue paper with interaction-aware evaluation rather than isolated text-generation examples.
- Include limitations, negative results, compute/resource reporting, data provenance, and ethics details when they affect the claim.

## Structure & house style

- State the dialogue or discourse phenomenon, task, or system behavior before the model name.
- Use evaluation sections that answer research questions, not a tour of every benchmark run.
- Use the current official template exactly; do not guess page limits, font sizes, supplement rules, anonymity exceptions, or camera-ready requirements from old cycles.
- The introduction should answer: problem, why now, what is new, why this venue, and what evidence proves the claim.
- Put the strongest result in the main pages; corpora, code, videos, or sound files are welcome as supplements, but reviewers need not read appendices.

## Official-cycle checklist

- Official call for papers, newest edition: https://2026.sigdial.org/calls/main_conference/ (SIGDIAL 2026, read 2026-12-27). Group home: https://www.sigdial.org/
- Verified for SIGDIAL 2026 only (27th meeting, Atlanta, August 2-5, 2026, already held). sigdial.org showed only a 2025 call for proposals to host SIGDIAL 2027, with no call for papers, place, or dates:
  - Long papers up to 8 pages and short papers up to 4, excluding references and appendices, plus one page in the final version; demo descriptions up to 4 pages including references. Two-column ACL format.
  - Double-blind for long and short papers; demo descriptions are not anonymous. Optional limitations and ethics sections do not count toward the 8 pages.
  - Work under review or published elsewhere was not accepted. Accepted papers had to be presented in person, apart from approved exceptions.
- Re-check the current cycle's CFP, author kit, submission system, abstract/paper deadlines, page limits, supplementary-material rules, anonymity policy, dual-submission policy, ethics policy, AI-use policy, artifact/code/data expectations, whether authors may respond to reviews (the 2026 call describes no response phase), and camera-ready requirements.
- Confirm the review workflow and portal: SIGDIAL 2026 took direct submissions through Softconf/START, with a title-and-abstract deadline one week before the PDF, and also accepted commitments of papers already reviewed in ACL Rolling Review.
- Check whether accepted papers require in-person presentation, separate registration, artifact badges, proceedings copyright, or post-acceptance release forms.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence states why this manuscript belongs at SIGDIAL, using the venue's scope rather than generic "top conference" language.
- [ ] The claim is calibrated to the evidence: no broader than the datasets, proofs, systems, user studies, deployments, or threat model support.
- [ ] Related work includes the nearest recent dialogue and discourse papers and explains the technical delta.
- [ ] The paper satisfies the current ACL template, the length limit for its type, and anonymity (long and short papers only).
- [ ] The main paper is self-contained enough for reviewers to evaluate novelty and correctness without hunting through external links.

## Common desk-reject triggers

- Evaluation that is only a prompt table or cherry-picked dialogue examples.
- Missing dataset documentation, licensing, or annotation reliability.
- Interaction claims supported only by turn-level or text-similarity metrics.
- Formatting, anonymity, dual-submission, external-link, or supplement violations under the current-year policy.
- A contribution framed for a neighboring field while giving SIGDIAL reviewers too little technical or empirical substance.

## Re-routing decision

Better fit elsewhere: `international-natural-language-generation-conference` for generation, `interspeech` or IEEE ASLI (see `ieee-spoken-language-technology-workshop`) for speech-led work, `starsem-conference-on-computational-semantics` when meaning is the core, and LREC for a corpus paper. ACL and EMNLP are broader and more competitive, not a fallback.

Focused result or working system: a SIGDIAL short paper or demo description.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] SIGDIAL Conference on Discourse and Dialogue (SIGDIAL)
[Contribution type] algorithm / theory / system / dataset / benchmark / empirical / design / security / other
[Main evidence gap] <single most important missing proof, experiment, study, artifact, or policy check>
[Official items to re-check] CFP / author kit / deadline / format / paper type / anonymity / limitations and ethics sections / AI-use / camera-ready
[Top rejection risk] <venue-specific risk>
[Re-route suggestion] <better-matched conference or journal if not a fit>
```
