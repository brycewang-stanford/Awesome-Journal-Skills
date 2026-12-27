---
name: expecon-submission
description: Use when running the final pre-submission preflight for an Experimental Economics (ExpEcon) manuscript via the Editorial Manager portal — the no-deception/incentive gates, instructions-at-submission rule, single-anonymized review, and replication-package prep. Final checks; it does not draft content.
---

# Submission Preflight (expecon-submission)

## When to trigger

- "Submitting tomorrow" — the last check before uploading to Editorial Manager
- Unsure which files the ExpEcon submission expects (manuscript, instructions, package)
- Confirming the title page and named manuscript suit single-anonymized review (referees see the authors)
- Verifying the no-deception and incentive statements are in the paper before it goes out

## Process facts (检索于 2026-12-27；以官网为准)

- Experimental Economics is the **official journal of the Economic Science Association (ESA)**; as of **January 2025 (Vol. 28)** it is published by **Cambridge University Press** and is **fully open access** (authors may choose any of the six Creative Commons licences) — it moved from Springer; the Springer site no longer takes submissions.
- **Editors (verified 2026-12-27):** David Huffman (Cornell), Friederike Mengel (Essex), Andreas Ortmann (UNSW), Victoria Prowse (Purdue), and Arno Riedl (Maastricht) — co-editors rather than a single EiC; **Data Editor:** Steven Tucker (Waikato). Re-verify on the Cambridge editorial-board page before naming one.
- **Submission portal:** **Editorial Manager** (editorialmanager.com/eec). Review is **single-anonymized**: referees know who the authors are, authors do not know the referees, so the manuscript is **not** anonymized. Usually at least two reviewers; accepted papers require the approval of **two editors**. The corresponding author must supply an **ORCID iD**.
- **Hard gates:** the journal only considers studies that **do not deceive participants** and in which **participants are incentivized**. These are entry conditions, not preferences.
- **Instructions at submission:** the **instructions participants received must be supplied at the time of submission** (reviewers check them for deception and comprehension). Methodology and replication papers are explicitly in scope.
- **Abstract and keywords:** abstract **150 to 250 words**, no undefined abbreviations or unspecified references; **4 to 6 keywords**. The Cambridge pages state no page or word limit for the paper and do not ask for JEL codes.
- **Title page:** title, all author names and affiliations, corresponding author's e-mail, ORCID iDs, and acknowledgments/grants (funder names in full). A section headed **"Statements and Declarations"** is required, and submissions without the relevant declarations are returned as incomplete; the page does not list the individual statements, so cover at least competing interests, funding, and ethics approval/consent.
- **Files:** LaTeX, PDF or Word, with all editable source files at every submission and revision; **appendices as a separate file** (published as supplementary material); footnotes, not endnotes; at most three levels of decimal headings; APA 7 author-year references.
- **Replication package:** requested **before acceptance** and evaluated by the Data Editor: original instructions (plus English translation), subject eligibility/selection, all programs and scripts, raw data as ASCII/text, and a readme. The **ESA Data and Replication Policy** requires publication in a trusted online repository.
- **AI use:** AI cannot be an author. Declare any AI use that generated text or images (translation included) or analysed data, with tool, version, dates and purpose — text in acknowledgments or a footnote, analysis in the methods, images in the caption. Basic spelling/language checks need no declaration.
- **Preprints** are allowed and are not prior publication.
- **Charges:** the Cambridge fees page contradicts itself on the APC: its rate table says **USD 3,655 / GBP 2,610** (member rate **USD 2,925 / GBP 2,090**), while a sentence below it says USD 3,450 (ESA non-members) and USD 2,760 (members). Budget for the table figures and confirm. It is due only after acceptance; institutional agreements, the equity initiative or a waiver cover authors without funding. The fees page mentions no submission fee.

## Preflight checklist

### The two gates (verify first)
- [ ] **No deception** anywhere in the design; the paper states this explicitly
- [ ] **Salient real incentives** for every elicited object; ECU→money conversion and realized average payment reported

