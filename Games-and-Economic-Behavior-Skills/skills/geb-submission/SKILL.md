---
name: geb-submission
description: Use when running the final pre-submission preflight for Games and Economic Behavior (GEB) via Elsevier Editorial Manager — Word/LaTeX (elsarticle) source, 250-word abstract, the conference-version explanation in the cover letter, Option C research data, the generative-AI declaration, and a check of who edits the journal after the seven Editors left in November 2026. Final checks; it does not draft content.
---

# Submission Preflight (geb-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Editorial Manager
- Unsure what Editorial Manager expects, or how to handle a prior conference version
- Confirming the 250-word abstract, elsarticle format, and AI declaration are GEB-compliant
- Preparing the cover letter

## Process facts (verify volatile items on the official Guide for Authors; the current editors are 待核实)

- GEB is published by **Elsevier** (founded 1989 by Ehud Kalai). **Editorial change (November 2026):** the Game Theory Society ended its association with GEB effective November 15, 2026, and all seven Editors, including chief editor Hervé Moulin, resigned after Elsevier declined to renew his contract. No successor editors were named in the sources read on 2026-12-28. **Check the live masthead before you submit**, and do not address the letter to the former Editors (see geb-review-process).
- Submission is via **Elsevier Editorial Manager** (https://www.editorialmanager.com/ygame/). **Editable source files (Word or LaTeX) are required for final typesetting**; the **elsarticle** class is recommended for LaTeX. References may use any consistent style at submission; the journal's own **author-year** style is applied at proof stage, so use **elsarticle-harv**, not a numbered style.
- **No submission fee** is stated in the Guide text read on 2026-12-27; Editorial Manager would show one if it applied. Optional **gold open access** carries an **APC of USD 3,040 excluding tax** (open-access page, 2026-12-27; it was USD 2,860 in August 2025), only for accepted papers whose authors choose OA.
- **Abstract must not exceed 250 words** (the March 2024 Guide said 150, so older checklists are outdated). Supply **1–7 English keywords** and **up to 6 JEL codes**; Highlights are encouraged (3–5 bullets, at most 85 characters each). No manuscript length limit appears in the Guide text read (treat as "not specified," not "confirmed absent").
- If results have appeared in **published conference proceedings**, the **cover letter must explain how the submission differs from the conference version**, and the conference is acknowledged on acceptance. For computer-science conferences with a "forward to journal" agreement with GEB, authors must choose the **one-page extended abstract** option for the proceedings, so decide this *before* the conference camera-ready.
- Any use of generative AI in preparing the manuscript must be declared in a new section placed **before the reference list** at first submission (basic grammar/spell/reference tools exempt). Elsevier's current heading is "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process"; copy the exact wording from the live Guide.
- **Research data: Elsevier Option C.** Deposit research data in a repository and cite and link it, or state why it cannot be shared. For experiments, the March 2024 Guide also asks for an appendix with the verbatim subject instructions, in English translation if needed.
- **Competing interests:** complete Elsevier's declarations tool even if there is nothing to declare, and upload the Word file it produces.
- Review is **single anonymized** under the **Editor-in-Charge model**: a chief editor assigns the paper to an Editor with final authority over **anonymous** Advisory Editors and referees. The ~one-third desk-rejection and ~15% publication figures describe the team that left in November 2026 (see geb-review-process).

## Preflight checklist

### Format & files
- [ ] Manuscript in **LaTeX (elsarticle)** or **Word**, internally consistent
- [ ] **Abstract ≤ 250 words**, stating the contribution and main result
- [ ] References in a **single consistent style** (author-year, e.g. elsarticle-harv, matches the published form)
- [ ] **1–7 keywords** and **up to 6 JEL codes** supplied
- [ ] Theorems/lemmas numbered; proofs complete; appendix for long derivations
- [ ] Figures/tables (game trees, payoff matrices) self-contained and print-legible
- [ ] **Generative-AI declaration** present before the reference list, if AI tools were used

### Cover letter (GEB-specific)
- [ ] States the contribution to **game theory** in one or two sentences
- [ ] If a conference version exists, **explains how the paper differs from it**
- [ ] Notes the most relevant sub-field to aid routing; addressed to "the Editors", not to a former Editor by name
- [ ] Confirms the paper is not under review elsewhere

### Declarations & data
- [ ] Declarations-tool Word file (competing interests) uploaded; funding disclosed
- [ ] Research data **deposited, cited and linked**, or a statement of why not (Option C; see geb-replication-and-data-policy)
- [ ] Suggested/excluded referees prepared if requested (expert, fair, conflict-free)

### Final content sanity
- [ ] Page-one contribution legible to a specialist Editor (see geb-contribution-framing)
- [ ] Assumptions/results/proofs audited (see geb-identification-strategy)
- [ ] No over-claiming beyond what the proofs/experiment support

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue geb-skills   # from a clone of the AJS repository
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

- Omitting the conference-version explanation when a proceedings version exists (a GEB-specific must)
- An abstract over 250 words
- Mixed/inconsistent reference styles at submission
- Forgetting the generative-AI declaration when AI tools were used
- Treating data sharing as purely optional: Option C asks for deposit or an explanation
- Submitting without checking who now edits the journal

## Output format

```
【Editors】current masthead checked since November 2026? [Y/N]
【Format】elsarticle/Word, consistent; abstract ≤250 words; keywords + JEL? [Y/N each]
【Cover letter】contribution + conference-version difference (if any)? [Y/N each]
【AI declaration】present before references (if used)? [Y/N / NA]
【Data】deposited and linked, or reason stated (Option C)? [Y/N]
【Declarations】COI / funding / not-under-review? [Y/N each]
【Next step】submit on Editorial Manager → await desk decision → geb-rebuttal on R&R
```

## Supplementary resources

- [`templates/cover_letter_template.md`](templates/cover_letter_template.md) — GEB cover letter with the conference-version paragraph
- [`templates/checklist.md`](templates/checklist.md) — pre-submission self-check
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — solvers, experiment platforms, and typesetting tools
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official GEB URLs behind every fact (with 待核实 flags)
