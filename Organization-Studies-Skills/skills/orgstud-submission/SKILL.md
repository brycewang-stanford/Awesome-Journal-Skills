---
name: orgstud-submission
description: Use when running the final pre-submission preflight for Organization Studies (OS) via ScholarOne — double-anonymization, the 13,000-word cap, the 300-word unstructured abstract, the keyword rule, and SAGE house format. Final checks; it does not draft content.
---

# Submission Preflight (orgstud-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ScholarOne
- Unsure which files and fields the OS ScholarOne form expects
- Confirming the manuscript is properly anonymized for double-anonymized review
- Checking length, abstract, and keyword rules against OS's actual limits

## Process facts (source map re-verified 2026-11-24; article types and FT50 status read 2026-12-27; re-confirm on the SAGE OS and EGOS pages)

- OS is published by **SAGE for EGOS** (founded 1980; ISSN 0170-8406 print / 1741-3044 online; monthly). It is **not on the current FT50**: the Financial Times removed it in the revision published 29 April 2026, so do not count an OS article as FT50 on that list; how schools treat papers from before the change is for each school to say. Submission is via **ScholarOne Manuscripts** at `mc.manuscriptcentral.com/orgstudies`.
- **Article types: research articles must be empirical.** Since June 2025 OS does not accept conceptual, theoretical or review articles that develop theory without empirical data; send those to the sister journal *Organization Theory*. "X and Organization Studies" essays and Perspectives articles need the Editors-in-Chief's green light, and Agora pieces an advance note to them, before you submit. The EGOS aims page still described conceptual articles as welcome on 2026-12-27; the SAGE pages carry the newer rule.
- **Review model: double-anonymized** — both author and reviewer identities are concealed. This drives the whole preflight: the manuscript must carry **no identifying information**, and author details go on a **separate title page** uploaded as a distinct file (检索于 2026-06；以官网为准).
- **Length: ≤13,000 words including references and appendices** for research articles (Perspectives and Method/ology articles: 13,000 including references; "X and OS" essays: 7,500 including references; Agora: 2,000 including references) (read 2026-12-27；以官网为准). This is generous by US standards and signals OS's tolerance for discursive, theoretically-developed prose — but the cap is inclusive of references/appendices, which surprises authors.
- **Abstract: unstructured, ≤300 words** (not a structured abstract) (检索于 2026-06；以官网为准).
- **Keywords: 5–7**, with **four selected from the OS ScholarOne keyword list** and the remainder free (检索于 2026-06；以官网为准).
- **Referencing: APA 7th edition, without exceptions** — OS switched from its SAGE-Harvard-based house style on **14 August 2025** (OS Style and Reference Guide, August 2025 revision; re-verified 2026-11-24；以官网为准).
- Managing editor (EGOS office): Sophia Tzagaraki (osofficek@gmail.com); Editors-in-Chief **John Amis and Tammar B. Zilber** (re-verified 2026-11-24 on the EGOS editors page; Renate Meyer, Paolo Quattrone and Daniel Hjorth are *former* co-EiCs, and EGOS is recruiting a new Co-EiC for a term from September 2027 — confirm the live masthead before naming an editor).
- **No submission fee.** Open-access/APC exact terms are **待核实** — confirm the OA option and any charge on the SAGE OS page before relying on them (checked 2026-06-22).

## Preflight checklist

### Article type
- [ ] A research article **draws on empirical data**; a theory-only or review paper goes to *Organization Theory*, not OS
- [ ] Essay, Perspectives or Agora: the Editors-in-Chief have been contacted, and for the first two have given a green light
- [ ] Special issue: the call's own scope is met (the "Architecture of Hope" call, for one, takes empirical and methodological papers but no theoretical ones)

### Anonymization (double-anonymized review)
- [ ] Manuscript file contains **no author names, affiliations, acknowledgements, or funding** that identify authors
- [ ] **Self-citations neutralized** (cite in third person; no "as we showed in...")
- [ ] Document properties / file metadata stripped of author identity
- [ ] Separate **title page** uploaded with full author details, affiliations, acknowledgements
- [ ] Site/organization identities masked if confidentiality requires (state the masking)

### Format & length
- [ ] Total **≤13,000 words including references and appendices** (essay ≤7,500; Agora ≤2,000)
- [ ] **Unstructured abstract ≤300 words**
- [ ] **5–7 keywords**, four from the OS ScholarOne list
- [ ] **APA 7th** referencing throughout (OS house rule since 14 Aug 2025)
- [ ] Figures/tables prepared to SAGE artwork specs; legible in greyscale
- [ ] Effect magnitudes/CIs interpreted (quant); data structure + process figures present (qual)

### Declarations & policy
- [ ] Not under review elsewhere; original work; AI not listed as an author (per SAGE policy)
- [ ] Ethics/consent statements for fieldwork; data-availability statement as required
- [ ] Conflict-of-interest and funding statement prepared (on the title page, not the blinded file)
- [ ] OA option / any APC checked on the SAGE OS page (待核实)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue organization-studies-skills   # from a clone of the AJS repository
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

- Submitting a conceptual, theory-only or review manuscript as a research article (not accepted since June 2025)
- Uploading an essay, Perspectives or Agora piece without contacting the Editors-in-Chief first
- Describing OS as a current FT50 journal
- Leaving author-identifying self-citations or acknowledgements in the blinded manuscript
- Treating the 13,000-word cap as excluding references/appendices (it does not)
- Submitting a structured abstract or exceeding 300 words
- Fewer than four keywords from the OS ScholarOne list
- Putting funding/COI in the blinded file instead of the title page
- Assuming an APC applies (or doesn't) without checking — mark 待核实

## Output format

```text
【Article type】empirical research article, or editor-arranged type? [Y/N]
【Anonymization】no author info in manuscript; self-cites neutral; separate title page? [Y/N]
【Length】≤13,000 words incl. refs/appendices (essay 7,500; Agora 2,000)? [Y/N]
【Abstract】unstructured ≤300 words? [Y/N]
【Keywords】5–7, four from OS ScholarOne list? [Y/N]
【Referencing】APA 7th? [Y/N]
【Declarations】ethics / data / COI / funding on title page? [Y/N]
【Next step】submit via ScholarOne → orgstud-review-process for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
