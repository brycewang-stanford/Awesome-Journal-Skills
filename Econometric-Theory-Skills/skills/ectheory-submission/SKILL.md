---
name: ectheory-submission
description: Use when running the final pre-submission preflight for Econometric Theory (ET) via ScholarOne / Manuscript Central — single embedded-font PDF, single-anonymous (no double-blind anonymization), APA author-date references, the 50-page ceiling, the optional cover letter, and the Supplementary Material file.
---

# Submission Preflight (ectheory-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on ScholarOne
- Unsure which files ET expects at submission and what goes in the Supplement
- Confirming the single-PDF format, APA author-date style, and ET prep specs are met
- Deciding Article vs Miscellanea and checking the length ceiling

## ET process facts (verified; re-confirm on the official page)

- ET is published by **Cambridge University Press**, founded by **Peter C. B. Phillips** (Founding
  Editor 1985–2025); from **1 January 2026** edited by three joint Editors-in-Chief — **Patrik
  Guggenberger** (Penn State), **Liangjun Su** (Tsinghua), and **Yixiao Sun** (UC San Diego)
  (re-confirmed via the Cambridge Core editorial-board page 2026-06-22; re-verify before submission).
- Submission is via **ScholarOne / Manuscript Central** at `https://mc.manuscriptcentral.com/econ-theory`,
  effective **28 January 2026**, replacing the previous Editorial Express system. Manuscripts first submitted
  through Editorial Express are still resubmitted at `https://editorialexpress.com/et`.
- Manuscripts are submitted as a **single PDF** with all fonts, tables, and graphics embedded.
- **No submission fee** appears on the Cambridge "Fees and pricing" page (re-read 2026-12-28), which
  lists only the optional Gold OA APC (**£2,610 / US$3,655**, taxes may apply); OA costs are often
  covered by Cambridge institutional agreements.
- The manuscript carries a **competing-interest statement** and a **funding statement** before the
  references ("The author(s) declare none" / "no specific funding" are acceptable). Declare any
  generative-AI use for text, images or data analysis (Cambridge AI policy); AI is never an author.
- **Single-anonymous** review — do **not** strip your identity as for a double-blind journal.
- **Cover letter required only** when you must convey review-relevant information (e.g., to share
  prior reviews from another journal); otherwise it is **optional**.
- **JEL codes:** the Cambridge author pages do not mention them (read 2026-12-28). A **list of keywords** is required on the title page.
- Work must not be published or under review elsewhere.

## Preflight checklist

### Format & style
- [ ] One **single PDF** with manuscript, theorems/proofs, tables, figures, and appendices embedded; all fonts embedded
- [ ] References in **APA author-date**; reference list alphabetical by surname
- [ ] Abstract **<=200 words** (a running head of **<=40 characters** is asked for only once accepted)
- [ ] **11-point** min font, **>=1.5** line spacing, **>=1.25in** margins, pages numbered
- [ ] Title page: title, authors, complete affiliations, contact details, abstract, keywords
- [ ] Figures as TIFF/EPS/PDF, fonts embedded, legible at 50% reduction

### Length & article type
- [ ] Article type chosen: **Article** (<=50 pages incl. everything) or **Miscellanea** (<20pp, ~15)
- [ ] Regular Article within the **50-page ceiling**; overflow proofs/derivations moved to the Supplement
- [ ] Invited ET Interview NOT targeted (invited only)

### Single-anonymous (not double-blind)
- [ ] Manuscript shows author identity as normal — do NOT over-anonymize
- [ ] Self-citations in natural voice; contribution argued on merit

### Files for ScholarOne
- [ ] Main manuscript as a single embedded-font PDF
- [ ] Supplementary Material as a **separate clearly labeled file** (already-reviewed only; no new results)
- [ ] Cover letter only if conveying review-relevant info (otherwise optional)
- [ ] Confirmation the work is not under review/published elsewhere
- [ ] Competing-interest and funding statements placed before the references
- [ ] Keywords listed on the title page; replication URL ready if there are simulations or an application

### Final content sanity
- [ ] Main theorem stated early with its scope (see ectheory-contribution-framing)
- [ ] Assumptions complete and proofs gap-free (see ectheory-identification-strategy)
- [ ] Simulations probe the boundary cases (see ectheory-data-analysis)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue ectheory-skills   # from a clone of the AJS repository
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

- Double-blind-style anonymization at a single-anonymous journal
- Padding the Article past 50 pages instead of using the online Supplement
- Numeric/Chicago references instead of APA author-date
- An over-200-word abstract
- A separate-figure-files upload when ET wants one embedded-font PDF
- Stalling on a submission fee: the Cambridge fees page lists none (read 2026-12-28), and the APC applies only to optional Gold OA

## Submission-blocker triage table

The fastest way to fail an ET submission is a format mismatch the editorial office catches before review —
each spec maps to its failure mode on this single-PDF, single-anonymous, APA-styled venue.

| Spec | If wrong | Fix before pressing submit |
| --- | --- | --- |
| File bundle | Separate figure files rejected | Merge into one embedded-font PDF (proofs, tables, figures) |
| Anonymization | Over-stripped identity | Restore identity — review is single-anonymous, not double-blind |
| Reference style | Numeric/Chicago bounced | Convert to APA author-date, alphabetized list |
| Length | Article over the page ceiling | Move overflow proofs to the labeled Supplement file |
| Abstract | Over-length | Trim to ≤200 words (running head ≤40 characters once accepted) |

## Worked vignette and the office-pushback fixes

A nonstationary-estimator paper assembles into a single embedded-font PDF and gets under the page ceiling by
moving the auxiliary lemma's proof and extra tables into a labeled Supplement reusing the paper's numbering.
A cover letter is included only because prior reviews from another journal are shared; no fee question
stalls it, since ET charges no submission fee and the APC applies only to optional Gold OA. Submission goes through ScholarOne / Manuscript Central, in
effect since 28 January 2026 replacing Editorial Express. The fixes: incorrect anonymization → restore
identity, as ET is single-anonymous; over the ceiling → relocate overflow to the Supplement. Confirm the
ScholarOne URL and any fee policy against the live instructions.

## Output format

```
【Single PDF】all exhibits/proofs embedded, fonts embedded? [Y/N]
【Reference style】APA author-date, alphabetized? [Y/N]
【Specs】abstract<=200w / keywords / 11pt / 1.5sp / 1.25in? [Y/N]
【Type & length】Article(<=50pp) or Miscellanea(~15pp); overflow → Supplement? [Y/N]
【Single-anonymous】identity visible (not over-anonymized)? [Y/N]
【Files staged】PDF / Supplement / cover letter (if needed)? [Y/N each]
【Next step】submit via ScholarOne → ectheory-rebuttal on a decision
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — LaTeX/theorem-proof tooling, asymptotic toolkit, Monte Carlo and reproducibility notes
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official ET URLs behind every fact in this pack
