---
name: crim-submission
description: Use when running the final pre-submission preflight for Criminology (ASC; Wiley through 2026, Taylor & Francis from January 2027) via the official online submission link — anonymized main document plus separate title page, APA-based formatting, bias-free language, double-anonymized review, single-submission commitment, preprint and AI-disclosure rules, abstract and Research Note caps, and the January 2027 publisher change. Final checks; it does not draft content.
---

# Submission Preflight (crim-submission)

The last check before pressing submit. **First confirm where to submit:** *Criminology* leaves Wiley for
**Taylor & Francis in January 2027**, and the rules below are the Wiley-era ones.
*Criminology* uses **double-anonymized** review, so the most common avoidable failure is an
under-anonymized main document.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata the official online submission system expects
- Confirming the manuscript is anonymized and formatted to the journal's APA-based style

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** American Society of Criminology (ASC) / Wiley through 2026, Taylor & Francis from
  January 2027 (https://www.tandfonline.com/journals/ucrm20).
- **Portal:** 待核实; ask the editorial office before uploading. Wiley's guidelines point to Research Exchange
  (https://authors.wiley.com/journal/CRIM), while the ASC journal page (archive copy of 2026-11-21) links to
  ScholarOne (https://mc.manuscriptcentral.com/criminology). ASC's editor call said new submissions would pass to the new
  editors in fall 2026, and no Taylor & Francis portal link could be read on 2026-12-27.
- **Review model / files:** **double anonymized**; prepare a separate **title page** and **anonymized
  main document**.
- **Style:** **a form of APA**; fall back to **APA (6th ed.)** for anything unspecified; author-date,
  alphabetical reference list; everything **double-spaced**.
- **Author bio:** a short biography (**< 100 words**) per author on the title page.
- **Language:** **APA bias-free, person-first** language for justice-involved populations.
- **Exclusivity:** **one journal at a time** — simultaneous submission is not allowed.
- **Abstract:** one paragraph, **less than 200 words**.
- **Length:** no Article cap found in the Wiley guidelines. **Research Notes:** strictly **5,000 words** including
  abstract, footnotes, endnotes and references, with at most **two** figures or tables combined.
- **Footnotes:** at most **12**, each no more than 6 lines; no endnotes.
- **AI use in writing:** add a section "Declaration of Generative AI and AI-assisted technologies in the writing
  process" before the References, naming the tool, version and prompts. Not needed for basic grammar or spelling
  checks or when there is nothing to disclose.
- **ORCID:** Wiley ACT lists ORCID as **Encouraged** for *Criminology*.
- **Fees / OA:** Wiley ACT lists **Hybrid Open Access** and an optional **APC of $3,750**; do not treat
  that APC as a submission fee, and do not budget it for a paper published by Taylor & Francis.
- **Preprints:** Wiley ACT lists *Criminology* as **Does Not Accept Preprints** (still so in the December 2026
  file). Taylor & Francis allows preprints by default, but its rule for this journal could
  not be read; ask before posting.

## Preflight checklist

### Files & length
- [ ] Separate **title page** (authors, affiliations, < 100-word bios) prepared as its own file
- [ ] **Anonymized main document** uploaded separately
- [ ] Submission route confirmed with ASC (Wiley or Taylor & Francis)
- [ ] Abstract under 200 words; ≤ 12 footnotes; Research Note ≤ 5,000 words all-in with ≤ 2 exhibits
- [ ] AI declaration included before the References if AI was used in writing

### Anonymity (blinded workflow)
- [ ] No author names, affiliations, or acknowledgments in the main document
- [ ] No obvious self-references ("as we showed in…"); self-citations neutralized
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Restricted-data acknowledgments/grant numbers kept off the main document

### Format & language
- [ ] APA-based style; consistent author-date citations; double-spaced throughout
- [ ] **Bias-free, person-first** language for offenders, victims, justice-involved people
- [ ] Figures/tables/maps self-contained and accessible (see `crim-tables-figures`)
- [ ] Corresponding-author **ORCID** ready (encouraged by Wiley ACT)

### Compliance & files
- [ ] Ethics / IRB / human-subjects + data-use agreements in order
- [ ] **Single-submission** commitment honored (not under review elsewhere)
- [ ] Data-availability statement + reproducibility package staged (see `crim-data-and-transparency`)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue crim-skills   # from a clone of the AJS repository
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

- Author identifiers left in the main document, acknowledgments, or file metadata (breaks anonymity)
- Mixing citation styles or single-spacing the manuscript
- Stigmatizing labels instead of person-first language
- Submitting while the paper is under review at another journal (prohibited)
- Sending a policy-evaluation paper here instead of *Criminology & Public Policy*

## Anonymity failure modes that trip the desk (Criminology specifics)

Because *Criminology* runs a blinded workflow, the most common avoidable bounce-back at the
desk is a main document that quietly de-anonymizes the author. Crime research has its own leak channels.
Scan for each before upload.

| Leak channel | Criminology-specific example | Fix before submit |
|--------------|------------------------------|-------------------|
| Self-citation phrasing | "as we found in our Philadelphia cohort study" | neutralize to third person, cite plainly |
| Restricted-data acknowledgment | named NACJD enclave grant or agency MOU in text | move to title page / cover note |
| Named field site | the specific police department in a hot-spot trial | generalize ("a large U.S. municipal agency") |
| File metadata | author name in the .docx properties or track-changes | strip document properties and comments |
| Cohort/IRB protocol number | tying the sample to one identifiable PI | remove from main document |

## Worked vignette: a one-page preflight (illustrative)

A team uploading a recidivism survival study splits the file into a title page (authors, affiliations,
three < 100-word bios) and an anonymized main document; confirms double-spacing across the 6 tables and
references; converts "felons" to "people with a prior conviction"; strips the agency name from methods;
and stages the NACJD access note off the main document. They cut the abstract to 185 words and confirm with ASC
whether the paper goes to Wiley or Taylor & Francis.

## Referee/editor-desk pushback at submission (the Criminology fix)

- *"Anonymity is broken in section 3."* Fix: third-person self-reference; identifying details to the cover note.
- *"Citation style is inconsistent."* Fix: one APA-based style end to end via a reference manager.
- *"Stigmatizing labels throughout."* Fix: APA bias-free, person-first language for justice-involved people.

## Output format

```
【Files】title page + anonymized main document both prepared? [Y/N]
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Route】Wiley or Taylor & Francis portal confirmed? [Y/N]
【Abstract < 200 words, ≤ 12 footnotes, Research Note cap】[Y/N]
【AI declaration】included if needed? [Y/N/NA]
【APA-based style + double-spaced】[Y/N]
【Bias-free / person-first language】[Y/N]
【Single submission + ethics/DUA】[Y/N]
【Data + transparency staged】[Y/N]
【Next】await decision → crim-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — portal route, APA-based style, double-anonymized review, ACT OA/ORCID/preprint fields
