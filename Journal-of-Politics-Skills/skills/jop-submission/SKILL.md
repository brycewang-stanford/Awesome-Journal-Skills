---
name: jop-submission
description: Use when running the final pre-submission preflight for The Journal of Politics (JOP) via Editorial Manager — category selection, double-blind preparation, the page budget (Research Article <= 35 / Short Article <= 14, double-spaced 12-point), the Online Appendix <= 25 pages, abstract and keywords, and JOP Style Guide formatting. Final checks; it does not draft content.
---

# Submission Preflight (jop-submission)

The last check before pressing submit on **Editorial Manager** (`editorialmanager.com/jop`). Two JOP
failure modes dominate: an **over-the-page-budget** manuscript (JOP counts **pages, not words**) and an
**under-anonymized** file (JOP is **double-blind**). Verify volatile specifics on the official page first.

## When to trigger

- "Submitting tomorrow" — last pass before upload
- Unsure which files/metadata Editorial Manager expects
- Confirming the category's page limit is met and the manuscript is properly anonymized

## Process facts (refreshed 2026-12-27; live-check volatile items on the official page)

- **Owner / publisher:** Southern Political Science Association (SPSA) / University of Chicago Press.
- **Portal:** **Editorial Manager** (`editorialmanager.com/jop`).
- **Hiatus windows:** JOP periodically closes to new submissions. The Instructions page read 2026-12-27
  lists **December 16 to January 11** (no year given); resubmissions of revised manuscripts are still accepted.
- **Review model:** **double-blind** — upload an anonymous version; provide a separate title page.
- **Categories & length:** **Research Article ≤ 35 pages**, **Short Article ≤ 14 pages**, each
  **double-spaced, 12-pt, one-inch margins**, **including** text, footnotes, references, and tables/figures.
  Official pages disagree on Short Articles: the Instructions and Short Article pages say **14**, while the
  Style Guide, reviewer, and conditional-accept pages still say 10 — confirm with the editorial office if
  you are between the two. Treat 35 as a real limit: the Style Guide says initial submissions "may not
  exceed" it, although the July 2025 archived Instructions called page limits guidance until acceptance and
  said excessive overruns are returned.
  **Registered Reports** are a third, permanent submission type with their own guidelines page.
- **Online Appendix:** separate file, **≤ 25 pages**, **excluded** from the 35-page limit.
- **Abstract:** **≤ 150 words** (question + approach + findings; no citations); **4–5 keywords**.
- **Style:** **The JOP Style Guide** (house author-date).
- **Fee:** the Instructions mention no submission fee; green self-archiving is free (12-month embargo).
  Gold OA is optional, meant mainly for authors whose funder mandates it: **USD 2,500**, CC BY-NC, requested
  at submission and no later than acceptance; a CC BY licence costs extra.
- **AI writing is barred:** JOP prohibits using AI tools "to perform core authorial functions such as writing
  or rewriting text and generating arguments". Disclosure does not make such use acceptable.
- **AI disclosure (mandatory):** disclose **any** AI tool used on any element of the manuscript or the
  research behind it — compiling references, copyediting, code, statistics, tables, and figures included —
  naming the exact version(s) and date(s). Put it at the bottom of the **title and abstract page** and in
  the **"Additional Information"** field of the submission questionnaire. AI may only do what a research
  assistant would, cannot be an author, and undisclosed generative-AI use can mean rejection at any stage.
- **Preprints:** the Instructions are silent; the press's general policy allows noncommercial preprint servers but
  urges caution under blind review. Tell the editor about any posting.
- **Human participants:** state that the study complied with relevant law and was approved or deemed exempt
  by the ethics committee (or followed the Declaration of Helsinki where none exists).
- **Preregistration:** encouraged for original experiments. Put the link in the letter to the editor, say in
  the first footnote that the study was preregistered **without** the identifying link, and add the
  anonymized plan to the appendix (July 2025 archived Instructions).

## Preflight checklist

### Category & length (pages, not words)
- [ ] Category chosen and its **page limit** met (Research ≤ 35 / Short ≤ 14)
- [ ] Manuscript **double-spaced, 12-pt, one-inch margins** — measured at the real page count
- [ ] Footnotes, references, and exhibits counted toward the limit
- [ ] Online Appendix is a separate file and **≤ 25 pages**
- [ ] Abstract ≤ 150 words (no citations); **4–5 keywords** listed

