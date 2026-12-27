---
name: demog-submission
description: Use when running the final pre-submission preflight for Demography (PAA / Duke University Press) via ScholarOne Manuscripts — article-type selection, double-blind preparation, word/abstract/highlights/keywords limits, house-style formatting, the $50 submission fee, and the open-access (Subscribe to Open) model. Final checks; it does not draft content.
---

# Submission Preflight (demog-submission)

The last check before pressing submit on **ScholarOne Manuscripts** (Demography moved off Editorial
Manager in 2024). Demography is **double-blind**, so the most common avoidable failure is a manuscript
with self-identifying references. Verify volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects
- Confirming the chosen type's limits are met and the manuscript avoids self-identifying references

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** Population Association of America (PAA) / Duke University Press.
- **Portal:** **ScholarOne Manuscripts**, https://mc04.manuscriptcentral.com/dup-dem (since May 31, 2024).
  You will also complete a **Pre-Submission Author Attestation Form** and a **Relevance to Demography
  Statement** (seen by the editors only).
- **Review model:** **double-blind** — avoid self-identifying references; do not name yourself as author.
- **Article types:** Research Article (<= 8,000 words main text), Research Note (<= 4,000), Commentary
  (<= 2,000). Main-text counts exclude abstract, keywords, footnotes, acknowledgments.
- **Front matter:** abstract **<= 200 words**; **up to 5 keywords/phrases**; **3-5 highlights** (each a
  complete sentence **<= 85 characters** incl. spaces).
- **Element order:** Title; Highlights; Abstract; Keywords; Main text; References; Tables and Figures.
- **Research Notes** must carry "Research Note" in the title and say so in the abstract.
- **Exhibits:** Articles **<= 8 tables + figures combined** (recommend **<= 75 references**); Notes and
  Commentaries **<= 4** (recommend **<= 15 references**); loosely **APA** reference style; Merriam-Webster spelling.
- **Online appendix:** up to **15** additional tables/figures and **2,500** words of supplemental text.
  The official pages differ on the file: Editorial Policy says a separate PDF, Preparing Manuscripts says to
  insert appendices at the end of the manuscript for review. Follow the ScholarOne prompt or ask the office.
- **Access model:** **Subscribe to Open (S2O)** — a volume opens only if its threshold is met by March 31
  (2021-2023 and 2026 are open; 2027 undecided); articles whose corresponding author is at a subscribing
  institution are guaranteed open. **Not** an APC journal.
- **Fees:** **$50 submission fee**, nonrefundable, paid at submission (**sole student authors are
  exempt**); **$1,000 editorial-management fee** at acceptance (waived for authors without institutional
  or grant support, requested after acceptance; **not** an open-access charge).
- **Preprints:** allowed. Tell the Editorial Office in the submission letter, do not post an updated
  version while the paper is under review, and link the preprint to the published version.
- **AI use:** any AI-assisted analysis, coding, writing or copyediting must be disclosed in **both** the
  submission cover letter and the Acknowledgments, with tool, version, prompts and role described in the
  Methods section. AI-generated images need prior editor approval.

## Preflight checklist

### Type & length
- [ ] Article type chosen and its main-text word cap met (Article <= 8,000 / Note <= 4,000 / Commentary <= 2,000)
- [ ] Abstract **<= 200 words**; **3-5 highlights** each <= 85 chars; **<= 5 keywords**
- [ ] Tables + figures within the limit (8 Article / 4 Note or Commentary); references within recommendation
- [ ] Research Note: "Research Note" in the title and identified as such in the abstract

### Anonymity (double-blind)
- [ ] No author names, affiliations, or acknowledgments that name people or grants in the manuscript (an AI-use
      disclosure must still appear in the Acknowledgments)
- [ ] No self-identifying references ("as we showed in…"); self-citations neutralized
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate (non-anonymous) title page prepared if required by ScholarOne

### Format & metadata
- [ ] Loosely **APA** house style; consistent author-date citations; Merriam-Webster spelling
- [ ] Figures/tables self-contained and accessible, with **alt text** for every figure (see `demog-tables-figures`)

### Compliance & files
- [ ] Ethics / human-subjects compliance and disclosures complete
- [ ] **Data availability statement** drafted; materials staged for a FAIR repository at acceptance
      (see `demog-data-and-reproducibility`)
- [ ] Pre-Submission Author Attestation Form and Relevance to Demography Statement ready
- [ ] AI use (if any) disclosed in the cover letter **and** Acknowledgments, and detailed in Methods
- [ ] Preprint (if any) flagged in the submission letter
- [ ] **$50 submission fee** ready (sole student authors are exempt)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue demog-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks double-blind)
- Abstract over 200 words; highlights over 85 characters; more than 5 keywords
- Sending a long paper to the Research Note track, or exceeding the table/figure limit
- Reusing an old **Editorial Manager** link instead of ScholarOne
- Describing the $1,000 fee as an open-access APC (it is not)

## Compliance pre-screen: what the desk checks first (by article type)

Demography — the Population Association of America flagship at Duke University Press — runs a
compliance pre-review before suitability. A failure here can bounce the manuscript before any reviewer
sees it. Map your type to its caps (confirm current numbers against the journal's submission guidelines):

| Item | Research Article | Research Note | Commentary |
|------|------------------|---------------|------------|
| Main-text words | <= 8,000 | <= 4,000 | <= 2,000 |
| Tables + figures (combined) | <= 8 | <= 4 | <= 4 |
| References (recommended) | <= 75 | <= 15 | <= 15 |
| Abstract / highlights / keywords | <= 200 words / 3-5 (<= 85 chars) / <= 5 | same | same |
| Double-blind | required | required | required |

## Referee/editor pushback at the desk and the submission-side fix

- *"Self-identifying references compromise the double-blind."* -> Neutralize self-citations ("prior work
  [Author] showed" not "as we showed"), strip document-property metadata, and split off a non-anonymous title page.
- *"This Note exceeds the Note caps."* -> Either trim to <= 4,000 words and <= 4 exhibits or move it to the
  Research Article track; do not submit an over-length Note hoping for leniency.
- *"The data availability statement is missing."* (raised after acceptance, when it is collected) -> Stage the
  statement and FAIR-repository deposit now (see `demog-data-and-reproducibility`).
- *"Was this submitted through the right portal?"* -> Use ScholarOne Manuscripts; new submissions
  have not gone through Editorial Manager since May 31, 2024.

## Output format

```
【Type】Article / Note / Commentary (main-text cap met? Y/N)
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Abstract / highlights / keywords】<= 200 words / 3-5 (<= 85 chars) / <= 5? [Y/N]
【Exhibits + references】within limits? [Y/N]
【House style】loosely APA + Merriam-Webster? [Y/N]
【Data statement】drafted + repo staged? [Y/N]
【Fees】$50 submission ready (or sole-student exemption)? [Y/N]
【AI use + preprint】disclosed in cover letter where applicable? [Y/N/NA]
【Next】await decision -> demog-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, FAIR repositories
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Demography URLs behind every fact in this pack
