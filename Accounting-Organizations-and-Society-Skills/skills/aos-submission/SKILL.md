---
name: aos-submission
description: Use when running the final pre-submission preflight for an Accounting, Organizations and Society (AOS) manuscript — Editorial Manager files (anonymized manuscript, separate title page, declarations), Elsevier policies (competing interests, AI, ethics), and open-access decisions. Checks readiness to submit; it does not handle the post-decision response (aos-rebuttal).
---

# Pre-Submission Preflight (aos-submission)

## When to trigger

- "We're submitting this week" — the last pass before Editorial Manager
- Unsure which files AOS's portal expects or how anonymization is enforced
- Deciding on the open-access option and its cost
- Declarations (competing interests, funding, AI, ethics) still unassembled

> Volatile facts below were re-verified on **2026-12-27** (live ScienceDirect pages refuse automated reads; the Guide was read through search renderings and the home page through an Internet Archive snapshot of 2026-10-17 — see the source map). Portals, editors, and policies change — re-open the current Guide for Authors (sciencedirect.com/journal/accounting-organizations-and-society/publish/guide-for-authors) before uploading.

## Verified AOS specs (re-check current values)

- **Publisher / identity:** Elsevier; ISSN 0361-3682; founded by Anthony Hopwood (launched 1976).
- **Submission portal:** Editorial Manager at **editorialmanager.com/AOS** — fully online; the system builds the review PDF from your uploaded source files.
- **Review model:** **double-anonymized** — the manuscript file must contain no author-identifying information; identity lives on the separate title page.
- **Editors-in-Chief (home-page snapshot of 2026-10-17):** Andrea Mennicken (King's College London), Martin Messner (Innsbruck), Hun-Tong Tan (NTU) — confirm the masthead on the journal homepage before writing any editor-specific cover letter.
- **Length:** no fixed word cap published in the Guide for Authors as of the check date; long interpretive papers are normal. Re-check on the official site rather than assuming.
- **Abstract / keywords:** concise, factual, stand-alone abstract that **does not exceed 250 words**; **1 to 7** English keywords. Highlights are encouraged: a separate file with 3 to 5 bullets, max 85 characters each including spaces.
- **Fees:** the Guide text states no submission fee (do not infer this from "Elsevier journals" in general — other Elsevier accounting journals do charge one; confirm in Editorial Manager). Publishing is free under the subscription route. **Open access is optional (hybrid)**: the home page lists an APC of USD 3,460 excluding taxes (snapshot of 2026-10-17), with actual charges depending on author circumstances — confirm before electing gold OA.
- **Special calls:** the journal runs conference and special-issue tracks in Editorial Manager (e.g., the 50th-anniversary conference used a dedicated "Conference submission" article type) — select the correct article type deliberately.

## Editorial Manager file set

- [ ] **Anonymized manuscript** — no names, affiliations, acknowledgments, or self-identifying citations; file name and document metadata scrubbed
- [ ] **Separate title page** — title, all authors and affiliations, corresponding-author contact, acknowledgments, funding sources
- [ ] **Declaration of competing interests** (Elsevier declaration tool / statement) — completed even if "none"
- [ ] **Tables and figures** per current artwork instructions (editable tables; figure files at required resolution)
- [ ] **Highlights** (encouraged, not required) — separate editable file with "highlights" in its name, 3–5 bullets of at most 85 characters
- [ ] Optional but wise: cover letter stating fit with AOS's interdisciplinary mission in two or three sentences
- [ ] Supplementary material (instruments, appendices, online-only exhibits) as separate files

## Policy declarations (Elsevier-wide, enforced at AOS)

- [ ] **Ethics:** human-participant work (interviews, experiments, surveys) reports institutional approval and informed consent in the manuscript; documentation retained for editor request
- [ ] **Generative AI:** if AI tools were used in preparing the manuscript, add the section "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process" before the reference list at first submission; basic grammar/spelling/reference tools are exempt; AI is never an author
- [ ] **Originality:** not under review elsewhere; overlapping working papers/conference versions disclosed in the cover letter
- [ ] **Authorship:** all authors approved the submission; CRediT-style contribution info ready if requested
- [ ] **Data:** the Guide requires authors to deposit, cite and link the research data or, if that is not possible, to make a statement explaining why they cannot be shared — what can and cannot be shared (field data usually restricted by consent/anonymity — say so plainly rather than silently omitting)

## Final coherence pass

- [ ] Abstract, introduction, and discussion state the same conceptual claim in the same vocabulary
- [ ] Site pseudonyms and condition labels consistent across text, exhibits, and supplements
- [ ] References complete, with in-text citations in APA (7th ed.) style
- [ ] Article type, keywords, and suggested/opposed reviewers (if used) entered thoughtfully in EM

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue aos-skills   # from a clone of the AJS repository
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

- Uploading a manuscript whose acknowledgments, metadata, or "our prior fieldwork at this site" phrasing defeats double-anonymization.
- Electing open access without confirming the APC — the list price is journal-specific and the amount charged depends on author circumstances.
- Submitting under the default article type when a special-issue or conference track was intended.
- Treating the ethics statement as boilerplate when the fieldwork's consent terms restrict what the paper may quote.

## Output format

```
【Portal & type】editorialmanager.com/AOS; article type chosen ...
【Anonymization】manuscript, files, metadata clean? title page separate?
【Declarations】competing interests / funding / AI / ethics / data statement ...
【OA decision】subscription vs gold OA; APC confirmed if OA ...
【Coherence】claim, labels, references consistent ...
【Next step】await decision → aos-review-process; on R&R → aos-rebuttal
```

## Resources

- [`templates/checklist.md`](templates/checklist.md) — the full itemized preflight
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — AOS-style skeletons (field study & experiment)
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs behind every verified fact (checked 2026-12-27)
