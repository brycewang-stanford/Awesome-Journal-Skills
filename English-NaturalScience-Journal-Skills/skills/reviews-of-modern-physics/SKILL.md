---
name: reviews-of-modern-physics
description: Use when targeting Reviews of Modern Physics (RMP) or deciding whether a physics review manuscript fits this authoritative APS synthesis venue, where about half the reviews are invited and most others are proposed in advance. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Reviews of Modern Physics (reviews-of-modern-physics)

## Journal positioning

Reviews of Modern Physics is the APS journal of record for definitive, comprehensive reviews of established physics subfields and emerging paradigms. Its review Articles and Colloquia are the authoritative reference that physicists cite when synthesizing a topic rather than reporting new results. Approximately half of the reviews are invited; most of the others are proposed in advance by their authors and encouraged by an editor. Primary research manuscripts are entirely outside scope. RMP readership spans physics at large — both specialists deepening their command of a topic and non-specialists entering an adjacent area — so every article must be pedagogically lucid and conceptually complete.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the APS site and the RMP submission system.

## When to trigger

- An author has received an invitation from RMP editors to write a Review or Colloquium.
- A physicist is responding to an RMP editorial inquiry and needs to understand the journal's scope, format expectations, and quality bar.
- An author is preparing an RMP proposal (the normal route without an invitation) and needs to know whether RMP or an alternative review venue is appropriate.
- A primary-research manuscript is being mis-targeted here and needs re-routing.

## Scope & topic fit

- Colloquia: focused, relatively concise treatments of a topic of broad current interest, accessible to non-specialists across physics; typically address a conceptual question rather than survey an entire subfield.
- Articles (reviews): comprehensive, definitive surveys of an established area or a rapidly maturing new one, expected to serve as the community reference for years. The editors also seek tutorial articles from topical schools and, very selectively, articles that offer a broad new framework for a field.
- Topics span all of physics: condensed matter, particle and nuclear physics, AMO, quantum information, astrophysics and cosmology, statistical physics, biological physics — breadth of interest to the wider APS community is required.
- Interdisciplinary and foundational topics (e.g., quantum computing foundations, topological phases, gravitational-wave science, AI-in-physics methods) are appropriate when a definitive synthesis would serve the community.
- Primary experimental or theoretical research results not embedded in a broader synthesizing context are outside scope.

## Method & evidence bar

- An Article must achieve completeness within its stated scope (a Colloquium is not expected to be comprehensive, but must place its subject in the context of related work): major results, competing theoretical frameworks, and unresolved controversies must all be represented with appropriate balance.
- Historical and conceptual context is expected; RMP articles are read for orientation and education, not only reference retrieval.
- All cited claims must trace to the primary literature; the review is the secondary source, not an independent data source.
- Quantitative claims (parameter values, precision bounds, benchmark results) must cite the most current authoritative primary literature; the review authors are responsible for flagging areas where the field remains unsettled.
- Pedagogical derivations of key results are expected to be self-contained and correct; RMP articles are refereed for technical accuracy as well as synthesis quality.

## Structure & house style

- Colloquia typically follow a tighter, more essay-like structure with an accessible introduction; Reviews may use a hierarchical section structure appropriate to a book-chapter level of depth.
- Both article types require a concise abstract that is accessible to the broad physics community, not just the subfield.
- References are author-year in the text and alphabetical in the list, unlike every other Physical Review journal.
- Display items (figures, equations, tables) are numerous and integral; RMP articles are typically long-form and figure-rich by design.
- The conclusion or outlook section should clearly identify open questions, controversies, and future directions — this distinguishes an RMP article from a textbook chapter.
- An Article's reference list should be comprehensive, with seminal original papers as well as recent developments; a Colloquium's references need only place the subject in the context of related work.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://journals.aps.org/rmp/authors (read 2026-12-27).
- Verified essentials, as of that date:
  - Article: 50,000 words (about 50 printed pages). Colloquium: 20,000 words. The page states no abstract word limit.
  - Proposal of about 2-5 pages through the APS Submission Server: title, authors, abstract, table of contents and outline, 20-30 key references by topic, author expertise, timeliness, and how the review goes beyond cataloging. Commissioned authors have one year to deliver before the topic reservation may lapse.
  - Single-anonymized review; substantive AI use disclosed in the paper; initial submission preferably a two-column PDF with embedded figures.
  - Subscription journal with no gold open-access option, so no APC (https://journals.aps.org/authors/apcs).
- Confirm article type (Article vs. Colloquium) with the editor before drafting, as length and structure differ significantly.
- Re-check APS data/code/software sharing expectations if computational results are included.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] Confirm receipt of an editorial invitation, or an editor's encouragement of a submitted proposal, before preparing a full manuscript; submitting unsolicited primary data here is a category error.
- [ ] The article synthesizes a field or conceptual question rather than reporting new primary results.
- [ ] The introduction is accessible to a physicist outside the subfield without subfield-jargon barriers.
- [ ] All major competing frameworks and unresolved controversies are represented with balance.
- [ ] The outlook section identifies genuine open questions rather than listing obvious next experiments.
- [ ] For an Article, reference coverage is comprehensive and no major community-recognized contribution is omitted; for a Colloquium, the references set the subject in context.

## Common desk-reject triggers

- Primary-research papers; these are outside scope by design.
- Review manuscripts that focus primarily on a single author's or group's work rather than surveying a topic to which many have contributed; the author page rules these out explicitly.
- Articles with an introduction inaccessible to physicists outside the specialty, contradicting RMP's cross-physics readership mandate.
- Reviews that do not address competing interpretations or unresolved controversies, presenting only the authors' preferred framework.
- Manuscripts that are essentially a repackaged PhD thesis or grant report rather than a community-oriented synthesis.

## Re-routing decision

Unsolicited primary research in physics belongs at `physical-review-letters` (broad significance, Letter format), `physical-review-x` (high-impact, longer-form), or the appropriate subfield archival journal (`physical-review-b`, `physical-review-d`). For a broad authoritative physics review in the IOP tradition, `reports-on-progress-in-physics` is the closest alternative; its reviews are also normally commissioned, and it accepts proposals. For a concise conceptual synthesis aimed at a broad non-specialist physics readership, `nature-physics` accepts Reviews and Perspectives in a shorter format.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Reviews of Modern Physics
[Topic tags] <2–3 closest topics>
[Method/evidence] <is this an invited or proposed synthesis of a field, not new primary data?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <invitation or proposal status / Colloquium vs. Article type / length / author-year references>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
