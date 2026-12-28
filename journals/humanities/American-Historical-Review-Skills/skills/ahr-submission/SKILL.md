---
name: ahr-submission
description: Use when running the final pre-submission preflight for The American Historical Review (AHR) via ScholarOne — masked-author preparation, the 8,000-word limit, the 5,000-word footnote cap, Chicago notes, manuscript formatting, image alt-text and permissions, and the exclusivity declaration. Final checks; it does not draft content.
---

# Submission Preflight (ahr-submission)

The last check before uploading to **ScholarOne / Manuscript Central** (`mc.manuscriptcentral.com/ahrev`).
The AHR is **anonymous (double-blind)**, so the most common avoidable failure is an under-masked
manuscript. Verify volatile specifics on the official page before relying on them.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata ScholarOne expects
- Confirming length, notes, masking, and image requirements are met

## Process facts (verify volatile items on the official page)

- **Owner / publisher:** American Historical Association (AHA) / Oxford University Press.
- **Portal:** **ScholarOne / Manuscript Central** (`mc.manuscriptcentral.com/ahrev`); submit a
  **Microsoft Word** document — **email submissions are not accepted**.
- **Review model:** **double-blind / anonymous** — mask the author's identity throughout. Roughly
  **a quarter** of submissions are sent out for full review; **every article published in the AHR has
  been reviewed by at least six scholars**.
- **Decision timeline:** a decision is targeted within about **six to eight months**.
- **Acceptance:** the *AHR* publishes roughly **8–10% of the ~360 manuscripts** it receives per year —
  a reach for any author; lead with a first-order question, not an incremental one.
- **Length:** **no more than 8,000 words** of text, **not counting notes, tables, and charts**. The AHA
  submission page says manuscripts over this count **are returned to the author**. (The OUP page still
  says "ideally"; plan for the stricter wording.)
- **Notes:** **footnotes no more than 5,000 words**, with **2:1** text-to-notes as the guideline for a
  first submission because notes grow in revision. The OUP page describes published articles as carrying
  4,500–5,500 words of notes; do not submit at that size. **Chicago Manual of Style, 18th edition**;
  footnotes or endnotes accepted; **no in-text parenthetical** (see `ahr-citation-and-style`).
- **Images:** **maximum 8 images/graphs/figures** per article; **alt-text** under each figure caption,
  preceded by "Alt text:"; **author clears reproduction permissions** (permissions and 300-DPI files are
  required once accepted, not at submission).
- **Formatting:** **8½ × 11, Times New Roman 12 pt, double-spaced, 1-inch margins; notes Times New Roman
  10 pt single-spaced.** **No headings or subheadings** — mark section breaks with `#`. The submission
  page asks for **numbered pages**; the 2027 style guide says not to put page numbers in the header or
  footer. The two conflict, so ask ahrsubmissions@historians.org if unsure.
- **Abstract:** neither the AHA nor the OUP author pages ask for one (read 2026-12-27); follow the
  ScholarOne prompts if they do.
- **AI use:** the AHR follows OUP's policy: disclose generative-AI use in the **acknowledgements** (tool,
  version, how it was used, your role in directing or checking it). OUP also asks for disclosure in the
  **cover letter**. Keep the acknowledgement wording free of identifying details while the paper is masked.
- **Fees:** **no submission fee is stated and the standard license has no charge**. Open access is
  optional, under **CC BY-NC-ND**, with an APC (or an OUP Read and Publish agreement); the amount is
  handled by OUP and was not readable. 50% discount on up to 10 print copies.
- **Exclusivity:** not under consideration, published, in press, or under contract elsewhere.

## Preflight checklist

### Length & notes
- [ ] Text ≤ 8,000 words (notes/tables/charts excluded); over-length manuscripts are returned
- [ ] Footnotes ≤ 5,000 words; Chicago notes; no in-text parenthetical; ~2:1 text-to-notes
- [ ] Archival citations specify collection, box/folder, archive

### Anonymity (double-blind)
- [ ] No author name, affiliation, acknowledgments in the manuscript
- [ ] No self-revealing phrasing ("in my earlier book…"); self-citations neutralized
- [ ] Identifying **file metadata stripped** (document properties, comments)

### Format & files
- [ ] Word document; 8½ × 11; Times New Roman 12 pt; double-spaced; numbered pages
- [ ] No headings or subheadings; section breaks marked `#`
- [ ] ≤ 8 images/graphs/figures, alt-text under each caption; permissions plan in place
- [ ] Any generative-AI use disclosed in the acknowledgements and cover letter
- [ ] Separate (non-anonymous) title/contact info as ScholarOne requires

### Compliance
- [ ] Original work; exclusivity declaration true (not under consideration elsewhere)
- [ ] Reproduction rights for all images identified and obtainable

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue ahr-skills   # from a clone of the AJS repository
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

- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks anonymity)
- A works-cited list or in-text citations (the AHR uses Chicago notes only)
- Submitting by email or to the wrong portal
- Concurrent submission elsewhere
- Leaving image permissions and alt-text to the editorial stage

## Output format

```
【Length】text ≤ 8,000 words (notes excluded)? footnotes ≤ 5,000? [Y/N]
【Notes】Chicago, no bibliography, no in-text parenthetical? [Y/N]
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【Format】Word / 8.5x11 / TNR 12 / double-spaced / numbered? [Y/N]
【Images】≤ 8, alt-text + permissions plan? [Y/N]
【Exclusivity】declaration true? [Y/N]
【Next】await decision → ahr-revision-and-response on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — manuscript prep, masking, and image tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — portal, format, length, notes, fees, exclusivity
