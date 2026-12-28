---
name: newms-submission
description: Use for the final preflight before submitting a New Media & Society (NM&S) manuscript via Sage Track — word limit, abstract, keywords, mandatory cover letter with AI disclosure, masking, SAGE Harvard referencing, ethics statement, and ORCID. Runs the checklist; it does not draft content.
---

# Submission Preflight (newms-submission)

The last gate before upload. NM&S submits through **Sage Track** at
`mc.manuscriptcentral.com/nms`. This skill is a mechanical preflight: format, length, masking, and the
ethics/data statements that an anonymous, ethics-attentive interdisciplinary journal expects. **Verify
every upload-field prompt on the live SAGE author-instructions page** because details can change.
**Crystal Abidin** (Curtin University) and **Christian Katzenbach** (University of Bremen) are the
co-Editors-in-Chief since July 2026, succeeding Steve Jones. Re-verified 2026-12-27; confirm the current masthead on the SAGE editorial-board page before submitting.

## When to trigger

- The manuscript is written and analyses are final; you are about to upload
- Doing a final masking, length, and policy compliance sweep
- Assembling the file set Sage Track will ask for

## Hard preflight checklist

- [ ] **Original research article** — review articles, book reviews, and special-issue proposals are not
      accepted.
- [ ] **Cover letter (mandatory)** — fit with the journal's aims, the paper's novelty, a transparent
      **AI-use disclosure for all stages** (ideation; data identification, collection, management;
      analysis; writing), and the all-in word count.
- [ ] **Word limit 8,000** — *all text including notes, references, tables, and charts*. Submissions
      more than a few hundred words over the target are not considered. Report your count.
- [ ] **Abstract 150 words**, unstructured, stating purpose, approach, and findings.
- [ ] **Keywords — 4 to 10**, after the abstract.
- [ ] **Masked for anonymous review** — no author names, affiliations, acknowledgments, or
      self-identifying phrasing in the manuscript; provide a separate title page. You may self-cite
      without naming yourself. (Confirm current masking format on the live page.)
- [ ] **SAGE Harvard referencing** — author-date in text, alphabetical reference list; consistent.
- [ ] **Title page declarations** — acknowledgments, author contributions, conflicting interest, funding,
      ethics approval and consent, data availability; keep every heading and write "Not applicable" where so.
      Disclose material AI use here and in the manuscript too, besides the cover letter (Sage AI policy).
- [ ] **Research-ethics statement** — IRB/ethics approval, consent, anonymization, and (if used) scraping
      method/ToS handled per `newms-transparency-and-data`.
- [ ] **Data-availability statement** — what is/ isn't shared and why, consistent with consent/ToS.
- [ ] **ORCID ID** for the submitting author; coauthors should link ORCID IDs before acceptance.
- [ ] **Exhibits anonymized** — screenshots redacted, quotes reverse-search-resistant.
- [ ] **Figures/tables** legible, self-contained, and counted toward the word target.

## File set (typical Sage Track; confirm at upload)

| File | Contents |
|------|----------|
| Anonymized manuscript | masked, with abstract, keywords, body, references, tables/figures |
| Title page (separate) | authors, affiliations, corresponding-author contact, acknowledgments, author contributions, funding, conflicts, ethics/consent, data availability |
| Figures (if separate) | high-resolution, captioned |
| Supplementary (if any) | clearly limited; not a dumping ground to evade the word target |
| Cover letter (**mandatory**) | short: fit and novelty, AI-use disclosure, all-in word count |

## Volatile specifics to verify

Confirm Sage Track upload fields, the optional open-access fee (USD 4,170 / GBP 3,058 in 2026, excluding tax), and the current masthead on the
live SAGE pages. See [`../../resources/official-source-map.md`](../../resources/official-source-map.md)
for the 2026-12-27 official-source baseline.

## Worked micro-example (illustrative)

```
Preflight on a digital-ethnography paper:
- Count: 8,240 words incl. refs/tables → over target; cut a redundant quote table + trim lit review.
- Masking: removed "in our prior fieldwork (Author 2023)" → "in prior fieldwork (Author 2023)".
- Ethics statement: IRB ref + paraphrased-quotes note added; ToS for scraped posts disclosed.
- Data statement: "Coding scheme + code available; identifiable data withheld per consent and platform ToS."
- Result: within target, masked, ethics + data statements present → ready for Sage Track.
```

## Calibration anchors

- **The word target is all-inclusive and firm.** References and tables count; being a few hundred over
  can mean no review.
- **Mask before you upload.** One self-identifying phrase can compromise anonymous review.
- **Ethics + data statements are not optional polish** at an online-data journal — write them deliberately.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue new-media-and-society-skills   # from a clone of the AJS repository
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

- Submitting over the word target because "tables shouldn't count" (they do)
- An unmasked manuscript or a forgotten self-identifying acknowledgment
- Mixed or non-SAGE-Harvard references
- No research-ethics or data-availability statement on a platform-data study
- Trusting remembered limits instead of the live page (the rules changed in 2026)

## Output format

```
【Length】words incl. notes/refs/tables vs. 8,000 target [count]
【Article type】original research? [Y/N]
【Cover letter】fit + AI-use disclosure + word count? [Y/N]
【Abstract / keywords】150 words / 4–10 keywords? [Y/N]
【Masked】no identifying info; separate title page? [Y/N]
【Referencing】SAGE Harvard, consistent? [Y/N]
【Ethics + data statements】present and accurate? [Y/N]
【Live check】Sage Track fields, OA choices, and masthead checked? [Y/N]
【Next】newms-rebuttal (after a decision)
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — the copy-paste submission preflight checklist
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — portal, limits, masking, referencing facts
