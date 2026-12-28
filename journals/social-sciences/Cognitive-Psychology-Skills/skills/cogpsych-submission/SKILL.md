---
name: cogpsych-submission
description: Use when running the final pre-submission preflight for Cognitive Psychology (Elsevier) via Editorial Manager — scope/length fit, abstract and keywords, APA-style reporting, model-comparison completeness, reproducible model/analysis code, the Elsevier competing-interest declaration, and the data availability statement. Final checks; it does not draft content. Verify volatile specifics on the official guide for authors.
---

# Submission Preflight (cogpsych-submission)

The last check before submitting through **Elsevier Editorial Manager**. Two things sink Cognitive
Psychology submissions most often: a **wrong-shape contribution** (single effect, no model/theory, or a
model that is never compared) and **non-reproducible modeling** (fits that can't be regenerated, no code
deposit). Verify volatile specifics (length, abstract limit, review model, current editor, declarations)
on the official guide for authors first (检索于 2026-06；以官网为准).

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure what the scope, format, and declaration requirements demand
- Confirming the abstract, exhibits, model comparison, code deposit, and declarations are in order

## Process facts (re-checked 2026-11-24; verify volatile items on the official page)

- **Owner / publisher:** Elsevier. (检索于 2026-06；以官网为准)
- **Portal:** **Elsevier Editorial Manager** (linked from the ScienceDirect guide for authors).
- **Identity:** a leading cognitive-science journal favoring **longer, integrative, model-driven**
  articles; multi-experiment programs combined with formal/computational modeling.
- **Scope:** attention, perception, memory, learning, language, categorization, reasoning,
  problem-solving, judgment and decision-making; modeling/neuroscientific approaches and substantive
  reviews welcome.
- **Style:** APA-style statistical reporting and references (APA Publication Manual, 7th edition, per the
  guide for authors, 2026-12-28); Elsevier formatting via the guide. Confirm any structured-abstract requirement.
- **Open science:** authors are encouraged (Elsevier research-data Option B) to share **data, model/analysis
  code, and materials**; a **data availability statement** is encouraged at submission.
- **Declaration of competing interest:** required from all authors. Complete Elsevier's declarations tool
  (option "I have nothing to declare" if none) and upload the resulting Word file at the attach-files step.
- **Review model / length / abstract limits** (re-checked 2026-11-24 via search-engine rendering of the
  Guide for Authors): **single-anonymized** review, editor suitability screen, typically ≥ 2 reviewers;
  **abstract ≤ 250 words**; **1–7 keywords**; **highlights required** (3–5 bullets, ≤ 85 characters
  each, separate file); generative-AI use declared at submission. No numeric article-length cap.
- **Fees:** hybrid; APC **USD 3,730** excl. taxes (journal home, 2026-10-17 snapshot); no fee on the
  subscription route.

## Preflight checklist

### Scope & shape
- [ ] Contribution is a **theoretical advance** carried by a program (multi-experiment and/or a model)
- [ ] If a model is central, it is **fit and compared** to a rival under matched flexibility
- [ ] Not a single-effect / atheoretical paper better suited to a short-report venue

### Front matter & format
- [ ] Abstract ≤ 250 words; 1–7 keywords; highlights file (3–5 bullets, ≤ 85 characters each)
- [ ] APA-style statistics (effect sizes + intervals; model-comparison criteria) and references
- [ ] Exhibits show observed data + model fit (not bars of means); model-comparison table included
- [ ] Manuscript follows Elsevier formatting/section conventions per the guide for authors

### Modeling & disclosure
- [ ] Model comparison reported (AIC/BIC/BF or cross-validation) with free-parameter counts
- [ ] Parameter + model recovery reported
- [ ] Mixed/hierarchical structure where the design demands it, with diagnostics
- [ ] Confirmatory vs. exploratory clearly separated

### Open science & declarations
- [ ] Data deposited + DOI + codebook (or justified restriction)
- [ ] **Model/analysis code** deposited; fits regenerate in a fresh session (run log)
- [ ] Materials deposited + DOI
- [ ] **Competing-interest declaration** (Word file from Elsevier's declarations tool) uploaded; generative-AI
      use declared if any; data availability statement (encouraged); funding/contributions
- [ ] Preregistration linked where applicable

## Worked micro-example — preflight verdict (illustrative)

Running the recognition-memory program through the gate the night before upload:

```
Shape:      3 experiments + UVSD vs. DPSD comparison → theoretical advance → PASS
Model:      both models fit (matched flexibility); dBIC + BF reported;
            parameter + model recovery included → PASS
Hierarchy:  hierarchical Bayesian; R-hat ~ 1.00, ESS adequate → PASS
Exhibits:   z-ROC figure overlays observed data + both model curves; model-
            comparison table with free-parameter counts → PASS
Open sci:   data + model code + materials each have a DOI; fits regenerate
            in a fresh session (run log attached) → PASS
Declarations: competing interest (none; declarations-tool file uploaded) +
            data availability statement + funding → PASS
Verdict:    ready to upload to Editorial Manager.
```

## Last-mile failure modes to fix before upload

| Failure | Caught by | Quick fix |
|---------|-----------|-----------|
| Model fit but never compared | scope/shape check | fit the rival; add the comparison table |
| Fits don't regenerate from code | reproducibility check | deposit seeded code + a fresh-session run log |
| Bars of means, no model overlay | exhibit check | redraw with observed data + model fit |
| "Data on request" instead of a DOI | open-science check | deposit and mint a persistent identifier |
| Competing-interest declaration missing | declaration check | run Elsevier's declarations tool and upload the file |

> Volatile specifics (length guidance, abstract limit, review model, current editor, exact declarations)
> change. Re-confirm every item above against the journal's current guide for authors before relying on
> it (检索于 2026-06；以官网为准).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue cognitive-psychology-skills   # from a clone of the AJS repository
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

- Submitting a single-effect/atheoretical paper to a model-driven, long-form venue
- A central model that is fit but never compared to a rival
- Modeling that cannot be reproduced from the deposited code
- Exhibits that hide the fit (bars of means) or assert "best fit" with no table
- Missing competing-interest declaration (required), or no data availability statement (encouraged)

## Output format

```
【Shape】theoretical advance via a program; model fit + compared? [Y/N]
【Format】abstract + keywords + APA-style reporting + Elsevier formatting? [Y/N]
【Modeling】comparison + recovery + hierarchy + diagnostics? [Y/N]
【Open science】data + model code (reproducible) + materials + DOIs? [Y/N]
【Declarations】competing interest (required) + data availability statement + funding? [Y/N]
【Next】await decision → cogpsych-rebuttal on revision
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — the eight-section pre-submission self-check
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — repositories, DOIs, modeling/reproducibility tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Cognitive Psychology / Elsevier URLs behind every fact in this pack
