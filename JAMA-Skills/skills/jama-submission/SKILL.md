---
name: jama-submission
description: Use when running the final pre-submission preflight for a JAMA manuscript — word/format limits, required statements, checklist and flow-diagram files, disclosures, and portal steps. Verifies completeness; it does NOT write or analyze content.
---

# Pre-Submission Preflight (jama-submission)

## When to trigger

- "Submitting tomorrow" — last check before the portal
- Unsure which files and statements JAMA's system requires
- Confirming the manuscript matches the article type's limits

> Word counts, reference caps, and exhibit limits change. **Confirm every number on JAMA's current Instructions for Authors page**; the figures below are for an Original Investigation, from the 2026-12-20 archive capture in `resources/official-source-map.md`.

## Format & limits

- [ ] Manuscript matches the chosen article type and its word limit (Original Investigation: 3000 words of text)
- [ ] Abstract follows the JAMA structured headings, ≤350 words
- [ ] Key Points section before the abstract, 75-100 words (Question / Findings / Meaning)
- [ ] References in AMA style; no more than 50-75 for the main research study types
- [ ] Figures + tables within the exhibit limit (no more than 5 in total)
- [ ] Page numbers on the manuscript (line numbers help reviewers; JAMA does not ask for them)
- [ ] Title page with full author list, affiliations, corresponding author

## Required statements (in the manuscript)

- [ ] Trial Registration line (trials) with registry name, number, and URL
- [ ] IRB/ethics approval or waiver and informed-consent statement, in Methods
- [ ] ICMJE authorship + contributorship statement
- [ ] Conflict-of-interest disclosures for all authors (or a statement of none), in the Acknowledgment section
- [ ] AI use in preparing the manuscript, if any, in the Acknowledgment section (tool, version, manufacturer, dates, use); AI used in the study goes in Methods
- [ ] Funding source and role of the funder/sponsor
- [ ] Data Sharing Statement answers ready for the submission system (all reports of research)
- [ ] Access-to-data / statistical-responsibility statement in the Acknowledgment section (all reports of original data)

## Required uploaded files

- [ ] Main manuscript (with structured abstract, Key Points, body, references)
- [ ] Completed reporting checklist where JAMA asks for the file: CONSORT (randomized trials), TREND (nonrandomized trials), PRISMA or MOOSE (reviews / meta-analyses); follow STROBE / STARD for other designs
- [ ] Flow diagram as a figure (CONSORT for trials, PRISMA for meta-analyses; STARD advised); a systematic review without meta-analysis puts its PRISMA-style diagram in the online supplement
- [ ] Trial protocol + statistical analysis plan (trials)
- [ ] Cover letter
- [ ] No COI forms at this stage: each author completes the electronic Authorship Form, with its disclosure section, from a link sent after submission; it must match the manuscript
- [ ] Tables and figures per the journal's file specs (resolution, format)
- [ ] Supplement / online-only materials if applicable

## Disclosure & integrity

- [ ] Manuscript is original and not under consideration elsewhere
- [ ] Any preprint / prior presentation disclosed
- [ ] Plagiarism / text-overlap self-checked
- [ ] Reporting standard items all locatable in the text

## Portal operation

- Submit at http://manuscripts.jama.com (listed in the Instructions for Authors).
- Confirm author order, corresponding author, and ORCID where requested.
- Add suggested / non-preferred reviewers if the portal allows.
- Select the correct article type and category.

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jama-skills   # from a clone of the AJS repository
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

- Pasting a generic abstract instead of the JAMA structured one
- Missing the reporting checklist or flow-diagram upload
- Trial Registration line omitted, or registration was retrospective
- COI disclosures not collected from every author before submission
- Reference style left as another journal's format
- Exhibit/word counts exceeding the article-type limit (because numbers were assumed, not verified)


## Submission pass for JAMA

Run this as a concrete capability pass. First lock the clinical question, patient population, estimand or endpoint, safety/ethics issue, and reporting checklist; then test whether the manuscript addresses clinical reviewers who ask whether the evidence changes patient care, policy, or medical decision-making while satisfying reporting standards.

- **Primary move:** Treat current official instructions as volatile; verify portal, file format, anonymity, length, data, ethics, and disclosure requirements before saying ready.
- **Decision ledger:** return `claim / evidence / blocker / next edit` rows so the next pass can patch the manuscript directly.
- **Sibling comparison:** compare against NEJM for field-changing clinical medicine, Lancet for global-health breadth, specialty journals for narrower clinical domains; if the neighboring outlet has the stronger audience claim, recommend re-routing before polishing.
- **Verification floor:** before submission-ready advice, re-open `resources/official-source-map.md` for volatile rules and name the one unresolved fact that could change the recommendation.

## Output format

```
【Article type + within limits】yes / over: ...
【Structured abstract + Key Points】present
【Required statements】complete / missing: ...
【Checklist + flow diagram uploaded】yes / no
【COI disclosures from all authors in the manuscript】yes / no
【Cover letter attached】yes / no
【Next step】awaiting decision → jama-peer-review-revision
```

## Resources

- [`templates/checklist.md`](templates/checklist.md) — pre-submission self-check across format, statements, files, and integrity
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — JAMA manuscript skeleton (structured abstract, Key Points, IMRaD, required statements)
- [`../../resources/external_tools.md`](../../resources/external_tools.md) — EQUATOR guidelines, registries, statistics software, and reference/figure tools
