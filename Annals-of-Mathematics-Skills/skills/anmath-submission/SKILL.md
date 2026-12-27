---
name: anmath-submission
description: Use when running the final pre-submission preflight for an Annals of Mathematics manuscript — AMS-LaTeX compile, theorem environments, abstract and MSC, references, arXiv, figures, and portal logistics. Checks readiness; does not assess significance (anmath-scope-fit) or correctness (anmath-referee-strategy).
---

# Pre-Submission Preflight (anmath-submission)

## When to trigger

- "I'm submitting tomorrow"
- Final check before clicking submit on the portal
- Unsure what files and metadata the submission system needs

> Venue facts below were read on the official guidelines page on 2026-12-27. Re-check that page before
> submitting: the portal changed in August 2026, and AI rules are likely to keep moving.

## Required by the Annals guidelines

- [ ] Submitted through **EditFlow**, https://ef.msp.org/submit/annals (papers submitted before
      August 22, 2026 stay in the old database)
- [ ] A single **PDF**, written in **English, French or German**
- [ ] **AI USE DECLARATION** in the manuscript — mandatory for every paper. If an AI tool or LLM
      contributed an idea or proof, describe it and give its location. AI agents cannot be authors
- [ ] **Abstract of about 200 words or less**, self-contained, with no reference to the bibliography;
      a non-English paper needs a second abstract in English
- [ ] **Bibliography** complete, with article titles and page ranges; every entry cited in the text
- [ ] Not previously published, not a thesis, not under consideration elsewhere, and not a revision of a
      paper the Annals rejected (unless the board invited resubmission)
- [ ] Every coauthor knows of the submission and has their own valid email address
- [ ] No article publishing charge (APC) to budget for

## Preflight checklist

### TeX and format

- [ ] Source compiles cleanly with a standard distribution; no errors, no missing refs
- [ ] AMS environments used (`amsthm` for theorem/lemma/proposition/definition/remark/proof)
- [ ] A single, consistent theorem-numbering scheme throughout
- [ ] All cross-references (`\cref`/`\eqref`) resolve; no "??" in the PDF
- [ ] Submitted PDF is the version produced by the source you will provide on acceptance

### Front matter

- [ ] Title, author(s), affiliations, and contact consistent with portal entries
- [ ] Abstract present, self-contained, states the Main Theorem in plain terms
- [ ] MSC subject classification: primary + secondary, matching the headline result (good practice; the
      guidelines do not ask for it)
- [ ] Keywords (if requested) chosen to match the area
- [ ] Acknowledgments and funding stated as the journal requires

### Mathematical content

- [ ] Main Theorem stated precisely and early (see anmath-results-framing)
- [ ] Proof complete and gap-free; no unresolved "clearly"/"it is easy to see"
- [ ] Every external result invoked is published and precisely cited
- [ ] No essential step rests on an unpublished/unverifiable claim
- [ ] Computer-assisted steps (if any) documented with archived code/data

### Proof-risk pass

- [ ] Each "standard" argument points to an exact theorem, lemma, or appendix proof
- [ ] Boundary cases, degenerate cases, and parameter exclusions are either proved or explicitly ruled out
- [ ] Notation introduced for one local proof is not reused with a conflicting meaning later
- [ ] Any computer-assisted verification has a human-readable statement of what was certified

### References

- [ ] Bibliography uses consistent style (BibTeX, MathSciNet abbreviations / `\MR`)
- [ ] Every citation in text appears in the bibliography and vice versa
- [ ] Preprints labeled as such; replace with version-of-record where available
- [ ] Closest prior results cited with correct authors and statements

### Figures / diagrams (if any)

- [ ] Vector format (PDF/EPS); labeled; referenced in text; genuinely necessary
- [ ] Commutative diagrams typeset with `tikz-cd`/`amscd`, arrows consistent

### Logistics

- [ ] arXiv preprint id ready to declare (if you posted one)
- [ ] Cover letter prepared if the portal requests it — the guidelines do not mention one (see
      anmath-cover-letter)
- [ ] File size / format within portal limits
- [ ] Coauthors have approved the final version

## Submission system notes (verify currency)

- EditFlow takes the PDF for review; source material is requested by email after acceptance. LaTeX is
  encouraged and BibTeX preferred; the `aomart` class is optional.
- Holiday notice on the portal (read 2026-12-27): the office is closed until **4 January 2027**; please
  send no status queries before 31 January 2027.
- The portal warns that repeated out-of-scope or substandard submissions, including manuscripts
  generated largely by AI or claiming major open problems without valid new methods, can lead to
  limits on an author's ability to submit.
- Be prepared for a long review — allow a year or more as a planning assumption; the journal states no timeline.
- Keep the exact submitted source under version control for later `latexdiff` revisions.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue annals-of-mathematics-skills   # from a clone of the AJS repository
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

- Submitting a PDF that does not match the source you will later provide
- Omitting the AI USE DECLARATION, or listing an AI tool as an author
- Emailing a new submission instead of using EditFlow
- Broken cross-references ("Theorem ??") left in the compiled file
- Missing or mismatched MSC classification
- Bibliography in a default reference-manager style, inconsistent abbreviations
- Citing a preprint for an essential step that has since been superseded or withdrawn
- Discovering the portal wanted a cover letter only at the upload step

## Output format

```
【Compiles cleanly】yes / no
【AI USE DECLARATION】present / MISSING (blocker)
【Abstract ≤ ~200 words + MSC】present / missing: ...
【Proof gaps】none / BLOCKER: ...
【References】in-text↔bib reconciled; preprints labeled
【Figures/diagrams】none / vector & referenced
【arXiv id】... / none
【Cover letter】prepared / not required
【Next step】anmath-referee-strategy (stress-test) → submit; then await report → anmath-revision
```

## Associated resources

- [`templates/manuscript_template.md`](templates/manuscript_template.md) — AMS-style manuscript skeleton (front matter, theorem environments, sectioning, references)
- [`templates/checklist.md`](templates/checklist.md) — 8-section pre-submission self-check
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — TeX/AMS packages, MathSciNet/zbMATH, proof assistants, diagram tools
