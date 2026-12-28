---
name: jedpsych-submission
description: Use when running the final pre-submission preflight for the Journal of Educational Psychology via Editorial Manager — masked-review anonymization, the 12,000-word format and 250-word abstract, APA 7th-edition style, JARS reporting, and the Transparency and Openness subsection with data/materials/code identifiers. Final checks; it does not draft content.
---

# Submission Preflight (jedpsych-submission)

The last check before submitting through **Editorial Manager** (`editorialmanager.com/edu`). The things
that most often sink a Journal of Educational Psychology submission are **broken masking**, **busting the
word format**, and **incomplete transparency/JARS reporting**. Verify volatile specifics (format numbers,
policy wording, current editor, portal) on the official APA page first (检索于 2026-12-27；以官网为准).

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure what the format, masking, and transparency requirements demand
- Confirming the abstract, anonymization, Transparency and Openness subsection, and deposits are in order

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** American Psychological Association (APA).
- **Portal:** **Editorial Manager**, `editorialmanager.com/edu` (Word `.docx`, or LaTeX `.tex` zip + PDF).
- **Editors:** in transition. **Young-Suk Kim** (UC Irvine) is incoming editor for 2027 and has handled all new
  submissions in 2026; **Panayiota Kendeou** is outgoing (2021–26). The format limits below come from
  the guidelines as archived 2026-02-04, under Kim's office; check them on the live page.
- **Review:** **masked** — both author and reviewer identities are masked.
- **Length:** manuscripts generally **≤ 12,000 words** (≈ 40 double-spaced pages, **12-pt Times New
  Roman**), **excluding** references, tables, figures, and appendices. Editors may send an over-length paper
  back to be shortened and returned **as a new submission**.
- **Abstract:** **≤ 250 words** on a separate page, followed by **up to five keywords**.
- **Cover letter:** carries the title and all authors' names and affiliations, and **identifies any masked
  references** so the editor can see them. Mention badge eligibility here.
- **Style:** **APA 7th edition** (APA Publication Manual, 7th ed.), double-spaced.
- **Transparency:** a **Transparency and Openness subsection at the end of the Method section** stating data,
  materials, and analysis-code availability with **persistent identifiers** (or that they are not available), and
  whether or not any work was preregistered. Empirical papers must meet the TOP "disclosure" level.
- **Author contributions:** the submitting author is asked for every author's **CRediT** roles at submission.
- **Author note (keep anything identifying out of the masked file):** funding, conflicts of interest, 2–4 sentences on any prior
  dissemination of the data or findings, and a link to any preprint.
- **AI use:** APA policy requires generative-AI use in drafting to be **disclosed in the manuscript and cited**;
  AI used for editing must be disclosed too. Only grammar checkers, citation software, and plagiarism detectors
  are outside the policy.
- **Ethics:** state in writing that the sample was treated in line with APA ethical standards (APA supplies a
  certification form); keep the name of the IRB's institution out of the masked file.
- **At revision:** a 2–3 sentence **Educational impact and implications statement** in plain English goes after
  the abstract of the revised manuscript.
- **Standards:** **JARS** (quantitative/qualitative/mixed) is encouraged, as is the 21-word disclosure
  statement; **JARS-REC** is an APA standard the JEP guidelines do not name (需复核); **preregistration encouraged
  but not mandatory** (disclose status, provide links); **Open Science Badges** (Open Data, Open Data with
  Protected Access, Open Materials, Preregistered, Preregistered+Analysis Plan) available with a signed
  disclosure form.
- **Fee / open access:** **no submission fee** ("Submitting a manuscript for peer review is free of charge").
  Optional open access costs an **APC of USD 3,500** across APA subscription journals (APA page as archived
  2026-11-30), waived at Read and Publish institutions; it must be requested before publication.
- **Types:** primary empirical articles; **Registered Reports** (two-stage; intervention studies and secondary
  data analyses especially welcome); **direct replications** (put "A Replication of XX Study" in the subtitle and
  abstract); occasional exceptionally important meta-analyses; single-instrument validation studies are
  typically out of scope.

## Preflight checklist

### Format & abstract
- [ ] Body **≤ 12,000 words** (excluding references, tables, figures, appendices)
- [ ] Abstract **≤ 250 words** on a separate page; up to five keywords after it
- [ ] Cover letter with all author names/affiliations and any masked references identified
- [ ] APA 7th edition, double-spaced, 12-pt Times New Roman; statistics with effect sizes + CIs

