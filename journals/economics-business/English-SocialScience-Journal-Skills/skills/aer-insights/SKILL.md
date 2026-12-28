---
name: aer-insights
description: "Use when targeting AER: Insights or deciding whether a short-format economics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics."
---

# AER: Insights (aer-insights)

## Journal positioning

AER: Insights is the American Economic Association's short-format, general-interest journal. It publishes a single crisp, important idea — one well-identified result or one sharp theoretical point — executed cleanly and concisely, for the same discipline-wide readership as AER. The editorial culture is built around focus and speed: a tight paper that makes one point convincingly, with a faster process (after review the first decision is reject or conditional accept, with no traditional revise-and-resubmit), not a full omnibus paper padded to short length.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the AEA site and the ScholarOne submission system.

## When to trigger

- The author names AER: Insights as the target venue, or has a single strong result that does not need a full-length paper.
- A paper makes one clean, general-interest point and the author is deciding between Insights and a full AER / AEJ submission.
- A full-length manuscript is really one idea wrapped in supporting material that could be cut to a focused short paper.
- The author needs Insights' desk-reject risks and a credible full-length / field alternative list.

## Scope & topic fit

- One well-identified empirical result of general interest, across any field of economics.
- One sharp theoretical insight, surprising fact, or methodological point that can stand alone.
- A clean re-examination or decisive test that settles or reframes a specific question concisely.
- Not multi-essay omnibus papers, exhaustive field surveys, or projects that require many moving parts to make their case.

## Method & evidence bar

- The single result must clear the same general-interest and identification bar as AER — short format is not a lower bar, only a narrower scope.
- Identification must be clean and self-contained: the one result should be convincing without a large battery of auxiliary analyses.
- Robustness should be focused and decisive — the essential checks that protect the single claim, not an exhaustive appendix.
- Data and code transparency is mandatory; the AEA data and code availability and verification policy applies, with deposit checked before acceptance.

## Structure & house style

- The paper is short by design: a compact introduction, the single result, the minimal supporting analysis, and a brief discussion — ideally built around one figure or table (five exhibits is the maximum).
- The introduction states the one point, why it is general-interest, and why it is convincing, with no padding.
- AER: Insights enforces a word cap, an exhibit cap, and a 100-word abstract; the AEA Style Guide (optional at submission, required once accepted) allows no significance asterisks in tables; keep the main text disciplined. The paper must be self-contained: data sources, methods, and proofs stay in the paper, in-paper appendices count toward the word cap, and the Supplemental Appendix takes only nonessential material.
- Exhibits should make the single result legible at a glance; the whole paper is organized around that exhibit.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.aeaweb.org/journals/aeri/submissions (read 2026-11-23, as recorded in the depth pack's source map).
- Data and code policy: https://www.aeaweb.org/journals/data/data-code-policy.
- Verified essentials, as of that date:
  - Every manuscript must be anonymized, because the AEA is running a three-year trial of author-anonymized review: title and abstract on page 1, with names, affiliations, and acknowledgements in a separate "title page" PDF. The editorial-policy page still describes single-blind review.
  - Length: 7,000 words with no exhibits, minus 200 words per exhibit, and at most five exhibits of one page each. Papers over the cap are returned without review, and a word-count PDF is required. Abstract at most 100 words.
  - Submission fee: AEA members USD 200 / 100 / 0, nonmembers USD 300 / 200 / 0 (high- / middle- / low-income country), with 50 percent refunded if rejected without review; USD 15 per typeset page on publication.
  - A Disclosure Statement PDF from each author, or the paper is not reviewed. AI use is described at submission; field experiments need an AEA RCT Registry number.
- For the full workflow install `aer-insights-skills`.
- Re-check the word and exhibit caps, fee tier, and anonymization rules; the length cap is the defining constraint. The AEA pages read do not mention JEL codes; the ScholarOne form may still ask for them.
- Re-check the current data/code deposit and verification workflow (openICPSR / AEA Data Editor) — enforced before acceptance.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the single, general-interest point the paper makes.
- [ ] The contribution is one clean result, not an omnibus of loosely related findings.
- [ ] The result clears AER-level general interest and identification despite the short format.
- [ ] The paper is within the current length limit and organized around one exhibit.
- [ ] Data and code are ready for the AEA availability + verification workflow.

## Common desk-reject triggers

- A full-length paper compressed into short format — multiple results, many tables, padded narrative.
- A single result that is too narrow or field-specific to clear the general-interest bar.
- Identification that depends on a large supporting apparatus the short format cannot carry.
- Over-length submissions or papers that read as a "note" with no surprising or consequential point.

## Re-routing decision

- A single idea that needs full development → `american-economic-review`, `quarterly-journal-of-economics`, or `journal-of-political-economy`.
- Strong but narrower applied micro → `aej-applied-economics` or `review-of-economics-and-statistics`; policy-facing → `aej-economic-policy`.
- Macro/growth → `aej-macroeconomics`; micro theory → `aej-microeconomics`.
- Field-leading specialist short results → the relevant top field journal (`journal-of-labor-economics`, `journal-of-public-economics`).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] AER: Insights
[Topic tags] <2–3 closest topics>
[Method/evidence] <is this one clean, general-interest result that fits the short format?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <length limit / submission system / fee / JEL / data-code policy>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
