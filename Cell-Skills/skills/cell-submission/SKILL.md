---
name: cell-submission
description: Use as the final preflight before submitting to Cell — a complete checklist across significance, narrative, Highlights/eTOC/Graphical Abstract, Summary, figures, STAR Methods, data, references, and required files. Bundles the checklist and cover-letter templates.
---

# Submission Preflight & Cover Letter (cell-submission)

## When to trigger

- The manuscript is "done" and you're about to upload to Editorial Manager.
- You want a single gate confirming every other cell-* skill's output landed.
- A revision is going back and you need to confirm nothing regressed.

## Master preflight checklist

### Significance & narrative
- [ ] Clears the complete-mechanistic-story bar (`cell-fit` rung ≥ 4, multiple converging lines).
- [ ] Single narrative arc (hypothesis → mechanism → significance); no parallel mini-stories.
- [ ] Title is declarative, names the actor + effect.

### Cell signature artifacts (required at final submission; initial submission is format-free)
- [ ] **Highlights**: 3–4 bullets, each ≤ 85 characters incl. spaces.
- [ ] **eTOC / In Brief blurb**: ≤ 50 words (two sentences), third person, lay language.
- [ ] **Graphical Abstract**: single panel, clear flow, minimal text, exact square of 1200 × 1200 px at 300 dpi, Arial 12–16 pt; not made with general-purpose generative AI.

### Summary & writing
- [ ] **Summary**: single paragraph ≤ 150 words, mechanism named, ≥1 quantified result, no citations.
- [ ] Research article under 7,000 words (incl. main figure legends, excl. STAR Methods and references) with at most 7 figures/tables; short article up to 4,000 words and 4 items.
- [ ] Results have claim-style subheadings; Discussion is interpretive, not a recap.

### Figures & display items
- [ ] Sized to 85 / 114 / 174 mm; min font ~6–7 pt; RGB.
- [ ] Data shown (points + n + replicate type); error bars defined; scale bars present.
- [ ] Colorblind-safe; legends stand alone (title + per-panel + statistics).
- [ ] Image integrity: uncropped key blots in supplement; source data retained.

### STAR Methods
- [ ] **Key Resources Table** complete (antibodies w/ Cat#+RRID; deposited data w/ accession; software w/ version).
- [ ] **Resource Availability** (main-text section after the Discussion) has all three subsections: Lead Contact / Materials Availability / Data and Code Availability.
- [ ] Experimental Model and Study Participant Details incl. ethics (IRB/IACUC, consent, authentication).
- [ ] Method Details reproducible; **Quantification and Statistical Analysis** consolidated.

### Data & code
- [ ] Data deposited; accession numbers/DOIs in hand; mirrored into KRT "Deposited Data."
- [ ] Code public + archived (Zenodo/Mendeley DOI).
- [ ] Three-bullet Data and Code Availability statement complete (data / code / additional).

### References
- [ ] Cell Press **superscript numbers** in text; reference list in **order of first citation**; "et al." only after 10 names; DOIs.
- [ ] Every number resolves to one entry; numbers first appear in ascending order.

### Required files & metadata
- [ ] Main text (Summary, Intro, Results, Discussion, Resource Availability, legends, STAR Methods, references).
- [ ] Figures at required resolution + legends; Graphical Abstract file (final submission).
- [ ] Highlights and eTOC blurb together in one separate Word file (final submission).
- [ ] Supplemental Information (figures/tables/videos + captions).
- [ ] Cover letter (conceptual-advance + completeness forward).
- [ ] Authors, affiliations, ORCIDs, corresponding author, **Lead Contact**.
- [ ] CRediT author contributions; competing interests; funding.
- [ ] **Declaration of interests form** (PDF), required at initial submission; its wording matches the manuscript section.
- [ ] If generative AI was used in writing: a statement naming the tool and the reason, in its own section after the Declaration of Interests (Cell final file requirements; sister journals ask for it from first submission).
- [ ] Suggested / opposed reviewers (if used; at most 3 opposed).

## Final integrity sweep
- [ ] No over-claiming beyond the evidence (re-read Summary + Discussion).
- [ ] Every figure's n, replicate type, error bar, and test defined and consistent with QSA.
- [ ] All accession numbers/DOIs live and correct.
- [ ] Single-blind — do not anonymize.

## What the desk editor is deciding

Submission goes through Cell Press Editorial Manager to an in-house scientific editor who makes the review-or-reject call before any referee sees the file. Two things they cannot recover later must be right at upload: the *conceptual advance* (does this reframe how the field thinks, not just add a data point) and the *completeness* (are the converging lines already in the manuscript, not promised in a rebuttal). The cover letter exists to state both in the editor's own vocabulary. Everything else in the preflight is hygiene; these two are the gate.

Do not open the cover letter with "Please find enclosed our manuscript." Open with the advance. A serviceable first sentence: *"We report that [actor] [mechanism], resolving the long-standing question of [gap] and establishing [principle] as a [broad consequence]."* Then one short paragraph naming the converging lines of evidence (genetics + biochemistry + in vivo, say), one sentence on why Cell's broad readership specifically, and — if relevant — a candid line on any concurrent related work so the editor is not surprised. Keep it to a page.

## Revision-specific gate

When a revised manuscript goes back, run the checklist again but add: every promised experiment from the response letter is now *in* the paper or explicitly justified as out of scope; every referee-driven change is reflected in both the text and the figures (a common regression is updating a panel but not its legend or the Quantification and Statistical Analysis block); the response letter and the manuscript agree on every number; and no new claim crept in during revision without new evidence. Version the figures so an old panel cannot ship by accident.

## Metadata traps specific to Cell Press

- The **Lead Contact** is a distinct required role from the corresponding author and must match the Resource Availability statement exactly — a frequent mismatch.
- Cell uses **single-blind** ("single-anonymous") review, the Cell Press standard; only One Earth and Immunity offer a double-anonymous option (Cell Press, 2026-12-28). Do not strip author identity from the manuscript.
- CRediT contributions, competing-interests, and funding statements must be present as structured fields, not only prose.
- Accession numbers and the Zenodo/Mendeley code DOI must appear identically in the KRT "Deposited Data" rows, the Data and Code Availability statement, and any Editorial Manager metadata field.

## Templates
- `templates/checklist.md` — copyable preflight checklist.
- `templates/cover_letter_template.md` — conceptual-advance cover-letter scaffold.

## Output format

```
【Blocking gaps】 [...]  (must fix before upload)
【Warnings】 [...]       (should fix)
【Files ready】 main / figures+legends / GA / Highlights+eTOC / SI / cover letter / metadata
【Verdict】 GO / NO-GO + the top 3 fixes
【Next】 submit | cell-rebuttal (after decision)
```

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue cell-skills   # from a clone of the AJS repository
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
- **Do not** ship Highlights over 85 characters or an eTOC blurb in the first person.
- **Do not** submit a free-text Methods section instead of STAR Methods.
- **Do not** rely on memory; run the checklist top to bottom.

> Confirm all caps and required files against current Cell Press author guidelines before upload.
