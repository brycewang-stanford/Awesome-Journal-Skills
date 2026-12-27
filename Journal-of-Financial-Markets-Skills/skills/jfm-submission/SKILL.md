---
name: jfm-submission
description: Use when running the final pre-submission preflight for a Journal of Financial Markets (JFM) manuscript via Elsevier's submission system — file set, blinding, declarations, data statement, and house formatting. Final checks; it does not draft content.
---

# Submission Preflight (jfm-submission)

## When to trigger

- "Submitting this week" — last check before uploading to Elsevier's submission system
- Unsure which files and declarations the Elsevier submission form expects
- Confirming the manuscript is correctly blinded for the review model
- Verifying competing-interest, data, and AI-use statements are in place

## Process facts (检索于 2026-06，费用等项再核实于 2026-12-27；以官网为准; re-confirm on the JFM guide for authors before submitting)

- JFM is an **Elsevier** journal (ISSN 1386-4181 print / 1878-576X online); submission is via Elsevier's submission system — the journal home's "Submit your article" button points to **https://submit.elsevier.com/JFM** (seen on the 2026-10-17 archive capture of the home page). **Managing Editor (re-verified 2026-11-24): Paolo Pasquariello (University of Michigan)** — the Lehmann / Seppi / Subrahmanyam slate in earlier versions of this pack came from stale aggregator listings.
- **Review model:** **double-anonymized** ([Guide for Authors](https://www.sciencedirect.com/journal/journal-of-financial-markets/publish/guide-for-authors), read 2026-12-27 via a search-engine rendering). The manuscript file must be **fully anonymized** — no author names, no acknowledgments, no self-citation tells like "in our earlier work," no identifying file metadata; author details go in a separate title-page file.
- **Abstract, keywords, highlights:** abstract at most **250 words**; **1 to 7** keywords; **Highlights are mandatory** (separate editable file, 3 to 5 bullets of at most 85 characters each including spaces). Same source.
- **Files:** editable source files are required; a PDF is not an acceptable source file. Same source.
- **JEL codes and reference style:** current wording 待核实 (live guide refuses automated reads). The January 2024 archived guide asked for up to 6 JEL codes and accepted any consistent reference style at submission, with author-date style applied at proof stage.
- **Declarations (Elsevier-standard):** Declaration of Competing Interest; funding sources; CRediT author-contribution statement; data-availability statement; statement on generative-AI use (AI may not be listed as an author). Verify the current required set.
- **Submission fee:** **US$275** for new submissions, **half refunded** if the Editor rejects the paper without review; the manuscript is considered only once the fee is paid (Guide for Authors, read 2026-12-27 via a search-engine rendering; the January 2024 version said US$250; the rendered copy is undated, so confirm the amount on the payment screen). Do **not** assume JFM is fee-free.
- **APC / open access:** JFM offers subscription (no APC) and open-access routes; the OA **APC is USD 3,230 excluding taxes** ([Elsevier APC price list](https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx), prices as of 2 December 2026, read 2026-12-27).

## Preflight checklist

### Blinding & files
- [ ] Manuscript fully anonymized (text, acknowledgments, self-citations, file metadata)
- [ ] Separate title page with all authors, affiliations, and corresponding-author contact
- [ ] Main manuscript as an editable source file (Word or LaTeX), exhibits embedded or per Elsevier convention
- [ ] Internet Appendix / supplementary file uploaded as a separate item
- [ ] Cover letter naming the microstructure contribution and why JFM (not JF/JFE/RFS)

### Content & style
- [ ] Abstract ≤ 250 words; 1–7 keywords; Highlights file; JEL codes ready (current rule 待核实)
- [ ] References complete and in one consistent style (current style section 待核实)
- [ ] Every liquidity measure defined; units consistent across exhibits; SE/clustering in table notes
- [ ] Suggested reviewers prepared if the portal requests them (avoid conflicts/coauthors)

### Declarations
- [ ] Declaration of Competing Interest + funding statement
- [ ] CRediT contribution statement
- [ ] Data-availability statement (consistent with the proprietary-feed access path in the Internet Appendix)
- [ ] Generative-AI use statement; AI not listed as author
- [ ] Confirmed the paper is not under review elsewhere

## Matching the data statement to reality

JFM encourages authors to state data availability, and for microstructure papers this is where proprietary feeds create a trap. The statement must be **truthful and consistent with the Internet Appendix access path**: if the order-book data come from a licensed vendor that prohibits redistribution, say so and point to the access path, rather than checking "data available on request." An inconsistency between a permissive data statement and a paper that visibly uses a restricted feed is a credibility flag the editor can see at desk screen. The [Guide for Authors](https://www.sciencedirect.com/journal/journal-of-financial-markets/publish/guide-for-authors) applies Elsevier **Option B** (read 2026-12-27 via a search-engine rendering): depositing, citing and linking the data is encouraged, not required, and so is a statement on why data cannot be shared.

## The blinding pass (review is double-anonymized)

Anonymization fails most often on subtle tells, so do an explicit pass: (1) strip author names, affiliations, emails, and acknowledgments (including grant-number thanks that name an author's institution); (2) neutralize self-citations — "we show in Smith (2022)" becomes "as shown in prior work (citation withheld for review)"; (3) clear document metadata (author field, file path, track-changes history) from the PDF/Word file; (4) remove links to a named personal/SSRN page that identifies the authors; (5) check figure source files and embedded code comments for names. A separate, fully attributed title page carries all the author information the editor needs.

## Cover letter craft

The cover letter is read by the handling editor as a triage signal. In a tight paragraph: state the **microstructure contribution** in one sentence with the headline magnitude; say **why JFM specifically** (the trading-process mechanism / specialist depth, not "we were rejected by JF"); name the **data and identifying variation**; and confirm the paper is not under review elsewhere. If suggesting reviewers, propose microstructure specialists with no coauthorship/advising conflict. A letter that pitches the paper as broad finance undercuts the desk-screen for a microstructure journal.

## Suggested reviewers and conflicts

If the portal requests suggested reviewers, treat it as a real lever. Propose three to five **microstructure specialists** whose own work your paper engages, excluding recent coauthors, advisors/advisees, and same-institution colleagues — a conflicted suggestion is worse than none. The point is to signal which sub-field expertise the paper needs (information-based, market design, HFT), helping the editor route it well. If there are scholars who should be excluded for a genuine conflict, the portal usually allows that too; use it sparingly and only for real conflicts, since over-exclusion reads as gaming the process. None of this substitutes for the paper standing on its own at desk screen.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jfm-skills   # from a clone of the AJS repository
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

- Uploading a non-anonymized manuscript although review is double-anonymized (self-citation/metadata tells)
- A data-availability statement that contradicts the replication package's access path
- Forgetting the submission fee (US$275 for new submissions) or the mandatory Highlights file
- A cover letter that pitches the paper as broad finance instead of microstructure
- Treating any volatile fact above as settled when it is marked 待核实

## Last-mile consistency checks

The cheapest rejections come from internal inconsistencies a careful pass would catch. Confirm: the title, abstract, and intro state the **same headline magnitude**; every liquidity measure is **defined on first use** and labeled identically across tables; **units** (bps/cents/shares/horizon) are consistent everywhere; table notes **all** name the clustering scheme; the **data-availability statement** matches the proprietary-feed access path documented in the Internet Appendix; and the reference list is complete and in one consistent style. Run a final figure check that every event study shows pre-event leads. These take an hour and remove the most common avoidable desk-screen failures for a microstructure submission.

## Output format

```text
【Journal】Journal of Financial Markets (JFM)
【Skill】jfm-submission
【Blinding】anonymized for double-blind + separate title page? [Y/N]
【Files】manuscript + title page + Internet Appendix + cover letter ready? [Y/N]
【Style】abstract ≤ 250 words / 1–7 keywords / Highlights file / consistent references? [Y/N]
【Declarations】COI / funding / CRediT / data / AI all present? [Y/N]
【Cover letter】names microstructure contribution + why JFM? [Y/N]
【Source status】portal & policy verified or 待核实
【Next step】submit via https://submit.elsevier.com/JFM → jfm-referee-strategy for what to expect
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
