---
name: jpart-submission
description: Use when running the final pre-submission preflight for the Journal of Public Administration Research and Theory (JPART) via Editorial Express — word/format limits, double-blind anonymization, OUP author-date style, keywords, Data Availability Statement, and declarations. Final checks; it does not draft content.
---

# Submission Preflight (jpart-submission)

The last check before pressing submit on **Editorial Express**. JPART is **double-blind**, so the most
common avoidable failure is an under-anonymized manuscript; the second is forgetting that the word cap
*includes the abstract, tables, and references*. Verify volatile specifics on the official page first.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Editorial Express expects
- Confirming the word cap is met and the manuscript is properly anonymized

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** Public Management Research Association (PMRA) / Oxford University Press (OUP).
- **Editors (re-verified 2026-12-27):** **Ole Helby Petersen** and **Kim Sass Mikkelsen** (both Roskilde
  University), serving a four-year term; re-verify the masthead on the live
  Editorial Board page before relying on it.
- **Portal:** **Editorial Express** (`editorialexpress.com/jpart`). Submit one PDF containing title,
  abstract, text, references, all tables/figures, plus any appendices, and a **separate title page**.
  The site can close for breaks (closed 24–31 December 2026).
- **Review model:** **double-blind** — anonymize the manuscript; identifying info (name, funding,
  acknowledgments) goes on the **title page / cover sheet** only.
- **Title page contents:** full title; names, affiliations (with country), valid emails and **a website or
  ORCID link for each author**; word count; funding, human-subjects permission and acknowledgments if
  applicable. Submissions with missing items are placed **on hold**.
- **Length:** **no longer than 12,000 words, *including* abstract, tables, and references** (检索于
  2026-12-27；以官网为准).
- **Abstract:** state **theoretical approach, method and data, results, and implications for theory**
  (the Instructions state no word limit).
- **Keywords:** **3–5**; the first three should indicate **theory, research theme, and method**.
- **Style:** **author-date**; alphabetical reference list with **valid DOIs at submission** for every
  reference that has one (the page says "where available"). The editors check them, and AI-generated DOIs that do not resolve can mean rejection
  without resubmission. JPART-specific formatting is needed only on acceptance.
- **Alt text:** required for every figure, placed directly under its caption.
- **Data policy:** authors must, where ethically possible, **publicly release data and code** as a
  condition of publication, with a mandatory **Data Availability Statement** (see
  `jpart-transparency-and-data`). "Available upon request" is not accepted.
- **Fee:** no submission fee is stated; optional open access carries an OUP charge after acceptance (amount
  not found on an official page — 待核实).
- **AI use:** the JPART page has no disclosure rule of its own, but OUP's author policy requires
  generative-AI use to be disclosed at initial submission in **both the cover letter and the
  Acknowledgements** (tool and version, how used, how you checked it). At JPART acknowledgments sit on the
  title page. Spelling, grammar and reference formatting are exempt; AI cannot be an author.

## Preflight checklist

### Length & format
- [ ] Manuscript ≤ 12,000 words *including abstract, tables, and references*
- [ ] Abstract states theory → method/data → results → implications for theory
- [ ] 3–5 keywords; first three signal theory / research theme / method
- [ ] Author-date citations; reference list alphabetical; every available DOI included and opened to confirm it resolves
- [ ] Generative-AI use, if any, disclosed in the cover letter and in the Acknowledgements (title page)
- [ ] Alt text under every figure caption

### Anonymity (double-blind)
- [ ] No author names, affiliations, funding, or acknowledgments in the manuscript
- [ ] Self-citations phrased in the third person; no "as we showed in…"
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate **title page** with names, affiliations + country, emails, website/ORCID links, word count,
      funding, human-subjects permission, acknowledgments
- [ ] Pre-registration linked through a working, anonymized hyperlink

### Transparency & compliance
- [ ] **Data Availability Statement** drafted; data + code staged for public release
- [ ] Ethics / IRB / human-subjects compliance addressed
- [ ] Original work; not under review elsewhere
- [ ] Online supplement/appendix uploaded if used

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jpart-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, funding lines, or file metadata (breaks double-blind)
- Forgetting the word cap counts the abstract, tables, *and* references (a common overrun)
- An abstract that omits the theoretical approach or implications for theory
- Submitting without a Data Availability Statement / public data-and-code plan
- Budgeting a submission fee that is not charged (verify; the APC applies only to open access)

## Output format

```
【Length】≤ 12,000 words incl. abstract/tables/references? [Y/N]
【Anonymized】text + self-refs + file metadata clean; title page separate? [Y/N]
【Abstract】theory → method/data → results → implications for theory? [Y/N]
【Keywords】3-5, theory/theme/method first? [Y/N]
【OUP author-date + DOIs】[Y/N]
【Data Availability Statement + public package】[Y/N]
【Next】await decision → jpart-rebuttal on R&R
```

## Supplementary resources

- [`./templates/checklist.md`](templates/checklist.md) — full pre-submission self-check
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official JPART URLs behind every fact in this pack