### Masked review (anonymization)
- [ ] First page omits author names/affiliations; includes title + submission date
- [ ] No identifying grant numbers, IRB/institution/site/district names
- [ ] Self-citations phrased in the third person (not "our prior work")
- [ ] Repository / preregistration links **anonymized**; file metadata stripped

### Transparency & standards
- [ ] **Transparency and Openness subsection**: data, materials, analysis code availability + DOIs (or
  justified restriction)
- [ ] **Analysis code** deposited; reproduces results in a fresh session
- [ ] **Preregistration** status stated either way, linked if any; deviations noted (preregistering is optional, stating it is not)
- [ ] Generative-AI use, if any (editing included), disclosed in the manuscript and cited
- [ ] Written statement of compliance with APA ethical standards ready
- [ ] **JARS / JARS-REC** items walked for the design (encouraged); participant/context reporting done
- [ ] Badge disclosure form signed (if applying for Open Science Badges)

### Design & stats
- [ ] Nesting modeled (multilevel/SEM) where students are nested; cluster-level inference
- [ ] Effect sizes + CIs + educational interpretation for major results
- [ ] Sample-size justification at the right level; full disclosure of exclusions/attrition

## Worked micro-example — preflight verdict (illustrative)

Running the cluster-randomized reading trial through the gate the night before upload:

```
Length:    body 10,840 / 12,000 words (refs/tables/figures excluded) → PASS
Abstract:  236 words; states design (48 classrooms), effect (g = 0.23,
           95% CI [0.06, 0.40]), and the implication → PASS
APA:       7th edition, double-spaced; ES + CI throughout → PASS
Masked:    no names/affiliations; grant# and district name removed; self-
           cites third-person; anonymized data + prereg links; metadata stripped → PASS
Transparency: data (de-identified) + materials + code each have a DOI;
           restricted raw data has an access path; subsection present → PASS
Standards: JARS quantitative + JARS-REC items complete; prereg linked → PASS
Stats:     two-level model, ICC reported, mediation; cluster-level power → PASS
Verdict:   ready to upload to Editorial Manager.
```

## Last-mile failure modes that trigger a return

| Failure | Caught by | Quick fix |
|---------|-----------|-----------|
| Body 13,500 words | length check | move secondary material to online supplement; tighten |
| Abstract 280 words | abstract check | cut to ≤ 250; keep design + effect + implication |
| Grant number / district name visible | masking check | remove all identifying cues before upload |
| "Our previous study showed…" | masking check | rephrase self-citations in the third person |
| No statement on data, materials, or code | transparency check | say where each is, or that it is not available; a DOI deposit is stronger than "on request" |
| Clustered data, single-level model | rigor check | refit multilevel; report ICC (route to `jedpsych-data-analysis`) |

> Volatile specifics (exact word/abstract limits, portal, current editor, badge wording) change.
> Re-confirm every number above against the journal's current submission guidelines before relying on it.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue journal-of-educational-psychology-skills   # from a clone of the AJS repository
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

- Submitting over the 12,000-word body limit or with a 250+ word abstract
- Identity leaks (names, grant numbers, sites, first-person self-cites) under masked review
- Missing or empty Transparency and Openness subsection
- Incomplete JARS / JARS-REC reporting
- Clustered data not modeled with multilevel/SEM methods

## Output format

```
【Length】body ≤ 12,000 words (excl. refs/tables/figures/appendices)? [Y/N]
【Abstract】≤ 250 words + design + effect + implication? [Y/N]
【APA 7th + double-spaced】[Y/N]
【Masked】names/affiliations/grant#/site/IRB/self-cites/links/metadata? [Y/N]
【Transparency】data + materials + code + DOIs + subsection? [Y/N]
【Standards】JARS / JARS-REC complete; preregistration disclosed? [Y/N]
【Design/stats】nesting modeled; effect sizes + CIs + interpretation? [Y/N]
【Next】await decision → jedpsych-rebuttal on R&R
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — the full pre-submission self-check for this venue
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — repositories, DOIs, JARS checklists, `papaja`, multilevel/SEM tools
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official APA Journal of Educational Psychology URLs behind every fact in this pack