### Manuscript & title page
- [ ] Title page carries author names, affiliations, corresponding e-mail, ORCID iDs and acknowledgments (review is **single-anonymized**; do not strip authorship)
- [ ] "Statements and Declarations" section present — missing declarations mean the paper is returned
- [ ] Abstract is 150-250 words, with 4-6 keywords
- [ ] Abstract states the treatment contrast and the numeric headline effect
- [ ] Design/Procedures section is reproducible from the text; names z-Tree/oTree
- [ ] Predictions are signed and treatment-indexed; primary vs. exploratory results labeled
- [ ] Effect sizes reported with CIs at the session/matching-group level (not stars only)

### Files for Editorial Manager
- [ ] Main manuscript with title page, plus all editable source files
- [ ] Appendices in a separate file
- [ ] **Participant instructions** for every treatment (required at submission)
- [ ] Data appendix / replication materials per ESA policy; experiment software (z-Tree `.ztt` / oTree app) ready
- [ ] Pre-registration / PAP link (or Stage-1 Registered Report protocol) and timestamp
- [ ] Cover letter framing the **methods contribution** and (if relevant) replication/RR status; say so there if the paper draws on a thesis (publishing-ethics page)

### Declarations
- [ ] IRB/ethics approval and consent procedure stated; explicit no-deception statement
- [ ] Funding and competing-interest disclosures; confirmation paper is not under review elsewhere
- [ ] AI use declared where required
- [ ] APC route known (institutional agreement, ESA-member rate, or waiver); any late change checked on the Cambridge fees page

## Right journal, right ESA outlet

Before you submit, choose the article type: **Original Paper, Registered Report, Special Issue Submission or Experimental Tools** (author instructions, 检索于 2026-12-28). Then confirm an Original Paper is a **full design paper**, not a short-format piece. The ESA runs **two** journals: *Experimental Economics* (the method flagship, full papers) and the **Journal of the Economic Science Association (JESA)** — its shorter-format outlet for replications, null results, software notes, comments, and minor extensions. A brief replication usually fits JESA better. A z-Tree/oTree tool paper can go to either: this journal has the Experimental Tools type, and JESA also takes software tools.

## Cover letter essentials

- One paragraph framing the **methods contribution** (the design/elicitation advance), not the topic.
- Explicit statement that the study used **no deception** and **real salient incentives**.
- Pre-registration / Registered Report status with the registry link and timestamp.
- If a replication: what is replicated, the added power, and why it belongs in the flagship rather than JESA.
- Suggested non-conflicted referees (optional; the official pages do not ask for them).

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue experimental-economics-skills   # from a clone of the AJS repository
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

- Uploading without the **participant instructions** — a structural incompleteness here
- Any deceptive procedure, or hypothetical/token "incentives" — a desk reject
- Stripping author names and acknowledgments as if review were double-blind — it is single-anonymized, and the title page must identify the authors
- Stars-only significance with no effect sizes/CIs at the group unit
- Treating the open-access APC as a submission-time fee — it applies only after acceptance, and waivers exist
- Sending a short replication note to the flagship instead of JESA, or a tool paper under the wrong article type

## The privacy pass (protect subjects, not authorship)

Referees see your names, so there is no author-blinding step. What still needs a final scrub is participant data:

- Remove subject identifiers and payment records from raw data, codebooks and screenshots.
- State the IRB/ethics approval and consent procedure openly; no need to mask the university.
- Link the pre-registration, repository and software directly — a link tied to your name is fine here.
- Remove leftover "Track Changes" and comments, which reviewers would otherwise read.
- Cite your own earlier work normally, in the first person where that is clearer.

If the paper is later redirected to a double-anonymized journal, a separate author-blinding pass is needed then.

## Output format

```text
【Journal】Experimental Economics (ESA flagship; Cambridge UP, OA, 检索于 2026-12-27)
【Skill】expecon-submission
【Gates】no deception? salient incentives? both stated in paper? [Y/N]
【Title page】authors/ORCID + Statements and Declarations present (single-anonymized review)? [Y/N]
【Abstract】150-250 words + 4-6 keywords? [Y/N]
【Instructions】all treatments attached at submission? [Y/N]
【Package】data appendix + z-Tree/oTree + PAP/RR link ready? [Y/N]
【Declarations】IRB / disclosures / AI use / APC route checked (待核实 where unverified)
【Next step】submit via Editorial Manager (editorialmanager.com/eec) → expecon-rebuttal after decision
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
