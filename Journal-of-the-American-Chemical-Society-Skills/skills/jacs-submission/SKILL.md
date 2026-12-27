---
name: jacs-submission
description: Use when running the final pre-submission preflight for a Journal of the American Chemical Society (JACS) manuscript via the ACS Publishing Center — files, TOC graphic, SI, CIFs/CCDC, disclosures, and format. Runs the submission checklist — it does not improve the science or prose.
---

# Pre-Submission Preflight (jacs-submission)

## When to trigger

- "We're submitting today" — last check before the ACS Publishing Center upload
- You are unsure which files the ACS Publishing Center expects
- You need a final, mechanical gate on format, SI, and disclosures

## Pre-submission checklist

### Files and system

- [ ] Manuscript in the ACS Word or LaTeX template (strongly encouraged for Articles, not required; without it use Times and Symbol fonts, 1.5 or double spacing)
- [ ] Separate **Supporting Information** PDF
- [ ] **CIF** files for all crystal structures; deposited **before** submission, CCDC numbers obtained and cited; combined checkCIF PDF uploaded as Supporting Information for Review Only
- [ ] **TOC / abstract graphic** on the last page of the manuscript file, labelled "For Table of Contents Only", ≤3.25 in × 1.75 in (8.25 × 4.45 cm), original, no AI-generated imagery
- [ ] Figures at ACS-specified resolution/format; embedded or uploaded as required
- [ ] Submitting via the **ACS Publishing Center** with an ACS ID

### Format

- [ ] Title, author list, affiliations, corresponding author(s) correct; title does not contain "First" or "Novel", a series/part number, or unfamiliar acronyms
- [ ] ORCID linked in the submitting author's profile (required by revision); iDs **not** typed into the manuscript
- [ ] Abstract present (Articles and Communications) and no more than about 250 words; TOC graphic matches the abstract's message
- [ ] Citations in **ACS numbered style**, in order, with abbreviated journal titles **and article titles** (any complete, consistent style is accepted at initial submission)
- [ ] Compound numbering consistent across text, schemes, and SI
- [ ] Article type (Article / Communication) selected to match the manuscript; a Communication is ≤2200 words with no section headings

### Characterization and data (rigor gate)

- [ ] Every new compound: full characterization + purity evidence in SI
- [ ] Copies of key spectra (¹H, ¹³C, diagnostic others) in SI, legible
- [ ] Chiral/HPLC traces for stereochemistry/purity claims
- [ ] checkCIF/PLATON addressed; CCDC numbers correct
- [ ] Mechanism/catalysis claims supported by controls/kinetics/labeling as stated
- [ ] Computational coordinates and details in SI if computation is used

### Disclosures and integrity

- [ ] Cover letter included — required for every submission (advance + fit; urgency statement for a Communication; reviewer suggestions)
- [ ] Conflict-of-interest statement entered by the corresponding author during submission
- [ ] All funding for all authors entered in **both** the Funder Registry Tool and the manuscript (JACS review is single-anonymized, so nothing is blinded)
- [ ] Generative-AI use, if any, disclosed in the Acknowledgments (tool and version, purpose, portions affected; more detail in Methods for substantial use); AI is not an author and may not create or alter data, results, or images of results, or supply the substance of the analysis
- [ ] Author contributions limited to a simple equal-authorship note; itemized contributions are not permitted
- [ ] Data shared publicly and a data availability statement considered (ACS strongly encourages both; the statement is not mandatory for JACS)
- [ ] Preprint / prior / companion-paper disclosure if applicable
- [ ] Safety hazards disclosed for dangerous reagents/procedures
- [ ] No image manipulation beyond uniform, disclosed adjustments

### Reviewers

- [ ] Suggested reviewers listed in the cover letter and entered (six to eight urged; independent, no conflicts)
- [ ] Excluded reviewers entered with brief justification, if any

> Confirm the **current** required files, limits, and policies on the JACS author
> page (see `resources/official-source-map.md`) before submitting; specifics change over time.

## ACS Publishing Center operation notes

- Upload main text, SI, CIFs, and graphics in the slots the portal designates.
- Verify the assembled proof PDF renders all figures, schemes, and Greek/math correctly.
- Enter ORCID, conflicts, funders, and reviewer suggestions in the system fields.
- Keep file sizes within the portal limits; check the generated PDF before approving.

## Assembled-proof audit (the last human read)

The merged PDF that the portal builds is what the editor first sees. Read it
end-to-end once, hunting only for assembly damage:

- [ ] Superscripts/subscripts survived conversion (¹³C, m/z, R1/wR2, °C, Å, δ)
- [ ] ChemDraw schemes rasterized sharply; wedge/hash bonds still distinguishable
- [ ] Bold compound numbers stayed bold in captions and tables
- [ ] Cross-references resolve — no "Scheme ??", no SI pointer to a section that moved
- [ ] TOC graphic sits on the last page of the manuscript file, uncropped, text legible at printed size
- [ ] SI page numbering continuous; SI table of contents matches actual sections
- [ ] CCDC numbers in text match the deposited CIF filenames one-to-one

## Timeline discipline (avoid same-day chaos)

- **Days before:** deposit CIFs with the CCDC and obtain numbers; run checkCIF;
  collect every co-author's contact details and conflict statement; confirm the reviewer
  list with the corresponding author.
- **Day before:** freeze compound numbering; regenerate the SI PDF from the
  frozen text so spectra order matches; verify HRMS calcd/found pairs against
  the final structures one last time.
- **Submission day:** only mechanical steps remain — uploads, metadata, proof
  audit, approve. If a chemistry-content edit surfaces on submission day, stop
  and loop back to `jacs-methods` or `jacs-writing-style`; do not patch in the portal.

## What triggers a bounce-back before review

- Abstract/TOC graphic mismatch — the graphic shows chemistry the abstract never claims
- A CIF that fails checkCIF with unexplained A-level alerts
- SI referenced in the text ("see Figure S12") but the figure absent from the uploaded SI
- Corresponding-author email that differs between the manuscript and the portal record

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jacs-skills   # from a clone of the AJS repository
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

- Submitting with CIFs undeposited or CCDC numbers as placeholders
- SI missing spectra copies for some compounds
- "Data available on request" instead of deposited data and complete SI
- TOC graphic that violates ACS size rules or doesn't show the chemistry
- Non-ACS reference formatting left from a reference manager
- Forgetting the cover letter or the conflict/funding disclosures

## Output format

```
【Files】manuscript / SI / CIFs / TOC graphic — present? [...]
【Format】ACS layout, citations, numbering — OK / fix: [...]
【Rigor gate】characterization + CCDC + mechanism support — OK / gaps: [...]
【Disclosures】COI / funding / data / preprint / safety — OK / missing: [...]
【Reviewers】suggested / excluded — entered? Y/N
【Verdict】ready to submit / blockers: [...]
【Next】await decision → jacs-revision
```

## Related resources

- [`templates/checklist.md`](templates/checklist.md) — full pre-submission self-check by section
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — JACS-style manuscript skeleton (Article/Communication, SI structure)
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — submission portal, CCDC deposition, ACS templates and styles
