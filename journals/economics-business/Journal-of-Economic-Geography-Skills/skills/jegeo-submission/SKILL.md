---
name: jegeo-submission
description: Use when running the final pre-submission preflight for a Journal of Economic Geography (JEG) manuscript via OUP / ScholarOne — word and abstract limits, double-anonymous scrub, ORCID, keywords/JEL, and house style. Final checks; it does not draft content.
---

# Submission Preflight (jegeo-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ScholarOne / Manuscript Central
- Unsure which files, limits, and declarations the OUP submission expects
- Confirming the manuscript is double-anonymous-clean and within JEG's length/abstract limits
- Deciding whether the paper fits the full-article or the shorter Emerging Voices lane

## Process facts (检索于 2026-12-27；以官网为准)

- JEG is published by **Oxford University Press**; submission is through **ScholarOne / Manuscript Central** at `mc.manuscriptcentral.com/joeg` (the OUP submission system).
- **Choose a section:** **Economics** (work primarily situated within economics as a discipline) or **Geography** (work situated within economic geography). Mixed work goes where its main contribution sits. The editors' classification is final, and clearly-Economics work submitted to Geography **will be rejected**.
- **Submission fee:** the **Economics section charges USD 75**, non-refundable, whether or not the paper is sent for review or accepted; payment details are taken after the submission is completed. The text we could read states no fee for the Geography section — confirm in the portal.
- Review is **double-anonymous**: the author's identity must be removed from the manuscript, not just the title page — referees and authors are mutually anonymized.
- **Length:** standard articles are **≤8,000 words excluding references**; over-length papers may be asked to cut or to move non-essential material to an **online-only appendix**, and this can be a condition for review. The **Emerging Voices** format is **≤5,000 words** (excluding references, tables, and figures) with **at most 4 tables or figures**.
- **Abstract ≤100 words**, followed by **four keywords** and **JEL codes**.
- **ORCID iD** is required for the submitting author. **Funding sources** must be named (or stated as none) and **potential conflicts of interest** revealed at submission.
- **File format:** editable (Word or LaTeX), not PDF-only. Affiliations must include the country. At most two manuscripts per author under review at once.
- **Working papers and preprints** are allowed; a working-paper version must be posted before acceptance and not updated afterwards.
- Papers previously reviewed at AER, Econometrica, JEEA, JPE, QJE, REStud or REStat may share those decision letters and reports with the editors (optional).
- **Data/code policy** is encouragement-based and handled **after acceptance** (you are asked at acceptance whether associated data exist) — there is no pre-acceptance reproducibility archive.
- **References:** Harvard author-year in text, alphabetical list at the end; house style is required of revised and accepted manuscripts. **Alt text** is expected for figures; colour figures need 300 dpi at final size.
- **AI use:** the guidelines read state no author rule, but [OUP's policy for its journals](https://academic.oup.com/pages/for-authors/journals/preparing-and-submitting-your-manuscript/ai-principles-for-oxford-journals/policy-on-ai-use-and-disclosure-for-oxford-journals-authors) applies (read 2026-12-28): disclose generative-AI use at initial submission in the cover letter and the Acknowledgements (kept out of the anonymized file); spelling or grammar correction and reference formatting are exempt.
- **Not stated in the guidelines read:** a cover-letter requirement. **Open-access charge (optional):** the amount is 待核实 — neither the form nor the spreadsheet on OUP's [charges page](https://academic.oup.com/pages/open-research/open-access/charges-licences-and-self-archiving) could be read automatically; select the journal in the form there to see it. A Read and Publish agreement may cover it.

## Preflight checklist

### Length & structure
- [ ] Main text **≤8,000 words excluding references**; over-length material moved to an online appendix
- [ ] Main text is **self-contained** — the appendix supports, it does not carry a key claim
- [ ] Emerging Voices: ≤5,000 words excluding references, tables, figures; ≤4 tables or figures

### Abstract, keywords, classification
- [ ] **Section selected** (Economics or Geography) to match the main contribution; USD 75 fee budgeted if Economics
- [ ] **Abstract ≤100 words**, contribution-first
- [ ] **Four keywords** + **JEL codes** included
- [ ] Title conveys the spatial economic contribution

### Double-anonymous scrub
- [ ] Author names/affiliations removed from the manuscript body and headers
- [ ] Self-citations neutralized ("Author (2022)" not "In our 2022 paper on [city]")
- [ ] Acknowledgments/funding lines removed to a separate non-blinded file
- [ ] File metadata (PDF/Word author properties) scrubbed
- [ ] Maps/figures carry no identifying institutional watermarks

### House style & exhibits
- [ ] Standard errors / CIs reported, not stars alone (craft advice; no JEG rule on asterisks); SE type (Conley/clustered) stated
- [ ] Spatial-model tables report direct vs. indirect effects; W and cutoff noted
- [ ] Maps make an argument, classification scheme stated, readable in grayscale
- [ ] Tables/figures numbered consecutively, placed at the end with their position marked in the text; colour figures ≥300 dpi; alt text written

### Files & declarations
- [ ] Anonymized main file in Word or LaTeX + separate title page with authors, affiliations, ORCID
- [ ] **ORCID** for the submitting author ready
- [ ] Online appendix file prepared if over length
- [ ] Confirmed the paper is not under review elsewhere; AI not listed as an author

## The double-anonymous scrub deserves its own pass

Double-anonymous review is where economic-geography papers leak identity in ways authors miss, because the *place* is often a fingerprint. Beyond the usual name/affiliation removal:

- A single-region case study can de-anonymize the author by the study site plus their known field area — phrase self-citations and acknowledgments to avoid confirming it.
- Maps and figures sometimes carry institutional logos, GIS-license watermarks, or file-path captions exposing a username; export clean.
- PDF/Word document properties retain the author name by default — clear them.
- "Funded by [grant] to [PI]" in a footnote defeats the whole exercise; move it to the separate title page.

Treat this as a dedicated checklist pass, not a side effect of deleting the byline.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue journal-of-economic-geography-skills   # from a clone of the AJS repository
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

- Submitting with author identity still visible (defeats double-anonymous review)
- Abstract over 100 words or missing keywords/JEL
- Over-length manuscript with no online-appendix plan
- Sending a clearly-Economics paper to the Geography section to avoid the fee — it will be rejected
- Significance asterisks without standard errors, or spatial-lag tables with no direct/indirect split
- Confusing JEG's post-acceptance data policy with a pre-acceptance archive and over- or under-preparing
- Treating ScholarOne for JEG like an Elsevier portal (it is OUP/Manuscript Central)

## Output format

```text
【Length】≤8,000 words excl. refs; appendix plan if over? [Y/N]
【Abstract】≤100 words + 4 keywords + JEL? [Y/N]
【Double-anonymous】body/citations/metadata/figures scrubbed? [Y/N]
【Section】Economics (USD 75 fee) / Geography
【Exhibits】SEs shown; SE type + W/cutoff; maps argue? [Y/N]
【ORCID + files】ORCID ready; anonymized MS + separate title page? [Y/N]
【Format】full article / Emerging Voices
【Next step】submit via mc.manuscriptcentral.com/joeg → jegeo-rebuttal on decision
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official OUP URLs and volatile facts
