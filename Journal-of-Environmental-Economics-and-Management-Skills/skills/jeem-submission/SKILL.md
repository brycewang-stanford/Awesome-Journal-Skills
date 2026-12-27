---
name: jeem-submission
description: Use when running the final pre-submission preflight for a Journal of Environmental Economics and Management (JEEM) manuscript via Elsevier Editorial Manager — the scope/style desk-screen, double-anonymized files, submission fee, abstract/length limits, data-availability statement, and declarations. Final checks; it does not draft content.
---

# Submission Preflight (jeem-submission)

## When to trigger

- "Submitting tomorrow" — last check before uploading to Elsevier Editorial Manager
- Unsure which files, statements, and fees JEEM's submission expects
- Confirming scope/style compliance so the paper is not desk-rejected before review
- Deciding between the regular-paper and short-paper/note route
- Preparing the data-availability statement and declarations Elsevier requires at submission

## Process facts (检索于 2026-12-27；以官网为准 — re-confirm on the official ScienceDirect guide for authors)

- JEEM is published by **Elsevier** (ScienceDirect, ISSN 0095-0696); submission is through **Elsevier Editorial Manager**. The journal appears six times a year.
- **Submission fee:** a fee is charged at submission — **US$100** regular / **US$50** full-time student, for all unsolicited manuscripts; no page charges. Reviewers who report on time earn one waiver, usable within one year. Manuscripts are considered only after the fee is paid, and a paper may be **rejected without review** for scope or style non-compliance — the fee is **non-refundable**. No second fee is due if the paper arrives through Elsevier's article transfer service.
- **Short papers / notes:** JEEM accepts short submissions that make a contribution comparable to full papers, with expedited review and minimal revision. Maximum **6,000 words** excluding tables, figures, and appendices (state the exact count at submission) and at most **5 tables and figures combined**, one page each; online appendices have no length limit but must be submitted with the paper. (The 2024 Guide asked for under 3,000 words; that figure is out of date.) No word limit for regular papers is stated.
- **Abstract, keywords, JEL:** abstract at most **250 words**; **1–7** English keywords; up to **6** JEL codes. Highlights (3–5 bullets, 85 characters each) and a graphical abstract are encouraged, not required.
- **Research data (Option C):** you are required to deposit research data (including code) in a relevant repository, cite and link it, or state why it cannot be shared; a data statement at submission is encouraged. The 2024 Guide also required code, data, and readme files to be posted on acceptance and proprietary-data exemptions to be requested **at initial submission**; that section is not in the 2026-03 Guide, but raising a constraint at submission is still the safe course.
- **Co-Editors-in-Chief:** Andreas Lange (Hamburg) and Joshua Linn (Maryland), per the journal home page captured 2026-10-17; Roger von Haefen is no longer listed.
- **Review model: double anonymized.** Upload the title page (author details, acknowledgements, corresponding author's full address and email) and the anonymized manuscript as **separate files**; the manuscript must contain no names, affiliations, or acknowledgements. Suitable papers typically go to at least two reviewers.
- **Rejections:** a rejected paper is not reconsidered unless the decision letter explicitly allows it. JEEM does not publish literature reviews, book reviews, or policy briefs.
- **Open-access APC (optional):** USD 4,160 excluding taxes (2026-10 capture).
- **Sibling caution:** do not submit to JEEM a paper better suited to **JAERE**, **Resource and Energy Economics**, or **Ecological Economics**; the environmental mechanism must be load-bearing.

## Why the fee changes the calculus

The submission fee makes JEEM unusual among the venues a paper might target, and it sharpens the preflight's stakes: a desk reject costs money, not just time, and the fee is non-refundable. The practical consequence is that the scope and style screens deserve more pre-submission attention here than at a fee-free journal — it is worth an extra read against the guide for authors and an honest self-check that the environmental mechanism is load-bearing before paying. Students and eligible reviewers need a discount code before they submit, so request it first; no low-income-country waiver is stated in the Guide.

## Preflight checklist

### Scope & style desk-screen (the desk-reject gate)
- [ ] Environmental/resource mechanism is unmistakably load-bearing (not decoration)
- [ ] The paper clears the field-journal bar (welfare-relevant number, credible economics)
- [ ] Format conforms to the current guide for authors; references in any one consistent style (Elsevier applies author-date style at proof)
- [ ] Abstract ≤250 words; 1–7 keywords; up to 6 JEL codes
- [ ] Regular vs. short-paper route chosen; short papers ≤6,000 words and ≤5 exhibits

### Files & fee for Editorial Manager
- [ ] Title page with author details, acknowledgements, and declarations as a **separate file**
- [ ] Anonymized manuscript: no names, affiliations, acknowledgements, or identifying links; file metadata cleaned
- [ ] Editable source files (.docx or .tex; a PDF is not accepted as source); exhibits per artwork specs; appendices as required
- [ ] Submission fee ready (regular/student) — paid at submission, non-refundable on desk reject
- [ ] Data and code deposit / availability statement prepared (see `jeem-replication-package`)
- [ ] Cover letter stating the contribution and JEEM fit; suggested/excluded reviewers if requested

### Final read against the live guide
- [ ] Re-checked the current guide for authors today (limits/style/fee/policy are volatile)
- [ ] Confirmed the journal is still the right field venue vs. JAERE / Resource and Energy Economics

### Declarations
- [ ] Declaration of competing interests from Elsevier's declarations tool, uploaded as a Word file; funding sources disclosed
- [ ] CRediT author-contribution roles (required of the corresponding author); keep them out of the anonymized file
- [ ] Data-availability statement; Editor notified if data cannot be fully shared
- [ ] Confirmed not under review elsewhere; AI/LLM use disclosed per Elsevier policy; AI not listed as author

## The desk-reject gate, in practice

JEEM's editors screen before review, and the fee is lost on a desk reject — so the preflight's highest-value job is to avoid one. Two failure modes dominate. First, **scope:** a paper whose environmental mechanism is decoration (a generic applied-micro result on a green dataset) is the classic JEEM desk reject — confirm the externality/resource/valuation content is load-bearing (`jeem-topic-selection`). Second, **style:** non-conformance to Elsevier/JEEM format, inconsistent references, abstract length, or artwork specs can trigger a return without review. Run the manuscript against the current guide for authors immediately before upload; re-check every length, abstract, and format number, because Elsevier specs change.

## Cover letter that earns a review

The cover letter is read at the scope screen. State, in three or four sentences: the environmental problem and its policy stake, the design and the welfare-relevant number it delivers, why this is a JEEM (not JAERE / JPubE / Ecological Economics) contribution, and any data-availability constraint the Editor must know about at submission. A cover letter that does this gives the editor the load-bearing-mechanism evidence needed to send the paper out rather than screen it.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jeem-skills   # from a clone of the AJS repository
```

It reports, with a location for each finding:

- this venue's machine-readable limits, review mode and required statements, when the venue has a
  rules block (`--list-venues`);
- citations ↔ references;
- table and figure numbering, cross-references and standard-error notes;
- abstract numbers traced to the tables;
- placeholders and tracked changes.

With the Research Toolkit pack installed, `rt-submission-readiness` runs the same check as stage 0
of the full pre-submission pipeline (scorecard → referee panel → polish → cover letter). Anything
it lists as *not checked* still needs the manual items below.

## Anti-patterns

- Submitting a paper whose environmental angle is decoration — the fastest desk reject
- Paying the fee, then losing it to a scope/style desk reject that a preflight would have caught
- Treating the data-availability statement as a post-acceptance formality
- Uploading one file with author names or acknowledgements in it, although review is double anonymized
- Misformatting artwork against current Elsevier specs
- Choosing the short-paper route for a paper that needs full-length treatment (or vice versa)

## Choosing the route: regular vs. short paper

Before upload, confirm the route. The **short-paper / note** route suits a single decisive contribution — one new parameter estimate, a robustness correction to a published result, a focused valuation-method note — and offers expedited review with minimal revision (maximum 6,000 words and 5 exhibits; 检索于 2026-12-27；以官网为准). The **regular** route suits a multi-part argument with theory, identification, and welfare analysis. Padding a short contribution to full length wastes referee patience; cramming a full argument into the short format invites "underdeveloped." Pick the route that matches the contribution's natural size, and re-check the short-paper ceiling in the guide for authors before counting.

## Output format

```text
【Journal】Journal of Environmental Economics and Management
【Skill】jeem-submission
【Scope screen】mechanism load-bearing + field-bar cleared? [Y/N]
【Anonymization】separate title page + clean manuscript? [Y/N]
【Style】Elsevier format + abstract ≤250 words + JEL/keywords? [Y/N]
【Route】regular / short-paper — word count within ceiling? [Y/N]
【Fee】submission fee ready (non-refundable on desk reject)? [Y/N]
【Data statement】availability statement + Editor notice if restricted? [Y/N]
【Declarations】DoI / funding / CRediT / AI disclosure ready? [Y/N]
【Source status】verified URL / 待核实 / not asserted
【Next step】submit via Editorial Manager → jeem-rebuttal after the decision
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
