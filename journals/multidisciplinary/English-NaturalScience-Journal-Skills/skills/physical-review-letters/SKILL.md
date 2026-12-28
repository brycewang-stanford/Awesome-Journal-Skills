---
name: physical-review-letters
description: Use when targeting Physical Review Letters (PRL) or deciding whether a physics manuscript fits this Letter-format, broad-importance venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Physical Review Letters (physical-review-letters)

## Journal positioning

Physical Review Letters is the APS flagship Letters journal and publishes short papers across all of physics. Every accepted Letter must significantly advance fundamental or applied physical science by meeting at least one of four stated criteria: open a new research area or a new avenue within an established one; solve, or make essential steps towards solving, a critical problem; introduce techniques or methods with highly significant impact; or be of unusual intrinsic interest to PRL's broad audience. The length limit is firm (editors grant waivers only for a convincing case), and authors must re-check the current official limit before preparing a manuscript. PRL's audience is genuinely cross-subfield, so a specialist result needs a clear case under one of those criteria. Unusual interest to the broad audience is only one of the four, but the author page also asks that the work combine impact, innovation, and interest (https://journals.aps.org/prl/authors, read 2026-12-28).

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the APS site and the Physical Review Letters submission system.

## When to trigger

- The author is targeting PRL for a concise result with claimed broad physics significance.
- A manuscript has been rejected from Nature/Science and the author is deciding between PRL and a Physical Review subfield journal (PRB, PRD, PRC, PRE).
- A result is complete and timely but the author is unsure whether it meets one of PRL's acceptance criteria versus being appropriate for `physical-review-b`, `physical-review-d`, or `prx-quantum`.
- The author needs PRL's length rules and significance heuristics before beginning the manuscript.

## Scope & topic fit

- Fundamental results across all subfields of physics: condensed matter, atomic/molecular/optical, high-energy/particle, nuclear, gravitation, astrophysics, plasma, biological physics, quantum information — when the result has implications beyond the parent subfield.
- Experimental discoveries and precise measurements that shift paradigms or resolve long-standing controversies with broad physics relevance.
- Theoretical results that introduce new physical concepts, symmetries, or exact solutions with applicability across contexts.
- Quantum information and quantum technology results when the physics significance is broadly articulable (for narrower QIS focus, `prx-quantum` may be more appropriate).
- Cross-disciplinary physics — novel applications of physical methods or principles to biology, chemistry, or complex systems — when the physics insight is primary.

## Method & evidence bar

- The result must be complete and convincing within the Letter. A longer companion is allowed: APS welcomes joint submissions pairing a PRL Letter with a fuller Regular Article in another Physical Review journal, declared in both cover letters.
- Experimental papers require full statistical rigor: error bars, systematic-uncertainty budgets, and confidence in the quoted precision; single-event claims need extraordinary evidence.
- Theoretical papers must present either exact results or clearly bounded approximations with explicit validity conditions; numerical computation needs an explicit case under PRL's criteria.
- Supplemental Material is permitted for technical details that do not alter the completeness of the main text, but the main Letter must stand independently.
- Data and code availability expectations are increasing; re-check current APS data-sharing and reproducibility policies.

## Structure & house style

- The Letter core is limited to 3,750 words (about four journal pages between the abstract and the Acknowledgments; figures, tables, and displayed equations count as word equivalents), plus up to two pages of End Matter that do not count.
- The opening paragraph must immediately state the physical question, why it matters broadly, and what the main result is; PRL readers scan opening paragraphs to decide relevance outside their specialty.
- No subfield jargon in the abstract or opening paragraph; the significance must be articulable to a physicist working in a different APS division.
- Supplemental Material can carry derivations, parameters, and multimedia, but it must not be used to get around the length limit; editors may ask for parts of it to move into the main text or End Matter.
- Display items (figures, tables) must be minimal and maximally informative; PRL is not a venue for exhaustive parameter sweeps — show the key result cleanly.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://journals.aps.org/prl/authors (depth-pack source map verified 2026-12-27; acceptance criteria and joint-submission rules read at https://journals.aps.org/prl/about and the author page on 2026-12-27).
- Verified essentials, as of that date:
  - Letter: 3,750 words plus up to two pages of End Matter; abstract, references, and acknowledgments are excluded from the count (https://journals.aps.org/authors/length-guide). Comment or Reply: 750 words. Essays are editor-commissioned. No PRL-specific abstract limit is stated; the APS-wide style page asks for about 5% of the article and under 500 words (https://journals.aps.org/authors/style-basics).
  - A 100-word justification paragraph is requested at submission. Data Availability Statement entered in the submission form; substantive AI use disclosed in the paper.
  - Single-anonymized review. No required author charge on the subscription route; optional open-access APC USD 4,140 (2026 table, https://journals.aps.org/authors/apcs). An Optional Page Charge of USD 830 (USD 310 for a Comment or Reply) is voluntary.
- For the full workflow install `prl-skills` (the Physical-Review-Letters-Skills pack).
- Re-check figure resolution requirements.
- Re-check the Supplemental Material policy: what is permitted there vs. what must appear in the main text.
- Re-check APS code sharing policies, copyright transfer or open-access licensing options, and the preprint policy (APS generally supports arXiv posting).
- Confirm the cover letter and the justification paragraph say which acceptance criterion the paper meets, for whom, and why — editors use the paragraph to decide whether to send the paper to review and to choose referees.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] Can the main result be explained in one sentence to a physicist from a different APS division, and does it meet at least one stated PRL criterion? If not, this is likely a subfield journal paper.
- [ ] The manuscript fits within the current official length limit — verify the number on the APS site, not from memory or a colleague's previous submission.
- [ ] The opening paragraph states the broad physics question and significance without subfield jargon.
- [ ] All error bars, uncertainty budgets, and statistical claims meet current precision standards for the measurement type.
- [ ] The Supplemental Material contains only supporting detail; the main Letter is fully self-contained.
- [ ] The 100-word justification paragraph names the criterion met and the audience.

## Common desk-reject triggers

- A technically correct result that makes no case under any of PRL's four criteria and would interest only specialists in one area.
- Manuscript length exceeding the limit without a waiver request; waivers of half a page or more are possible for exceptional results, but the editors' decision cannot be appealed.
- An abstract or introduction written in subfield notation that non-specialists cannot parse; weakens the case for PRL's broad audience.
- Work presented as preliminary, or a Letter that does not stand on its own; a companion full article is fine only as a declared joint submission with considerably more or different content.
- A result that is an incremental extension of prior work rather than a qualitatively new physical insight.

## Re-routing decision

If the result is excellent but primarily of subfield interest: condensed matter / materials → `physical-review-b`; particles / gravitation / cosmology → `physical-review-d`; quantum information / quantum technology (high impact, cross-subfield) → `prx-quantum`. For high-impact results that need more space to develop than PRL allows and span subfields, `physical-review-x` (open access, longer format, high significance bar) is the natural alternative. For results with a broad non-specialist physics narrative, `nature-physics` targets the same cross-subfield breadth with a different editorial culture.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Physical Review Letters
[Topic tags] <2–3 closest topics>
[Method/evidence] <which PRL acceptance criterion does the result meet, and is it complete?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <current length limit / Supplemental Material policy / abstract format / data sharing / cover letter>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
