---
name: journal-of-economic-perspectives
description: Use when targeting Journal of Economic Perspectives (JEP) or deciding whether an accessible perspective article or proposal fits this venue. Encodes the journal's fit, framing, contribution bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Journal of Economic Perspectives (journal-of-economic-perspectives)

## Journal positioning

JEP is the American Economic Association's accessible, communication-first journal. It publishes non-technical articles, some grouped in symposia, that explain economic ideas, evidence, and debates to the broad community of economists — readers across all fields, not specialists in the author's subfield. The contribution is an original, opinionated perspective grounded in frontier scholarship and explained clearly; most articles are solicited by the editors, and the prized quality is communication, not original estimation or technical apparatus.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting or proposing, re-check the live author instructions on the AEA site and the editorial submission system.

## When to trigger

- The author wants to write or propose a JEP article, or has an accessible synthesis aimed at all economists.
- A scholar wants to communicate a literature, debate, or set of facts to a general economist audience without heavy technical machinery.
- A technical paper's broad message could become an accessible companion piece for the profession at large.
- The author needs JEP's symposium/proposal route, desk-reject risks, and a credible accessible-venue alternative list.

## Scope & topic fit

- Accessible accounts of an economic topic, debate, policy area, or empirical regularity for non-specialist economists.
- Symposium contributions organized around a theme, giving the reader a balanced map of what is known and contested.
- Perspective pieces that frame a field's big ideas. ("Recommendations for Further Reading" is a standing feature written by the managing editor, not a submission route.)
- Not book reviews, literature reviews (JEP says it does not publish them; that is JEL's role), highly mathematical papers, or research-intensive papers on narrow topics.

## Method & evidence bar

- Communication is the filter: the article must be readable by any economist, explaining ideas and evidence without jargon, heavy notation, or original estimation.
- It should argue for the author's point of view, explain how recent work shaped that view, and set out where other views depart, conveying magnitudes and intuition rather than deriving results.
- Claims must be accurate and well-sourced even though the prose is non-technical; judgment and fair treatment of other views matter more than new results.
- No new structural model, theorem, or regression table is expected; technical apparatus is minimized by design.

## Structure & house style

- Pitch by proposal / symposium fit first: a clear topic, the intended takeaway for a general economist, and why it belongs in JEP.
- The article leads with the question and its stakes, then walks the reader through the key ideas, evidence, and open debates in plain prose.
- JEP uses minimal technical apparatus: few or no equations, light on tables, figures used for intuition; references support but do not dominate.
- The tone is explanatory and openly takes a position while treating other views fairly; the reader should leave understanding the topic, not navigating a technical proof.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.aeaweb.org/journals/jep/submissions and https://www.aeaweb.org/journals/jep/editorial-policy (read in full 2026-12-27, per the JEP depth pack's source map).
- Verified essentials, as of that date:
  - Email a 2-5 page proposal (Word or PDF) to jep@aeapubs.org; JEP advises against writing an unsolicited full manuscript, though a paper that already exists can be sent the same way. Most articles are solicited, and about 10-15 percent begin as unsolicited proposals.
  - Every author provides a disclosure statement, even with nothing to disclose. Any AI use in preparing the manuscript, editing included, is described at submission, and AI cannot be an author.
  - Data and code are provided before acceptance where the article has empirical content.
  - Not stated: submission fee, article or abstract length, JEL codes, reference style, and blinding. JEP has no public style guide.
- For the full workflow install `jep-skills`.
- Re-check the proposal instructions and the current editors before writing.
- Settle length, abstract, figure, and reference conventions with the editors once a proposal is accepted, and re-check the AEA disclosure policy.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the takeaway a non-specialist economist should leave with.
- [ ] The contribution is an accessible, argued perspective, not original estimation, theory, or a literature review.
- [ ] The prose is jargon-free and readable across fields; technical apparatus is minimized.
- [ ] A 2-5 page proposal goes to the editors before any new full draft is written.
- [ ] Length, figures, and references follow the editors' guidance; disclosure statements and any AI-use note are ready.

## Common desk-reject triggers

- A technical research paper submitted as if it were a JEP article.
- An exhaustive, citation-heavy literature review that belongs in JEL rather than an accessible perspective.
- Jargon, heavy notation, or original estimation that the general-economist audience cannot follow.
- A narrow or op-ed-style piece that ignores other views, rests on no frontier scholarship, or has no general-interest takeaway.

## Re-routing decision

- An authoritative literature review → `journal-of-economic-literature`.
- Original empirical or theoretical contributions → `american-economic-review`, `quarterly-journal-of-economics`, `journal-of-political-economy`, or the AEJ that matches the field (`aej-applied-economics`, `aej-economic-policy`, `aej-macroeconomics`, or `aej-microeconomics`).
- A single crisp new result → `aer-insights`; policy-facing original work → `aej-economic-policy`.
- A field-specific accessible piece → the relevant field outlet or annual-review series.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Journal of Economic Perspectives
[Topic tags] <2–3 closest topics>
[Method/evidence] <is this an accessible, argued perspective for a general-economist audience?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <proposal route / editors / disclosure statements / AI-use note / data and code>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
