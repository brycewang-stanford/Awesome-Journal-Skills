---
name: pnas-submission
description: Use as the final preflight before submitting to PNAS — a complete checklist across significance, track, Significance Statement, abstract, classification + keywords, figures, statistics, data, references, and required files. Bundles a checklist and a PNAS cover-letter template. Emits GO/NO-GO.
---

# Submission Preflight (pnas-submission)

## When to trigger

- The manuscript is "done" and you're about to upload.
- You want a single gate that confirms every other pnas-* skill's output landed.
- A revision is going back and you need to confirm nothing regressed.

## Master preflight checklist

### Significance & venue
- [ ] Clears the broad-significance / high-quality bar (`pnas-fit` rung ≥ 2–3, cross-division reader passes).
- [ ] PNAS is the right venue (not better at a field journal or Science/Nature).
- [ ] You entered the submission system from `www.pnas.org`; the Hijacked Journal Checker lists `www.pnas.co.uk/index.php/pnas` as a hijacked version of PNAS (read 2026-12-28).
- [ ] Title is declarative, specific, parseable by a non-specialist.

### Submission track
- [ ] Track chosen: ☐ Direct ☐ Contributed (NAS member) (`pnas-track`).
- [ ] If Contributed: member within annual quota (two per year); ≥2 independent experts have agreed to review and are named in the submission.
- [ ] If Direct: at least three suggested Editorial Board members, NAS members and qualified reviewers each (required at initial submission).

### Significance Statement & abstract
- [ ] Significance Statement 50–120 words, no references, for a non-specialist, distinct from the abstract.
- [ ] Abstract ≤ 250 words, single paragraph, no subheadings, ideally no citations (the template allows up to three, written out in full), ≥1 quantified result.

### Structure, classification & length
- [ ] PNAS order: Title page / Abstract / Significance / Intro / Results / Discussion / **Materials and Methods (in-text)** / refs.
- [ ] Classification chosen: major division (Biological / Physical / Social Sciences) + minor subject area (a dual classification spans two major divisions; within one it is exceptional and needs Editorial Board approval).
- [ ] Keywords provided (three to five).
- [ ] Package within 12 pages (6 preferred); Brief Reports 3 pages; extended material in SI Appendix.

### Figures & display items
- [ ] Counted in the page length; sized to about 9 / 11 / 18 cm wide; lettering 6–12 pt.
- [ ] Data shown (points + n); error bars defined; scale bars present.
- [ ] Colorblind-safe; RGB color mode; uncropped key blots + source data retained.

### Statistics & reproducibility
- [ ] Each claim: effect size + CI + n + test + assumptions.
- [ ] Biological vs technical replication clear; sample-size rationale stated.
- [ ] Randomization/blinding reported or justified; multiplicity controlled.
- [ ] Analysis code public + archived (DOI).

### Data, materials, ethics
- [ ] Data deposited with accession numbers/DOIs (no "on request" for primary data).
- [ ] Data Availability Statement drafted and compliant; restrictions noted at submission.
- [ ] AI use disclosed in Materials and Methods with tool and version; no AI-generated images.
- [ ] Materials/reagent sharing plan; ethics approvals (IRB/IACUC/permits) as needed.

### References
- [ ] PNAS numbered style, ordered by appearance, single numbered list.
- [ ] More than five authors → first author + *et al.*; journal abbreviations; all in-text numbers resolve.

### Required files & metadata
- [ ] Main text (title, Significance Statement, abstract, body, Materials and Methods, refs).
- [ ] Figures at required resolution + figure legends; tables.
- [ ] SI Appendix (extended methods, supporting figs/tables, supplementary text); Datasets if any.
- [ ] Cover letter (significance + track + suggested editor/reviewers if Direct).
- [ ] Author list, affiliations, corresponding author with ORCID (required at submission; link it to the PNAS profile, not in the manuscript file).
- [ ] Author contributions, competing interests, funding statements.
- [ ] Classification + keywords entered in the submission system.

## Final integrity sweep

- [ ] No over-claiming beyond the evidence (re-read the Significance Statement, abstract, and last paragraph).
- [ ] Significance Statement is genuinely broader/plainer than the abstract — not a duplicate.
- [ ] Every figure's n, error bar, and test are defined in its legend.
- [ ] All accession numbers/DOIs are live and correct.

## Templates

- `templates/checklist.md` — copyable preflight checklist.
- `templates/cover_letter_template.md` — PNAS cover-letter scaffold (significance + track + suggested editor/reviewers).

## Track-specific preflight, side by side

The two PNAS tracks fail preflight for different reasons — check the one you chose:

- **Direct Submission:** the editor is assigned by PNAS, so the cover letter must argue broad significance and name suggested editors/reviewers. Blocker: no suggested editor in a field where the paper is cross-divisional.
- **Contributed:** an NAS member submits their own paper and names ≥2 independent experts who have agreed to review it; PNAS runs the review and publishes the reviewers' names. Blockers: member over the annual quota; reviewers not demonstrably independent; reviewers have not agreed yet.
- **Prearranged Editor:** not listed on the current PNAS submission page or policies (checked 2026-12-27). Blocker: a cover letter that still relies on it.

## Cover-letter significance paragraph: before / after

The cover letter's opening is the editor's first read of your general-significance case.

- **Before:** "Please consider our manuscript, which reports new results on system X of interest to specialists in the field."
- **After:** "We report that system X resolves a question debated across two PNAS divisions: [one-sentence broad claim]. Because the result [general implication], it will interest readers well beyond the immediate subfield — which is why we submit to PNAS rather than a specialist journal."

The revision states the cross-division stake, ties it to the Significance Statement, and justifies the venue choice — exactly what a handling editor triages on.

## Output format

```
【Track】 Direct / Contributed (+ eligibility confirmed)
【Blocking gaps】 [...]  (must fix before upload)
【Warnings】 [...]       (should fix)
【Files ready】 main / figures+legends / SI Appendix / cover letter / metadata
【Verdict】 GO / NO-GO + the top 3 fixes
【Next】 submit | pnas-rebuttal (after decision)
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue pnas-skills   # from a clone of the AJS repository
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

- **Do not** upload without data sharing plans; get accession numbers/DOIs early, since the deposit must be public by publication.
- **Do not** submit without the Significance Statement and Classification.
- **Do not** let the Significance Statement duplicate the abstract.
- **Do not** rely on memory; run the checklist top to bottom.
