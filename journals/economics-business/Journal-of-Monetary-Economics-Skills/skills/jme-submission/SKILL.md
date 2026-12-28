---
name: jme-submission
description: Use when running the final pre-submission preflight for the Journal of Monetary Economics (JME) via Elsevier Editorial Manager — the US$350 (US$200 PhD) up-front fee, single-anonymized review, the 40-page / ≤10 tables-and-figures cap, abstract, Highlights file, line numbers, author-date references, JEL codes, and the supplementary-materials deposit. Final checks; it does not draft content.
---

# Submission Preflight (jme-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Editorial Manager
- Unsure which files / fees Editorial Manager expects at submission
- Confirming the 40-page cap, abstract length, and JME style are compliant
- Checking declarations and supplementary-materials requirements

## Process facts (verified; re-confirm on the official page)

- JME is published by **Elsevier**; submission is through **Elsevier Editorial Manager** at `editorialmanager.com/monec/` (not a generic portal).
- **Submission fee**: **US$350** for unsolicited new manuscripts; **US$200 for full-time PhD students.** Payment is **required at submission** — a manuscript is **only considered after payment.** **No fee** for revised/resubmitted manuscripts. If a paper is **desk-returned without full review**, **half the fee is refunded** (the refund takes up to three months).
- **Review**: **single anonymized** (single-blind) — do **not** anonymize the manuscript (re-confirmed 2026-12-27). The Guide says papers typically go to **at least two reviewers**; an EIC interview describes typically one referee. The first revision is **"up or out."**
- **Length cap (accepted papers)**: **≤ 40 pages** of text/references/footnotes and **≤ 10 tables and figures combined**; online supplements are exempt — design for this now.
- **Editors**: S. Borağan Aruoba (Maryland) and Eric Swanson (UC Irvine).

## Preflight checklist

### Format & style
- [ ] Abstract drafted to **≤ 100 words** (current Guide cap: 250), not beginning with "This paper" or "We"
- [ ] References in one **consistent style** (author-date preferred; the journal style is applied at proof); figures and tables near first mention
- [ ] **Double-spaced, 12-point, 1-inch margins**, with **line numbers** (older JME style checklist)
- [ ] **Footnotes** (superscript Arabic), not endnotes
- [ ] Up to **five keywords** (Guide: 1-7) and **one to six JEL codes** (current JEL wording 待核实)
- [ ] Tables/figures Arabic-numbered; combined count **≤ 10** in the body; main text on track for **≤ 40 pages**

### Files for Editorial Manager
- [ ] Main manuscript (PDF/source per the current Guide for Authors)
- [ ] **Highlights** file (required): name contains "highlights", 3-5 bullets, ≤ 85 characters each
- [ ] Cover letter — concise pitch + **up to five suggested referees** and any exclusions
- [ ] Online **supplementary appendix** (robustness, derivations, exempt from the cap)
- [ ] Replication materials staged for **ScienceDirect / Mendeley Data** (see jme-replication-and-data-policy)

### Declarations & fee
- [ ] **Generative-AI declaration** before the references if AI tools were used (Elsevier policy)
- [ ] Competing interests declared with Elsevier's declarations tool (always required); funding disclosed
- [ ] **Option C** data: deposited and linked, or the reason for not sharing stated
- [ ] Confirmed the paper is not under review elsewhere
- [ ] **Fee ready to pay at submission** (US$350, or US$200 with PhD-student verification)

### Content sanity
- [ ] Contribution stated sharply enough to clear the editor's ~50% R&R bar (see jme-contribution-framing)
- [ ] Shock/mechanism identification complete (see jme-identification-strategy)
- [ ] No over-claiming beyond what the design/model supports

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jme-skills   # from a clone of the AJS repository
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

- Anonymizing the manuscript (JME is single-blind, not double-blind)
- An abstract over the 250-word cap (draft target: 100) or starting with "This paper" / "We"
- Forgetting line numbers, JEL codes, the Highlights file, or the AI declaration when AI was used
- Submitting without budgeting the **up-front fee** (the paper is not considered until paid)
- A body with more than 10 exhibits or well over 40 pages


## Submission readiness pass for Journal of Monetary Economics

Use this as a second-pass capability check. First lock the main macro object, the identifying variation, and the policy-relevant counterfactual; then test whether the manuscript addresses macro and monetary economists who expect the shock, mechanism, and policy margin to be visible early.

- **Primary move:** Verify portal, article type, anonymity, declarations, files, data/code, and current source-map facts; return blockers before formatting advice.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Neighbor test:** compare against JIE for open-economy trade/finance emphasis, RED for dynamic macro theory, AEJ Macro for broader field positioning; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Abstract】≤100 words (Guide cap 250), no "This paper"/"We"? [Y/N]
【References】author-date, consistent and complete? [Y/N]
【Format】12pt double-spaced, line numbers, footnotes, JEL? [Y/N]
【Length】≤40 pages, ≤10 tables+figures in body? [Y/N]
【Files】manuscript / cover letter (5 referees) / supplement / replication? [Y/N each]
【Declarations + fee】AI declaration (if used); competing interests; fee ready to pay? [Y/N]
【Next step】await decision → jme-rebuttal on R&R (remember: up or out)
```
