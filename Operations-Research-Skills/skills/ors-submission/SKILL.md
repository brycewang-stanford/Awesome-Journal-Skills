---
name: ors-submission
description: Use when running the final pre-submission preflight for an Operations Research (OR) manuscript — INFORMS Author Portal/ScholarOne, area selection, recommending Associate Editors and reviewers, soft double-anonymous anonymization, the cover-letter declarations, page-tier limits, and the code/data deposit plan. Checks readiness to submit; it does not handle the post-decision response (ors-rebuttal).
---

# Pre-Submission Preflight (ors-submission)

## When to trigger

- "We're submitting this week" — the last check before hitting submit.
- Unsure what the INFORMS Author Portal / ScholarOne requires for *Operations Research*.
- Verifying area routing, anonymization, the cover-letter declarations, and page limits.

> Always re-verify current limits and required files on the official OR
> submission-guidelines page and the Code and Data Disclosure Policy before submitting —
> specifics change. The key specs below were last checked on 2026-12-28 (guidelines snapshot of
> 2026-03-09).

## Verified OR specs (confirm current values)

- **Submission system:** ScholarOne Manuscripts via the **INFORMS Author Portal**.
- **Review model:** **soft double-anonymous** — omit author names from the submission;
  reviewers cannot see authors; the Area Editor and Associate Editor can; authors **can**
  see the handling **Area Editor's** name but not the AE or reviewers.
- **Area routing:** select the correct **editorial area** so it reaches the right Area
  Editor (the 14 areas and their editors, as of the 2026-02-25 Editorial Board snapshot, are in the
  source map; editors rotate, so recheck each cycle).
- **Nominations:** recommend **3 Associate Editors** from the chosen area and suggest
  **5 reviewers**.
- **Cover letter:** must state whether there are **financial conflicts of interest** (say so if none).
  No contribution statement is required (guidelines read 2026-12-28); a short contribution case is
  good practice (`ors-contribution-framing`).
- **Generative AI:** allowed in preparing the manuscript, never as an author; submission declares that
  AI-generated content was reviewed, verified, and edited by the authors. INFORMS policy asks for all AI
  assistance to be disclosed in the acknowledgments section, naming the tool and what it did.
- **Abstract:** **≤ 200 words**, text-only; **up to 3 keywords**.
- **Introduction:** must be **equation-free** (no equations or notation).
- **Length tiers (excl. references):** Focused Technical = **20 pages**;
  Context-and-Challenge = **20 pages**; regular = **30 pages**; lengthy generally
  **~40 pages**. E-companion (regular/lengthy) must **not be longer than the
  manuscript**; for Focused Technical papers it holds **code and experiment details only,
  no proofs**; Context-and-Challenge papers have **no e-companion** and are usually invited.
- **Formatting:** 1.5-spaced, **11-point** font, **1-inch** margins; **PDF** at
  submission (source LaTeX/Word on acceptance); **LaTeX style files** provided;
  **author-year** citations.
- **Fees:** no submission/processing fee is *stated* in the official guidelines;
  the only fee is the optional **INFORMS Open Option** open-access fee (US$3,150 in the
  guidelines' search rendering on 2026-12-28, after acceptance). Re-verify on the live page before relying on it.

## Pre-submission checklist

### Anonymization (soft double-anonymous)

- [ ] Manuscript omits author names, affiliations, and acknowledgments
- [ ] Self-citations worded neutrally ("Norman (1977) shows ..."), not "our prior work"
- [ ] Prior conference version cited **anonymously**; disclosed in the cover letter
- [ ] File metadata/properties scrubbed of identity; file names carry no identifiers

### Article type, area & nominations

- [ ] Correct **manuscript type** chosen (Focused Technical / regular / lengthy; Context-and-Challenge is usually by invitation)
- [ ] Correct **editorial area** selected (matches the contribution)
- [ ] **3 Associate Editors** recommended and **5 reviewers** suggested (non-conflicted)

### Format & files

- [ ] Abstract ≤ 200 words (text-only); **up to 3** keywords
- [ ] Introduction **equation-free**
- [ ] Within the **page tier** for the chosen type (excl. references); e-companion ≤ manuscript
- [ ] 1.5-spaced, 11-pt, 1-inch margins; PDF built and previewed; LaTeX style files used
- [ ] Author-year citations; reference list complete and consistent

### Cover letter & policies

- [ ] **Financial conflicts of interest** declared in the cover letter (state it if none)
- [ ] Optional: short contribution case included
- [ ] Prior conference version disclosed/linked; incremental contribution justified
- [ ] Code/data deposit prepared for the **ORJournal GitHub** workflow, **or** an
      **exemption requested with rationale** (confidential/licensed/non-public data or
      purely methodological paper)
- [ ] After the last section of the main body: where the code, data, and README can be found
      (ScholarOne zip or GitHub), or the reason for the exemption
- [ ] INFORMS generative-AI rules followed: AI use disclosed, no AI author, AI-generated content verified

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue ors-skills   # from a clone of the AJS repository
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

- Submitting to the wrong area, forcing a re-route and delay.
- Self-identifying language or a non-anonymized conference citation left in.
- Missing financial conflict-of-interest declaration in the cover letter.
- Introduction with equations; abstract over 200 words.
- Exceeding the page tier by forgetting the e-companion length rule.
- No code/data deposit and no exemption requested where the policy applies.

## Output format

```
【Anonymization】pass / fix: [...]
【Type & area】type ...; area ...; 3 AEs + 5 reviewers listed?
【Format】abstract ≤200 / 3 keywords / equation-free intro / page tier: pass?
【Cover letter】financial-interest declaration; conference disclosure: yes/no
【Reproducibility】ORJournal deposit ready or exemption requested?
【Next step】await decision → ors-review-process; on revision → ors-rebuttal
```

## Resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — OR/MS modeling languages, solvers, simulation/stochastic tools, and the ORJournal reproducibility workflow
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official INFORMS/OR URLs behind every verified fact in this pack (last re-verified 2026-12-28)
