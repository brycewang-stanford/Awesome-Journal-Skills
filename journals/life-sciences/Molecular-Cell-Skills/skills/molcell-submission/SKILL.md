---
name: molcell-submission
description: Use as the final preflight before submitting to Molecular Cell — a complete checklist across mechanism, single-mechanism arc, length budget, figures, STAR Methods, data deposition, numbered references, front-matter artifacts, and required files. Bundles the checklist and cover-letter templates.
---

# Submission Preflight & Cover Letter (molcell-submission)

## When to trigger

- The manuscript is "done" and you're about to upload to Editorial Manager.
- You want a single gate confirming every other molcell-* skill's output landed.
- A revision is going back and you need to confirm nothing regressed.

## First submission versus revision

Molecular Cell's **initial submission has no fixed format**. It needs a manuscript with title, author details, abstract, and enough experimental detail; a cover letter; and the **completed declaration of interests form**. Highlights, eTOC blurb, Graphical Abstract, the full STAR Methods layout, and the reference style below are revision and final-submission requirements. Preparing them early is optional.

A **presubmission inquiry** (title, abstract, and why the work is significant) can be e-mailed to the journal; the stated reply time is 2–5 business days.

## Master preflight checklist

### Mechanism & narrative
- [ ] Clears the deep-mechanism bar (`molcell-fit` rung ≥ 3; orthogonal validation; physiological relevance).
- [ ] Single-mechanism arc (question → mechanism → physiological consequence); no technique catalog.
- [ ] Separation-of-function / point-mutant evidence ties the mechanism to the phenotype.
- [ ] Title is declarative, names the molecular actor + molecular action; ≤145 characters incl. spaces in the final files; no "new" or "novel" as a priority claim.

### Length & structure
- [ ] Main text ≤7,000 words incl. main figure legends (Short Article ≤4,000).
- [ ] Display items ≤7 (Short Article ≤4); extras in Supplemental Information.
- [ ] Results have molecular-claim subheadings; Discussion interpretive (model + excluded alternative), not a recap, with a **Limitations of the Study** subsection (required in the final files).

### Front-matter artifacts (revision / final submission)
- [ ] **Highlights**: three or four, each ≤ 85 characters incl. spaces.
- [ ] **eTOC / In Brief blurb**: ≤50 words, third person, accessible language.
- [ ] **Graphical Abstract**: single panel, clear flow, minimal text, 1200 × 1200 pixels at 300 dpi, no generative-AI imagery.
- [ ] **Summary**: single paragraph (≤150 words), mechanism named, ≥1 quantified result, no citations.
- [ ] **Keywords**: up to 10, after the Summary.

### Figures & display items
- [ ] Sized to 85 / 114 / 174 mm; min font ~6–7 pt; RGB.
- [ ] Data shown (points + n + replicate type); error bars defined; primary data (gels/traces/maps) shown.
- [ ] Blot integrity: uncropped key blots in supplement; source scans retained; splices disclosed.
- [ ] Structures: resolution/FSC/refinement reported; contacts supported by density.
- [ ] Genomics: normalization + replicate metric stated; colorblind-safe throughout.

