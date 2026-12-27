---
name: jcf-submission
description: Use when running the final pre-submission preflight for the Journal of Corporate Finance (JCF) via Editorial Manager — the US$340 non-refundable fee, single-anonymized (non-anonymized) manuscript, ≤250-word abstract, "your paper, your way" references, Option C data statement, declarations, and the optional free SSRN preprint. Final checks; it does not draft content.
---

# Submission Preflight (jcf-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Editorial Manager
- Confirming the fee, abstract cap, references, declarations, and data statement are JCF-compliant
- Deciding on the optional free SSRN preprint at submission

## Process facts (verified; re-confirm on the official guide)

> ACCURACY NOTE (re-verified 2026-11-24; ScienceDirect blocks automated access, so read via search-engine rendering and an Internet Archive capture of the journal home dated 2026-10-17): the **US$340** submission fee, single-anonymized review, the 250-word abstract and 1–7 keywords are unchanged; the hybrid-OA APC is now **USD 4,070** (was USD 4,520 in 2026-06); the **Co-Editors-in-Chief H. Almeida (Illinois) and K. Hankins (Kentucky)** are still listed, but the journal posted a call (12 April 2026) for a new Co-Editor-in-Chief to serve alongside Heitor Almeida from January 2027 — re-check the masthead before addressing a cover letter. Re-verify before submission.

- Published by **Elsevier**; submission via **Editorial Manager**, reached from the ScienceDirect **"Submit your article"** link.
- A **US$340.00 non-refundable submission fee** is paid during submission; the paper is **considered only after payment**, and **desk-rejected articles are not refunded** (a handling fee, separate from any open-access APC).
- Review is **single anonymized (single-blind)** — submit a **non-anonymized** manuscript with author names and affiliations.
- **Abstract ≤ 250 words**; **1–7 keywords**; **"your paper, your way"** references (any consistent style, DOIs encouraged); the journal applies its style at proof stage.
- **Research data = Elsevier Option C**: include a **data-availability statement** at submission.
- A **competing-interest declaration** is required, and a **generative-AI disclosure** if such tools were used to prepare the manuscript; **free SSRN preprint posting** is offered.

## Preflight checklist

- [ ] US$340 fee ready (budgeted as **non-refundable**, no refund on desk reject), via Editorial Manager
- [ ] Author names/affiliations **included** (do not anonymize)
- [ ] Abstract ≤ 250 words, no references, abbreviations defined; 1–7 keywords
- [ ] In-text citations and reference list consistent; DOIs added
- [ ] Tables/figures self-contained (FE, clustering, notes)
- [ ] Competing-interest declaration completed; generative-AI disclosure if such tools were used
- [ ] Elsevier Option C data-availability statement included (see jcf-replication-and-data-policy)
- [ ] Decide on the free SSRN preprint posting

## Editorial Manager run-sheet

Work the EM screens in order; partially completed submissions stall silently:

1. Article type — full-length original manuscript versus shorter format paper; choose deliberately, it frames length expectations.
2. Title/abstract/keyword entry — paste the ≤250-word abstract; EM metadata must match the PDF exactly.
3. Author roster — every author with affiliation and email; the manuscript is non-anonymized, so consistency matters.
4. Declarations — competing interests, funding, and the Option C data-availability statement; a generative-AI disclosure, if needed, goes in the manuscript in a new section before the references.
5. File upload — editable manuscript source (.docx or .tex; the current Guide does not accept a PDF as a source file), figures as separate files, other exhibits per current guidelines, any internet appendix as supplementary material.
6. Fee payment — US$340, paid in-flow; the submission is not considered until it clears.
7. PDF approval — actually open the EM-built PDF; figure corruption and missing appendices are caught here or by the desk.

## Package inventory (calibration, hedged)

A typical complete JCF package — confirm against the journal's current author guidelines for required file types:

```text
main.tex / main.docx   # editable source, a PDF is not accepted as source file; title page, abstract (≤250w), body, AI statement if AI was used, references, exhibits
declarations           # competing interests, via the EM declarations step
data_statement.txt     # Option C wording (see jcf-replication-and-data-policy)
internet_appendix.pdf  # IA tables/figures numbered IA.1, IA.2, …
cover_letter.pdf       # one-paragraph pitch + fit to the JCF remit
```

## Metadata snags that stall submissions

- Abstract in EM differs from the PDF — flagged at the desk; sync them last.
- Keywords outside the 1–7 band, or generic ("finance") — wastes the discoverability slot.
- A coauthor's email bouncing — EM verification halts until it is fixed.
- An internet appendix cited in the text but never uploaded — reviewers ask, a round is lost.
- Choosing "shorter format" then uploading a 60-page manuscript — the type/length mismatch invites a desk query.

## SSRN preprint call at submission

JCF offers free SSRN posting in-flow. Take it when priority matters (a crowded corporate-governance or ESG race) or when working-paper visibility helps recruit conference feedback before the first decision; skip it when the draft still carries claims you expect the desk screen or referees to force down, since the posted version circulates regardless of the outcome. Whatever you choose, keep the SSRN title identical to the EM title so citations consolidate.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jcf-skills   # from a clone of the AJS repository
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

- Anonymizing the manuscript (JCF is single-blind, not double-blind).
- Forgetting the US$340 fee is **not refunded** even if desk-rejected.
- An abstract over 250 words; asserting a hard page limit (none in the full September 2023 Guide; recheck the live Guide).

## Output

```
【Fee】US$340 ready, non-refundable understood? [Y/N]
【Manuscript】non-anonymized; abstract ≤250w; keywords 1–7? [Y/N]
【Refs】consistent, DOIs? [Y/N]
【Declarations】CoI + AI + Option C DAS? [Y/N each]
【Next】await desk screen → jcf-rebuttal on R&R
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — data sources and Stata/R/Python packages for empirical corporate finance
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official JCF URLs behind every fact in this pack
