---
name: lang-submission
description: Use when running the final pre-submission preflight for Language (LSA) via the Cambridge University Press ScholarOne portal — double-anonymous anonymization, the section and word-limit rules (General Research Article ideally ≤12,000 and never over 18,000 words; Research Report under 9,000), the 200-word abstract, 5-7 keywords, cover letter, ethics and data-availability statements, Leipzig glossing, IPA, the Language Style Sheet, figure alt text, and open-access status. Final checks; it does not draft content.
---

# Submission Preflight (lang-submission)

The last check before you press submit on **Cambridge University Press ScholarOne** — the portal for
*Language* since **January 2026**, when the journal moved to CUP and became **fully open access from
Volume 102**. *Language* is **double-anonymous**, so the most common avoidable failures are an
under-anonymized manuscript and self-citations that unmask the author. Also verify the **section and
word limits**, the **mandatory statements**, and the **Leipzig glossing / IPA** before upload.
Verify all volatile items on the live CUP/LSA author pages immediately before submission.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which section, files, or metadata ScholarOne expects
- Confirming anonymization, word count, abstract, glossing, style, and alt text are all handled

## Process facts (checked 2026-12-27; verify volatile items on the official page)

- **Publisher / portal:** **Cambridge University Press**; submit via **ScholarOne**
  (`mc.manuscriptcentral.com/lsa-language`).
- **File for review:** an **anonymized PDF** uploaded as "Main Document", with all figures and tables
  embedded; double-spaced if not LaTeX. Do **not** upload LaTeX source or a Word file while under review —
  the journal warns they can expose your identity. Word or LaTeX source is needed only for the accepted
  version. An Overleaf template is available.
- **Access and cost:** **fully open access from Volume 102 (2026)**; APC **USD 3,655 / GBP 2,610** (LSA
  members USD 3,105 / GBP 2,220). Institutional agreements cover many authors, and any corresponding author
  without cover can request a discount or full waiver after acceptance.
- **Review model:** **double-anonymous** — remove author names, affiliations, acknowledgments, and
  identifying self-references, and strip file metadata. At least **2 external reviewers** by default. The
  journal **discourages replacing your name with "Author"**: cite your own work in the third person
  ("Coetzee (2013) argued…").
- **Submission cap:** at most **two papers in review at once**, and at least one must be co-authored.
- **Editors:** Shelome Gooden (Editor) and Michael Putnam (Co-Editor) (verify the current masthead before naming an editor
  in any submission-facing document; editorship rotates).
- **Sections & limits:**
  - **General Research Article** — up to **18,000 words** *inclusive of notes, charts, tables, and
    appendices but excluding references*; submissions **over 12,000 words** are assessed for
    appropriateness and may face more stringent review ("ideally max. 12,000").
  - **Research Report** — a smaller, targeted contribution, **under 9,000 words** (same counting rule).
  - **Language and Public Policy**, **Language Revitalization and Documentation** — same length rule as a
    General Research Article.
  - **Teaching Linguistics** — up to **10,000 words** (excluding references and appendices).
  - **Perspectives** target article — up to **10,000 words** *including references and appendices*;
    contact the Editor first. **Commentary / Rejoinder** — up to **5,000 words**.
  - **By invitation only:** **Review Article** (≤5,000 words excluding references) and **Book Review**
    (2,000–4,000 words); unsolicited book reviews are not accepted, and Review Article ideas go to the
    Editor first.