### STAR Methods
- [ ] **Key Resources Table** complete (antibodies w/ Cat#+RRID; plasmids/oligos/purified proteins; deposited data w/ accession; software w/ version).
- [ ] **Resource Availability** (main-text section after the Discussion, not in STAR Methods): Lead Contact / Materials Availability / Data and Code Availability.
- [ ] Experimental Model and Study Participant Details incl. ethics (IRB/IACUC, consent, authentication, mycoplasma).
- [ ] Method Details reproducible (purification/reconstitution/pipelines); **Quantification and Statistical Analysis** consolidated.

### Data & code
- [ ] Data deposited (GEO/PDB+EMDB/PRIDE); accession numbers/DOIs in hand (required before acceptance); mirrored into KRT "Deposited Data."
- [ ] Structures deposited with maps/structure factors; code public + archived (Zenodo/Mendeley DOI).
- [ ] Data and Code Availability statement complete (data / code / additional).

### References
- [ ] Cell Press **numbered** superscript in text, in order of first appearance.
- [ ] Reference list numbered by appearance; full author lists; abbreviated journal names.
- [ ] Every superscript resolves to one entry; no uncited entries; single merged list incl. STAR Methods.

### Required files & metadata
- [ ] Main text (Summary, Intro, Results, Discussion, Resource Availability, acknowledgments and declarations, legends, STAR Methods, references).
- [ ] Figures at required resolution + legends; Graphical Abstract file.
- [ ] Highlights and eTOC blurb files/fields.
- [ ] Supplemental Information (figures/tables/videos + captions).
- [ ] Cover letter (mechanistic-advance forward).
- [ ] Authors, affiliations, ORCIDs, corresponding author, **Lead Contact**.
- [ ] **Declaration of interests form** completed (required at first submission).
- [ ] Author Contributions section (required for primary research; CRediT encouraged); declaration of interests; funding in the Acknowledgments.
- [ ] **Declaration of generative AI** if AI tools were used in preparing the manuscript (grammar, spelling, and reference tools exempt); AI used in the research itself goes in STAR Methods.
- [ ] Suggested reviewers (if used); at most three reviewer exclusions.

## Final integrity sweep
- [ ] No over-interpretation beyond the evidence (re-read Summary + Discussion + structure claims).
- [ ] Every figure's n, replicate type, error bar, and test defined and consistent with QSA.
- [ ] All accession numbers/DOIs live and correct; structure map-model fit matches the deposited entry.
- [ ] Single-anonymous review — do not anonymize; Molecular Cell is not among the Cell Press journals listed as offering a double-anonymous option.

## What the desk editor is deciding

Submission goes through Cell Press Editorial Manager to an in-house scientific editor who makes the review-or-reject call before any referee sees the file. Two things they cannot recover later must be right at upload: the *mechanistic depth* (is the molecular event proven, or only proposed) and the *orthogonal validation* (are the independent lines already in the manuscript, not promised in a rebuttal). The cover letter exists to state both in the editor's vocabulary. Everything else in the preflight is hygiene; these two are the gate.

Do not open the cover letter with "Please find enclosed our manuscript." Open with the mechanism. A serviceable first sentence: *"We show that [molecular actor] [molecular action] by [mechanistic detail], resolving how [process] is controlled and why [physiological outcome] depends on it."* Then one short paragraph naming the orthogonal lines of evidence (e.g., structure + reconstitution + separation-of-function genetics), one sentence on why Molecular Cell's mechanism-focused readership specifically, and — if relevant — a candid line on concurrent related work. Keep it to a page.

## Revision-specific gate

When a revised manuscript goes back, run the checklist again but add: every promised experiment from the response letter is now *in* the paper or explicitly justified as out of scope; every referee-driven change is reflected in both text and figures (a common regression is updating a panel but not its legend or the QSA block); the response letter and the manuscript agree on every number; no new mechanistic claim crept in without new evidence; and any re-processed structure/genomics matches the deposited entry. Version figures so an old panel cannot ship by accident.

## Metadata traps specific to Cell Press
- There is exactly one **Lead Contact**, who must also be a corresponding author, and the name must match the Resource Availability statement exactly.
- Molecular Cell uses **single-anonymous** review; do not strip author identity.
- Preprints: only the **original submitted version** may be posted; Cell Press does not support posting later versions, including the accepted one.
- Color figures carry charges under the subscription route (USD 1,000 for the first, USD 275 for each additional); they are waived with open access.
- Author Contributions is a dedicated section after the Acknowledgments (CRediT encouraged); interests go in both the declaration form and the Declaration of Interests section; funding goes in the Acknowledgments.
- Accession numbers and the Zenodo/Mendeley code DOI must appear identically in the KRT "Deposited Data" rows, the Data and Code Availability statement, and any Editorial Manager metadata field.

## Templates
- `templates/checklist.md` — copyable preflight checklist.
- `templates/manuscript_template.md` — Molecular Cell manuscript skeleton (STAR Methods, KRT, eTOC blurb, Highlights, cover-letter scaffold).

## Output format

```
【Blocking gaps】 [...]  (must fix before upload)
【Warnings】 [...]       (should fix)
【Files ready】 main / figures+legends / GA / Highlights+eTOC / SI / cover letter / metadata
【Verdict】 GO / NO-GO + the top 3 fixes
【Next】 submit | molcell-rebuttal (after decision)
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue molcell-skills   # from a clone of the AJS repository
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

- **Do not** let a paper reach acceptance without deposited data, structures, and code; deposition is a condition of acceptance.
- **Do not** ship Highlights over 85 characters or an eTOC blurb in the first person.
- **Do not** return a revision with a free-text Methods section instead of STAR Methods, or with author–date citations — Molecular Cell is numbered.
- **Do not** rely on memory; run the checklist top to bottom.

> Confirm all caps and required files against the current Molecular Cell information-for-authors page before upload.
