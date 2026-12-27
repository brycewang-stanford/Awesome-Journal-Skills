---
name: car-submission
description: Use when running the final pre-submission preflight for a Contemporary Accounting Research (CAR) manuscript — Editorial Manager files (blind manuscript, separate title page, author declaration, ethics-approval verification, proof of payment), the CA $300/CA $700 submission fee, length/abstract limits, and the Data Integrity items collected at submission. Checks readiness to submit; it does not handle the post-decision response (car-rebuttal).
---

# Pre-Submission Preflight (car-submission)

## When to trigger

- "We're submitting this week" — the last check before Editorial Manager
- Unsure which files CAR's portal requires or what the submission fee is
- Need to confirm the manuscript is blind and the title page is separate
- Verifying length, abstract, and Data Integrity items before upload

> Always re-verify current limits, fees, and required files on the official CAAA/CAR author-guideline pages and the CAR Style Guide before submitting — specifics change. The key specs below were re-verified on 2026-12-27 (author guidelines dated June 2026, Style Guide dated May 2026).

## Verified CAR specs (confirm current values)

- **Submission system:** Editorial Manager (EM) at **editorialmanager.com/car**.
- **Submission fee:** **CA $300 for CAAA members, CA $700 for non-members** as shown on the CAAA's CAR page (the June 2026 guidelines no longer print an amount and point to the website; the earlier $250/$600 schedule, with US funds outside Canada, is superseded — check the currency at checkout). Paid by Visa or Mastercard; upload the receipt. Reviewer-earned **fee waivers** are uploaded as proof of payment (rules tightened from Feb 1, 2026: three first- or second-round reviews, each within 30 days of invitation, inside two years). **Invited revisions pay no further fee.** Desk-rejected manuscripts on/after Apr 1, 2021 get a **50% refund**; otherwise non-refundable; no refund where a waiver was used.
- **Length:** **50 pages overall**, with a **30-page main-text maximum** (12-pt, double-spaced, 8.5"×11", 1-inch margins); the limit **excludes** title page, abstract, and references. Qualitative papers may modestly exceed the 30-page main-text guideline if the 50-page overall limit holds; overflow goes to an **online-only supplementary appendix**. Word or LaTeX; submit in Word or PDF.
- **Abstract:** **≤ 300 words** on an abstract page beginning the manuscript (question/importance, predictions, method, findings, implications) + **up to six keywords**. (CAAA translates the abstract into **French** for publication.)
- **Style:** footnotes (not endnotes); references on a new page in modified *Chicago* author-date style; each exhibit on a new page; accepted papers conform to the **CAR Style Guide**. JEL codes are optional.
- **Only after conditional acceptance:** up to five **Highlights** bullets (max 120 characters each, including spaces) and a separate **Implications for Practice** statement (75–100 words). Do not add them at first submission.

## Required Editorial Manager files

- [ ] **Blind original manuscript** — no author names, affiliations, or "our prior work" phrasing; file metadata and file name scrubbed of identifiers
- [ ] **Separate title page** — author names/affiliations, corresponding-author contact, acknowledgements, and the **data availability statement** (required if the paper uses data)
- [ ] **Author declaration form** — signed by all authors, including the **overlap-disclosure** of shared data/sites/materials/participants/modeling with any other paper
- [ ] **Ethics-approval verification** — for any human participants: institutional REB/IRB clearance, an REB-issued exemption, or a senior-administrator letter (a bare assertion is not accepted)
- [ ] **Proof of payment** (or fee-waiver document)
- [ ] Optional: cover letter, research instrument, related research article(s)

## Data Integrity items collected at submission (in EM)

- [ ] (1) Description of how data were acquired/produced and their sources; full instrument attached for surveys/experiments
- [ ] (2) For proprietary organizational data: agreement to provide a credible verification means on editor request; any NDA restrictions disclosed
- [ ] (3) Disclosure of which authors had data access and ran the analyses
- [ ] Any exception request to the policy attached to this initial submission (EIC-approved only in exceptional cases)

## Declarations & policy

- [ ] **Generative-AI** use declared in the submission process and, where it generated any part of the manuscript, described in Methods; AI in research design or methods disclosed on the Author Declaration / Data Integrity forms (data analysis, data management, spelling/grammar and referencing tools exempt)
- [ ] Human-participant papers state **in the manuscript** that ethics clearance was obtained, or why it was not
- [ ] Conflicts of interest disclosed in the cover letter or on the title page
- [ ] CAR Conference papers: English only, article type "2027 CAR Conference", received by 4:59 p.m. EDT on April 1, 2027 for the 42nd conference; the conference acknowledgement wording is added on acceptance
- [ ] Conference/working-paper versions and any concurrent submission status disclosed
- [ ] Hypothesis labels, construct names, and table/figure numbers consistent throughout

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue car-skills   # from a clone of the AJS repository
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

- Uploading a manuscript with author identifiers or "in our 2021 study" intact.
- Forgetting the submission fee/receipt, or assuming non-members pay the member rate.
- Asserting ethics approval instead of uploading documented REB/IRB verification.
- Letting main text exceed 30 pages (or the paper exceed 50) instead of using the online appendix.

## Output format

```
【System & fee】EM; CA $300 member / CA $700 non-member; receipt or waiver uploaded?
【Blind manuscript & title page】separate, scrubbed?
【Author declaration】signed; overlap disclosed?
【Ethics verification】REB/IRB clearance/exemption/letter uploaded?
【Data Integrity items 1-3】in EM; instrument attached?
【Length/abstract/style】30/50 pages; ≤300 words; footnotes; author-date refs ...
【Next step】await decision → car-review-process; on R&R → car-rebuttal
```

## Resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — accounting-research data sources and analysis software
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official CAAA/CAR URLs behind every verified fact (re-verified 2026-12-27)