### Anonymity (double-blind)
- [ ] No author names, affiliations, acknowledgments, or grant/funding statements in the manuscript
- [ ] No first-person self-references ("as we showed in…"); self-citations in third person
- [ ] Identifying **file metadata stripped** (document properties, comments)
- [ ] Separate (non-anonymous) title/abstract page prepared as a distinct file

### Format & compliance
- [ ] JOP Style Guide formatting; consistent author-date citations
- [ ] Figures/tables self-contained and code-generated (see `jop-tables-figures`)
- [ ] Ethics / IRB / human-subjects statement included where the work involves human participants
- [ ] No AI-written or AI-rewritten text, and no AI-generated arguments
- [ ] **AI-use disclosure** on the title and abstract page **and** in the questionnaire, with versions and dates
- [ ] Not inside a JOP hiatus window; restricted data flagged to the editor in the cover letter
- [ ] Replication package staged for the JOP Dataverse, ready for the analyst at conditional acceptance
      (see `jop-replication-and-data-policy`)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jop-skills   # from a clone of the AJS repository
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

- Editing to a word count and submitting an over-the-page-budget manuscript
- Leaving author identifiers in the text, acknowledgments, or file metadata (breaks anonymity)
- Online Appendix over 25 pages, or smuggling main-text content into it to dodge the 35-page cap
- Sending a long paper to the Short Article category
- Budgeting for an upload-stage charge without checking the live Editorial Manager/UChicago screen

## Desk-reject triggers at the upload gate

These are the avoidable failures that bounce a JOP submission before review. The page-budget and
anonymity screens are mechanical, so clearing them is non-negotiable; the editorial fit screen is handled
in `jop-review-process`.

| Trigger | Why it bounces | The fix before you upload |
|---------|----------------|---------------------------|
| Measured at a word count, not pages | JOP counts double-spaced 12-pt pages incl. notes/refs/exhibits | Re-measure the formatted PDF; cut to the appendix |
| Shrunk spacing/exhibits to "save pages" | Violates the format spec | Double-space text, notes, and references (tables and figures may be single-spaced), then cut content |
| Author name in a footnote or PDF metadata | Breaks double-blind | Strip metadata; scrub acknowledgments and self-refs |
| Long paper into the Short Article category | Mismatched scope and length | Confirm category against the measured page count |

## Worked micro-example (illustrative)

A hypothetical comparative-politics paper measures 9,800 words and clears the 10,000-word AJPS ceiling, so the
author assumes it is short enough. Formatted to JOP's spec — double-spaced, 12-pt, with the reference list
and four exhibits counted — it lands at 39 pages (illustrative), four over the Research Article cap. The
fix is not deleting analysis: two regression-grid tables and a balance table move to the appendix, the
bibliography is trimmed, and footnotes fold into the text, bringing it to 34 pages (illustrative).

## Editor pushback patterns and the venue fix

- *"Over the page budget."* Never shrink font or spacing; move robustness and derivations to the appendix
  and trim the bibliography to works you engage.
- *"Anonymity is compromised."* The most common leak is PDF document properties, not the text — strip
  metadata and keep the title page a separate file.
- *"Confirm fee / OA terms."* Fee and open-access policies can change; confirm against the journal's
  current submission guidelines and Editorial Manager screen rather than assuming.

## Output format

```
【Category】Research Article (≤35 pp) / Short Article (≤14 pp) — page limit met? [Y/N]
【Format】double-spaced 12-pt; exhibits/notes/refs counted? [Y/N]
【Online Appendix】separate file, ≤25 pp? [Y/N]
【Abstract + keywords】≤150 words, no citations; 4–5 keywords? [Y/N]
【Anonymized】text + self-refs + file metadata clean? [Y/N]
【AI】no AI-written text or arguments; disclosure on title/abstract page + questionnaire, versions + dates? [Y/N]
【Repro package】staged for JOP Dataverse? [Y/N]
【Next】await decision → jop-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — reference managers, anonymization, page-budget and repro tooling
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — JOP portal, page limits, abstract cap, double-blind policy
