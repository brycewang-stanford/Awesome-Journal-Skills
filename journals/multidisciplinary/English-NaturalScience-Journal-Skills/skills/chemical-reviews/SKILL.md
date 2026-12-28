---
name: chemical-reviews
description: "Use when targeting Chemical Reviews (Chem Rev) or deciding whether a chemistry review manuscript fits this ACS venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics. NOTE: Chemical Reviews considers manuscripts only by editor INVITATION or after an approved proposal; it does not publish primary-data papers."
---

# Chemical Reviews (chemical-reviews)

## Journal positioning

Chemical Reviews, published by the American Chemical Society, publishes comprehensive review articles across all areas of chemistry. The journal publishes definitive, exhaustive treatments of mature or rapidly evolving research areas — not opinion pieces, not progress reports, and not primary research articles. Chemical Reviews takes manuscripts by **two routes only**: an editor's invitation, or a proposal that the editors have approved. It does not consider manuscripts submitted without one or the other. Proposals are judged on timeliness, comprehensiveness, and author authority. Submitting primary experimental data here is a categorical mismatch.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the ACS submission system.

## When to trigger

- The author has received an invitation from Chemical Reviews editors, or is preparing an unsolicited review proposal.
- A comprehensive review of a chemistry sub-field needs evaluation against the Chem Rev standard (vs. `chemical-society-reviews` or `accounts-of-chemical-research`).
- A colleague asks whether a long, comprehensive manuscript is appropriate for Chemical Reviews.
- The author needs to understand why primary data or short reviews should be redirected.

## Scope & topic fit

- Comprehensive, critical surveys of an entire research area: synthesis, structure, mechanism, properties, and applications integrated across the literature.
- Thematic reviews that cover a major class of reactions, reagents, materials, or biological systems from a chemistry-centred perspective.
- Authoritative treatments of interdisciplinary areas where chemistry is central: chemical biology, materials chemistry, energy storage and conversion, environmental chemistry.
- Timely reviews of rapidly developing fields where a definitive synthesis of scattered primary literature adds high community value.
- Do NOT submit: progress reports on a single group's work (those belong in `accounts-of-chemical-research`), short thematic reviews (those may fit the Focus Review type here, or a Tutorial Review at `chemical-society-reviews`), or primary research papers of any kind.

## Method & evidence bar

- Comprehensiveness: the review must cover the primary literature with critical, not merely descriptive, analysis; gaps, controversies, and unresolved questions should be explicitly identified.
- Critical assessment: conflicting experimental results must be reconciled or the disagreement explained; the review should guide a non-specialist to an accurate picture of the field.
- Currency: the literature coverage should extend to recent publications, with newly published key papers included.
- Citation accuracy: all cited papers must be correctly described; mischaracterisation of prior work is a serious quality failure.
- Length: the guidelines set no specific length for a regular review, only coverage adequate to the subject. A Focus Review, the concise and forward-looking type, is capped at 20 published pages (about 60 double-spaced manuscript pages).
- Timing: the topic should not have been comprehensively and critically reviewed in the past three to four years.

## Structure & house style

- A substantial Introduction motivates the review: why this topic now, what questions it addresses, what the scope includes and explicitly excludes.
- Body sections are organised thematically, not chronologically; each section should carry a sub-thesis, not just a literature dump.
- A Conclusions and Outlook section identifies open questions, future directions, and the authors' informed opinion on where the field is heading.
- Figures, schemes, and tables should be original where possible; reproduced material requires rights clearance.
- ACS author guidelines govern citation style and formatting; re-check current requirements for SI, data availability, and figure permissions.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://researcher-resources.acs.org/publish/author_guidelines?coden=chreay (read 2026-12-27; page last updated 2026-12-18).
- Verified essentials, as of that date:
  - Proposal route: submit ACS's proposal template through the ACS Publishing Center, five pages at most, with a 2-3 page topical outline, previous reviews of the subject, five related papers by the authors, and estimated length and references. A decision usually takes up to two months. Recommend at least five reviewers with a proposal or an invited review.
  - Abstract: one paragraph of 100-200 words. A numbered table of contents, a short biography for each author, and an original TOC graphic are required.
  - The Introduction must state scope, limitations, and the years of literature covered; the review must include critical analysis and future directions.
  - A cover letter and a conflict-of-interest statement are required; AI use for text or images is disclosed in the Acknowledgments. Open-access fees were not checked.
- Confirm rights clearance process for figures reproduced from primary literature.
- Verify conflict-of-interest, funding disclosure, and AI-use policy requirements.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] This manuscript is a comprehensive critical review, not a primary research paper or a progress report on one group's work.
- [ ] If unsolicited: a proposal was submitted and received positive editorial response before the full manuscript was written.
- [ ] The literature coverage is comprehensive (not cherry-picked), critical (not merely descriptive), and current.
- [ ] Conflicts, controversies, and open questions are explicitly addressed, not glossed over.
- [ ] Figures reproduced from the primary literature have rights clearance (or are original).

## Common desk-reject triggers

- Submission of a primary research paper (any article reporting new experimental or computational results not yet published).
- A full manuscript sent without an invitation or an approved proposal; the guidelines say these are not considered.
- A review that covers only one group's contributions rather than the full field — this belongs in `accounts-of-chemical-research`.
- A short thematic overview that is not comprehensive within its stated scope (minireviews, highlights) — consider a Focus Review proposal, or a Tutorial Review proposal to `chemical-society-reviews`, which does not take mini-reviews either.
- A review with literature coverage that stops substantially short of recent developments, missing key papers.

## Re-routing decision

- Primary research data, new reactions, or new compounds → `journal-of-the-american-chemical-society`, `angewandte-chemie-international-edition`, or `nature-chemistry` depending on significance.
- A concise account of the author's own research program → `accounts-of-chemical-research` (by invitation or accepted proposal).
- A shorter critical or tutorial review → `chemical-society-reviews` (RSC; proposal form first), or a Focus Review proposal to Chemical Reviews itself.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Chemical Reviews
[Topic tags] <2–3 closest topics>
[Method/evidence] <is this a comprehensive critical review with current literature coverage — and is it invited or proposal-approved?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <proposal submission process / length / figure rights / disclosure / AI-use policy>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
