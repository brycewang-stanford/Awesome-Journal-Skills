---
name: sci-submission
description: Use as the final preflight before submitting to Science (AAAS) — a complete checklist across significance, format, figures, statistics, data availability, references, and required submission files, so nothing that triggers an editorial bounce is left unresolved. Bundles ready-to-fill templates.
---

# Submission Preflight (sci-submission)

## When to trigger

- The manuscript is "done" and you're about to upload.
- You want a single gate that confirms every other sci-* skill's output landed.
- A revision is going back and you need to confirm nothing regressed.

## Master preflight checklist

### Significance & framing
- [ ] Clears the broad-significance / general-interest bar (`sci-fit` rung ≥ 3).
- [ ] One-sentence advance present and demonstrated (not asserted).
- [ ] Title is declarative, specific, ≤96 characters including spaces (official maximum; shorter is better).

### Format & length
- [ ] Format chosen (Research Article standard ≤3,000 w / 3–5 items / ~50 refs, or extended online format ≤6,000 w / ≤6 items / ≤100 refs, justified in the cover letter).
- [ ] Main-text word count within budget; Materials and Methods in Supplementary Materials.
- [ ] Results ordered by argument, claim-first paragraphs.

### Abstract & summary
- [ ] Optional: one-sentence summary ≤ ~125 characters, not a title paraphrase (*Science* does not ask for it).
- [ ] Abstract ≤ ~125 words, no subheadings/citations/abbreviations, ≥1 quantified result.

### Figures & display items
- [ ] Within item budget; sized to 5.7/12.1/18.4 cm; fonts ≥ 6 pt.
- [ ] Data shown (points + n); error bars defined; scale bars present.
- [ ] Colorblind-safe; uncropped key blots + source data retained.

### Statistics & reproducibility
- [ ] Each claim: effect size + CI + n + test + assumptions.
- [ ] Biological vs technical replication clear; sample-size rationale stated.
- [ ] Randomization/blinding reported or justified; multiplicity controlled.
- [ ] Analysis code public + archived (DOI).

### Data, materials, ethics
- [ ] Data deposited with accession numbers/DOIs (no "on request" for primary data).
- [ ] Data-availability statement drafted and compliant.
- [ ] Materials/reagent sharing plan; ethics approvals (IRB/IACUC/permits) as needed.

### References
- [ ] Science numbered style, ordered by appearance, one continuous list (incl. SM).
- [ ] Full author lists; journal abbreviations; all in-text numbers resolve.

### Required files & metadata
- [ ] Main text (with title, authors and affiliations, abstract, refs, embedded figures), preferably .docx.
- [ ] Combined PDF: main manuscript, figures, tables, and supplementary materials in one file.
- [ ] Figures at required resolution + figure legends.
- [ ] Supplementary Materials (Materials and Methods, supp figs/tables, captions).
- [ ] Cover letter (significance-forward).
- [ ] Author list, affiliations, ORCIDs, corresponding author.
- [ ] Author contributions (CRediT), competing interests, funding.
- [ ] Suggested/opposed reviewers (up to 5 of each, with name and email).

## Final integrity sweep

- [ ] No over-claiming beyond the evidence (re-read the abstract and last paragraph).
- [ ] Every figure's n, error bar, and test are defined in its legend.
- [ ] All accession numbers/DOIs are live and correct.
- [ ] Manuscript is **not** anonymized: authors and affiliations go on the opening page. Reviewers stay anonymous to authors.
- [ ] AI use declared where required, with model name and version: drafting, translation, or data-figure editing in the Acknowledgments; coding or analysis in the methods; a note in the cover letter. No AI-made illustrative figures without the editor's agreement ([editorial policies](https://www.science.org/content/page/science-journals-editorial-policies), archive capture of 2026-06-14, read 2026-12-28).

## Templates

- `templates/checklist.md` — copyable preflight checklist.
- `templates/cover_letter_template.md` — significance-forward cover letter scaffold.


## Submission pass for Science

Use this as a second-pass capability check. First lock the broad discovery claim, decisive evidence, uncertainty/limitations, and why the result belongs in a general-science weekly; then test whether the manuscript addresses general-science reviewers and editors who ask whether the result changes a broad field, is technically decisive, and can be understood outside the subdiscipline.

- **Primary move:** Verify article type, file package, length/display limits, reporting statements, data/code, ethics, competing interests, and current official instructions.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against Nature for similar broad-scope novelty, PNAS for academy-wide breadth, specialist journals when the claim is field-internal; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Blocking gaps】 [...]  (must fix before upload)
【Warnings】 [...]       (should fix)
【Files ready】 main / figures+legends / SM / cover letter / metadata
【Verdict】 GO / NO-GO + the top 3 fixes
【Next】 submit | sci-rebuttal (after decision)
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue science-skills   # from a clone of the AJS repository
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

- **Do not** upload before accession numbers/DOIs exist.
- **Do not** skip the integrity sweep — over-claiming is easy to fix now and costly at review.
- **Do not** rely on memory; run the checklist top to bottom.
