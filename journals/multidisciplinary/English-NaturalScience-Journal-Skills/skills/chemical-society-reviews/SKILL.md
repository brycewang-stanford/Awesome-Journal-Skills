---
name: chemical-society-reviews
description: "Use when targeting Chemical Society Reviews (Chem Soc Rev) or deciding whether a chemistry review manuscript fits this RSC venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics. NOTE: Chem Soc Rev publishes reviews, tutorial reviews, and viewpoints, not primary research; uninvited reviews start with a proposal form."
---

# Chemical Society Reviews (chemical-society-reviews)

## Journal positioning

Chemical Society Reviews is published by the Royal Society of Chemistry and, like `chemical-reviews` (ACS), is devoted to reviews across chemistry. It publishes Reviews, Tutorial Reviews, and short opinion-based Viewpoints across the full scope of chemistry, with an emphasis on accessible, pedagogically valuable treatments that help specialists and non-specialists alike understand the state and future of a research area. Unlike Chemical Reviews, Chem Soc Rev explicitly cultivates the Tutorial Review format, making it a natural target for reviews that aim to teach as well as synthesise. The journal welcomes proposals from the community as well as commissioning reviews; an uninvited review starts with a completed proposal form, not a full manuscript.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the RSC submission portal.

## When to trigger

- The author names Chem Soc Rev or Chemical Society Reviews as the target venue.
- A chemistry review needs evaluation against the RSC versus ACS (`chemical-reviews`) review-journal choice.
- An author wants to write a tutorial review aimed at advanced undergraduates, graduate students, and chemists new to a field.
- The author needs Chem Soc Rev's desk-reject risks and alternative-venue guidance.

## Scope & topic fit

- Critical reviews of research areas in any branch of chemistry: organic, inorganic, physical, materials, biological, environmental, and analytical chemistry.
- Tutorial reviews that introduce a methodology, concept, or research area in a pedagogically structured way, suitable for graduate students and non-specialists.
- Emerging interdisciplinary areas where chemistry interfaces with biology, materials science, or energy research.
- Reviews that critically compare competing methodologies, highlight controversies, and chart future directions.
- Do NOT submit: primary research articles, progress reports exclusively covering one group's work, or minireview-scale items — those belong elsewhere in the RSC portfolio (the short Viewpoint format is for opinion, not a mini-review).

## Method & evidence bar

- Reviews can be substantial or focused, so a clear scope statement is essential; the guidelines give a recommended maximum of 45 pages for Reviews and typically up to 15 for Tutorial Reviews.
- Critical analysis is expected: the review should evaluate and compare primary results, not simply catalogue them; disagreements in the literature should be addressed.
- Tutorial reviews must achieve a balance between accessibility (starting from first principles) and depth (reaching the research frontier).
- Literature coverage must be current and not selective to the author's own group; independent, balanced citation practice is expected.
- A Tutorial Review must supply a "key learning points" box with up to five points.
- Reviews and Tutorial Reviews must not contain original, unpublished research, and articles that only summarise without author analysis are ruled out.

## Structure & house style

- RSC house style: numbered references. The RSC Word and LaTeX templates are optional; accepted papers are typeset to house style.
- The abstract is a single paragraph of around 50-250 words. A table of contents entry (graphical abstract) is required, but only at the revision stage.
- Tutorial Reviews carry the key learning points box, supplied on submission at the start of the review or as a separate document, then an essential introduction to the field followed by the most important recent advances.
- Reviews follow a more flexible structure; it is good practice to open with a clear scope statement and close with a substantive Outlook section.
- Structured comparison tables and summary boxes help non-specialist readers; apart from the Tutorial Review key learning points box, the guidelines do not ask for them.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.rsc.org/publishing/publish-with-us/publish-a-journal-article/chem-soc-rev (rsc.org refuses automated reads; read 2026-12-27 as an archive snapshot of 2026-12-15, plus a 2026-12-07 snapshot of the journal page, https://www.rsc.org/publishing/journals/chem-soc-rev).
- Verified essentials, as of those versions:
  - Proposal first: a completed proposal form (separate forms for Reviews and Tutorial Reviews) goes through the online submission system. For a Viewpoint, contact the editorial office.
  - Length: Reviews up to a recommended 45 pages (longer ones can be considered), Tutorial Reviews typically up to 15 with no strict reference limit, Viewpoints up to 4 with up to three display items.
  - Graphics: use new ones where possible and aim for no more than 20% reused from published work, with a brief justification if you exceed it.
  - Submit with a cover letter (it is sent to reviewers) and a data availability statement, which is required for all articles; the guidelines give wording for reviews with no new data.
  - Table of contents entry, at revision: a graphic of at most 8 cm x 4 cm at 600 dpi, original and unpublished, plus 1-2 sentences of at most 250 characters.
  - Hybrid, with no submission fee and no charge on the subscription route. Open access costs £3,100 plus tax for submissions in 2026 and £3,200 for submissions from 1 January 2027 (the 2027 rate comes from a search rendering of https://www.rsc.org/publishing/open-access/payments-and-funding).
- The peer-review anonymity model was not found on these pages; ask the editorial office if it matters to you.
- Verify figure reproduction permissions and the RSC rights clearance process.
- Check competing-interests, funding, and AI-use disclosure requirements.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] The manuscript is a Review or Tutorial Review, not a primary research paper, and its proposal has been accepted (or it was invited).
- [ ] The scope is clearly defined at the outset and the coverage is balanced — not skewed toward the authors' own contributions.
- [ ] Literature coverage is current; key recent papers are included and accurately described.
- [ ] If a tutorial review: the key learning points box (up to five) is present and the progression from first principles to research frontier is logical.
- [ ] The data availability statement is written, and a graphical abstract is planned for the revision stage.

## Common desk-reject triggers

- Submission of primary research data in any form — Chem Soc Rev publishes reviews and opinion-based Viewpoints only.
- A review that substantially covers only the authors' own group's work, without broad literature synthesis.
- A scope so narrow (e.g., one reaction on one substrate class) that it constitutes a long research article rather than a review.
- Missing critical analysis: a literature list presented without evaluation, comparison, or identification of open questions.
- Outdated literature coverage with many recent key contributions missing.

## Re-routing decision

- Comprehensive, exhaustive treatment of a major chemistry field → `chemical-reviews` (ACS; by invitation or approved proposal only).
- A concise account of the author's own research program → `accounts-of-chemical-research` (by invitation or accepted proposal).
- Primary research with mechanistic significance and broad interest → `journal-of-the-american-chemical-society`, `angewandte-chemie-international-edition`, or `nature-chemistry`.
- A short highlight or minireview → a ChemComm Review (RSC; the short format that replaced its Highlights) or a Concept in Chemistry — A European Journal (Chemistry Europe/Wiley; send the review proposal form first); `acs-central-science` takes review-type Outlooks only by invitation or accepted proposal.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Chemical Society Reviews
[Topic tags] <2–3 closest topics>
[Method/evidence] <is this a critical or tutorial review with balanced, current literature coverage — or is it primary data?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <proposal vs. full-manuscript submission / RSC template / length / graphical abstract / figure rights / disclosure>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