- **Abstract:** required, **maximum 200 words**. **Keywords:** **5–7**.
- **Cover letter:** required; briefly make the case for the paper and its relevance to *Language*.
- **Statements:** a **data availability statement** is required in every submitted manuscript (back matter,
  before the References). An **ethics statement** (50–80 words) is mandatory and should name the committee,
  approval number, and consent type at submission, or say "Ethical approval was not required." A
  **competing-interest declaration** covering every author goes on the **title page** ("Competing interests:
  The author(s) declare none" if none), not in the anonymized PDF. Funding is disclosed where relevant. Do not let a funding line or acknowledgments break anonymity.
- **AI use:** declare AI-generated text (acknowledgments or a footnote), AI data work (methods), and
  AI-made figures (caption), with tool, version, dates, and use. Basic spelling or language checking is
  exempt.
- **ORCID:** required for the corresponding author. **Preprints:** allowed anywhere, at any time.
- **House style:** **not required for review**; accepted papers must follow the LSA journals style sheet
  (author-date, full first names), not APA or Chicago.
- **Examples:** numbered; **Leipzig interlinear glossing**; **IPA** in a Unicode font.
- **Figures:** provide **alt text / descriptive captions**; vector where possible.
- **Data:** sharing data and code is encouraged, not mandated; explain any restriction in the statement (see
  `lang-data-and-transparency`).

## Preflight checklist

### Section & length
- [ ] Correct section selected (General Research Article / Research Report / specialized section / Perspectives / Commentary)
- [ ] Within the section's word limit; General Research Article word count computed on the inclusive rule
- [ ] Over 12,000 words only if the length is genuinely earned

### Anonymity (double-anonymous)
- [ ] No author names, affiliations, or acknowledgments in the manuscript
- [ ] Self-citations in the third person under your real name (the journal discourages "Author 2020")
- [ ] Identifying **file metadata stripped**; anonymized PDF only, cover letter also in PDF

### Content & format
- [ ] Abstract ≤ 200 words, states question + data + finding; 5–7 keywords; cover letter ready
- [ ] Complete, consistent references (the LSA style sheet becomes binding at acceptance)
- [ ] Numbered examples, aligned Leipzig glosses, abbreviations listed, correct IPA
- [ ] Figure alt text / descriptive captions
- [ ] Data-availability statement before the References; ethics statement included
- [ ] Competing-interest declaration on the title page, kept out of the anonymized PDF
- [ ] Not under review elsewhere (concurrent submission violates publishing ethics)

## Avoidable-failure triage (what bounces a submission, and the fix)

| Failure at submission | Fix before upload |
|-----------------------|-------------------|
| Author identity leaks (names, acknowledgments, metadata, unmasking self-cites) | anonymize text + strip metadata + neutralize self-references |
| Over the word limit / unearned length past 12,000 | cut to the section cap; earn every page |
| Missing data-availability or ethics statement | add both; neither is optional |
| Misaligned glosses / faked IPA | fix Leipzig alignment; use a Unicode IPA font |
| Descriptive data dump, no theoretical stakes | frame the general claim (route to `lang-theory-building`) |

## Calibration (Language-specific posture, hedged)

Reflects *Language*'s house and culture, not universal rules; confirm on the live pages. The most
common avoidable failure is an under-anonymized file under double-anonymous review; the second is a word
count that misreads the **inclusive** General Research Article rule (notes and tables count; references
do not). Illustrative: a 12,800-word General Research Article catches three triage issues at preflight —
an acknowledgments footnote naming a grant and a collaborator, no ethics or data-availability statement,
and a 260-word abstract — and after fixes the file is anonymous, complete, and within a defensible length.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue lang-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks double-anonymous)
- Miscomputing the inclusive word limit or pushing past 12,000 without earning it
- Uploading a .docx or .tex file for review instead of an anonymized PDF
- Submitting a descriptive data dump with no theoretical claim (a desk return)
- Submitting while the paper is under review at another journal

## Output format

```
【Section】General Research Article / Research Report / specialized section / Perspectives / Commentary
【Length】within cap on the inclusive rule; earned past 12,000? [Y/N]
【Anonymized】text + self-cites + metadata clean? [Y/N]
【Abstract】present, within limit, states question/data/finding? [Y/N]
【Keywords / cover letter / ORCID】5–7 keywords, letter, corresponding-author ORCID? [Y/N]
【Glossing/IPA/alt text】examples, transcription, figures conform? [Y/N]
【Statements】data availability + ethics in the manuscript; competing interests on the title page? [Y/N]
【Next】lang-review-process → lang-rebuttal on R&R
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — printable preflight checklist
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — Language-conformant manuscript skeleton
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — CUP/LSA submission, style, and open-access sources
