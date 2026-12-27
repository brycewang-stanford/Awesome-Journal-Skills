---
name: jhe-submission
description: Use when running the final pre-submission preflight for a Journal of Health Economics (JHE) manuscript via Elsevier Editorial Manager — single-anonymized review, keywords, declarations, the mandatory data-availability statement, and the no-length-limit/short-paper allowance. Final checks; it does not draft content.
---

# Submission Preflight (jhe-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit in Editorial Manager
- Unsure which files, declarations, and statements the Elsevier submission expects
- Confirming format, keywords, and the Data Availability Statement are JHE-compliant
- Confirming the manuscript matches JHE's single-anonymized review (do NOT over-anonymize as for AEA double-blind)

## Process facts (检索于 2026-12-27；以官网为准 — re-confirm on the JHE guide for authors)

- JHE is Elsevier's field flagship for health economics (ISSN 0167-6296); submission is via **Elsevier Editorial Manager** (editorialmanager.com/jhlthec).
- **Review model: single-anonymized** — referees see author identities; suitable papers go to **≥2 reviewers**. There is no double-blind anonymization requirement, so stripping the manuscript of names is unnecessary (and removing acknowledgments/self-citations is not a desk requirement here).
- **Length:** JHE publishes **papers of any length and encourages short papers** — there is no separate short-paper channel (aims and scope, 2026-10 capture). The 2023 Guide advised about 8,000 words of body text and 10 exhibits; that advice was not found in the current text. Match length to content; do not pad.
- **Abstract:** at most **250 words**, able to stand alone. **Keywords:** provide **1–7 keywords** in English.
- **Data & code (strengthened 6 May 2026):** Elsevier Research Data **Option C** now applies. **Every submission must include a Data Availability Statement.** On acceptance, authors of empirical papers must provide a **replication package: code always, data unless restrictions prevent sharing** (and then the statement must say why) (see `jhe-replication-package`).
- **Declarations:** Declaration of Competing Interest (always complete Elsevier's declarations tool and upload the Word file it produces), funding sources, CRediT author contributions (required from the corresponding author), and a Declaration of Generative AI in the writing process per Elsevier policy; **AI cannot be an author**; the AI statement is needed only if AI tools were used beyond basic grammar/spelling checks. The manuscript must not be under review at another journal.
- **Screening:** about 1,200 submissions a year, about 6% published and about 75% desk-rejected. A rejected paper cannot be resubmitted unless the decision letter sets conditions. On appeals the official texts conflict: the aims and scope say there is no process to appeal a rejection, while the Guide allows one formal appeal under Elsevier's Appeal Policy (both read 2026-12-27), so do not plan on one. It generally does not publish (systematic) reviews, opinion pieces, or cost-of-illness studies.
- **Open-access APC (optional):** USD 4,240 excluding taxes (2026-10 capture). No submission fee is mentioned on the pages read.
- **待核实:** whether Highlights are mandatory and how many JEL codes are wanted. The 2023 Guide made Highlights mandatory (3–5 bullets, 85 characters each) and asked for up to 6 JEL codes; the current wording was not readable. Prepare both and re-check the live guide.

## Preflight checklist

### Format & front matter
- [ ] Manuscript in an accepted format (Word/LaTeX per Elsevier); pages numbered; sections clearly headed
- [ ] **1–7 English keywords** supplied; abstract ≤250 words
- [ ] JEL codes and Highlights prepared (current requirement 待核实); affiliations and corresponding-author details complete
- [ ] **Not over-anonymized** — single-anonymized review means author info is expected on the title page
- [ ] References complete and in any one consistent style (Elsevier applies the journal style at proof)

### Exhibits & appendix
- [ ] Tables/figures legible; **standard errors reported** with clustering stated (stars optional)
- [ ] Skewed-spending estimator and outcome definitions stated in notes
- [ ] Online/supplementary appendix prepared and separate from the main paper

### Data, declarations & policy readiness
- [ ] **Data Availability Statement** drafted (mandatory at submission): names data, holder, access mechanism, realistic path/cost/wait
- [ ] Code package ready (code is required on acceptance even if data is restricted) (`jhe-replication-package`)
- [ ] Declaration of Competing Interest (Word file from the declarations tool) + funding statement + CRediT roles complete
- [ ] Declaration of Generative AI in writing prepared per Elsevier policy; no AI listed as author
- [ ] Confirmed not under review elsewhere; ethics/IRB statement included where human-subjects or restricted health data is used
- [ ] Cover letter states the health-economics contribution and the target audience within JHE's scope

## How JHE submission differs from the AEA journals (do not import the wrong reflexes)

If your last submission was to AEJ: Applied, AER, or another AEA outlet, several habits will mislead you here:

- **Anonymization:** AEA journals require author-anonymized files (three-year double-blind trial since fall 2026); **JHE is single-anonymized** — keep the title page with author details and do not scrub acknowledgments or self-citations.
- **Data/code:** the AEA mandates an openICPSR package the Data Editor verifies before publication; **JHE requires a Data Availability Statement at submission and a replication package on acceptance**, but no pre-publication build-and-verify step is described — so you must check the package yourself and document any (often restricted) access path.
- **Length:** AEA outlets have working length norms; **JHE explicitly takes any length and encourages short papers**, so a tight result need not be inflated.
- **Stars:** the AEA style guide says not to use asterisks for significance; JHE states no rule on stars (2023 Guide in full, current tables section; read 2026-12-27). SEs and clustering remain the load-bearing reporting object either way.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jhe-skills   # from a clone of the AJS repository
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

- Over-anonymizing for double-blind when JHE is single-anonymized (wasted effort, signals wrong target)
- Padding a clean short paper to look like a full-length article when JHE encourages short papers
- Submitting with "data available on request" instead of a specific Data Availability Statement
- Omitting standard errors / clustering from exhibits, or notes that are not self-contained
- Assuming the JEL or Highlights requirement or the APC from memory instead of re-checking the live guide
- Forgetting the Declaration of Generative AI or the competing-interest statement
- Submitting while the same manuscript is under review at another journal

## Output format

```
【Portal】Editorial Manager (editorialmanager.com/jhlthec) ready? [Y/N]
【Review model】single-anonymized — NOT over-anonymized? [Y/N]
【Front matter】1–7 keywords + abstract ≤250 words + JEL/Highlights prepared? [Y/N]
【Exhibits】SEs + clustering shown, notes self-contained? [Y/N]
【Data Availability Statement】specific (data/holder/mechanism/path)? [Y/N]
【Declarations】competing interest + funding + GenAI; no AI author? [Y/N]
【Next step】submit via Editorial Manager → jhe-rebuttal after the decision
```

## After you press submit

Editorial Manager will route the manuscript to a handling editor who decides whether it goes to review; suitable papers typically go to ≥2 referees (检索于 2026-12-27；以官网为准). There is no double-blind step to clear, so a desk decision turns on **fit and credibility**, not anonymization mechanics — which is why the upstream work (`jhe-topic-selection` for fit, `jhe-identification` for design) does the heavy lifting. Keep the response-letter machinery (`jhe-rebuttal`) ready; if the decision is an R&R, you will re-enter the pack at the owning skill for each binding concern before resubmitting here.

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — pre-submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts

## Handoff boundary

This is the final preflight; it checks the package is complete and policy-compliant, not whether the science is ready — that is the upstream specialists' job. If the preflight surfaces a substantive gap (a missing identification defense, an overclaimed welfare statement), do not submit: route back to the owning skill first. After submission, the next stop is `jhe-rebuttal` when the decision letter arrives.
