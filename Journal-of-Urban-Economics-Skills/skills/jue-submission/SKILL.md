---
name: jue-submission
description: Use when running the final pre-submission preflight for a Journal of Urban Economics (JUE) manuscript via Elsevier Editorial Manager — submission fee, single-anonymized review, format, the JUE Insight short-paper track, and the cover-letter confidential-data exemption. Final checks; it does not draft content.
---

# Submission Preflight (jue-submission)

## When to trigger

- "Submitting tomorrow" — last check before pressing submit on Editorial Manager
- Unsure which files, fees, and declarations the Elsevier submission expects
- Confirming format and the cover letter are JUE-compliant
- Deciding between a full JUE article and the **JUE Insight** short-paper track
- The data is confidential and the exemption must be requested at submission

## Process facts (检索于 2026-12-27；以官网为准)

- JUE is the **Elsevier** field flagship in urban economics (ISSN 0094-1190; bimonthly; founded 1974 by Edwin Mills). Submission is through **Elsevier Editorial Manager**.
- **Review model:** single-anonymized (single-blind) — reviewers are anonymous to authors; author names and affiliations **must** be on the title page, and manuscripts without them are returned. Editors first assess suitability; suitable papers go to (typically ≥2) reviewers.
- **Submission fee:** a **nonrefundable US$100** fee is charged on new submissions (**US$50** for full-time students; VAT is added for European authors), paid during submission; the paper is considered only after payment. Waivers may be given to authors from certain low-income countries; student and waiver codes must be requested first. Invited resubmissions carry no fee.
- **Abstract and keywords:** abstract at most **250 words**; **1–7** English keywords. The 2024 Guide also asked for up to 6 JEL codes (current wording 待核实: the live Guide refuses automated reads).
- **Editors:** Kristian Behrens (UQÀM) and Stephan Heblich (Toronto), per the journal home page captured 2026-10-17. Nathaniel Baum-Snow is no longer listed as Editor.
- **Mandatory replication policy:** data + code deposited to a major repository (Mendeley Data, or an alternative such as ICPSR) at **acceptance, before publication** — the Guide says after a conditional accept and before the final accept; proprietary/confidential data requires an **exemption requested in the cover letter at initial submission**, not later (see `jue-replication-package`).
- **JUE Insight** short-paper track: ≤6,000 words (main text + footnotes/endnotes) and ≤5 one-page exhibits; each exhibit below five buys +200 words (a zero-exhibit paper ≤7,000 words). The title must begin with **"JUE Insight:"** (singular, with a colon), the article type is "SI: JUE Insights Short Papers", and the word count goes in the cover letter; same peer-review process.
- **Declarations:** complete Elsevier's declarations tool for competing interests even if there is nothing to declare; the corresponding author must give CRediT roles; generative-AI use in preparing the manuscript must be declared in a new section before the references at first submission (basic grammar, spelling, and reference tools are exempt; AI cannot be an author).
- **Prior-review option:** a paper turned down by one of the general-interest or AEJ journals on JUE's list may be submitted with *all* reports and decision letters from that journal, as one PDF uploaded as the cover letter. Leaving anything out means rejection.
- **Open-access APC (optional):** USD 4,500 excluding taxes ([Elsevier APC price list](https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx), prices as of 2 December 2026, read 2026-12-27).

## Preflight checklist

### Format & style
- [ ] Manuscript follows Elsevier/JUE format; exhibits and notes self-contained; references complete
- [ ] Abstract ≤250 words, references in it avoided or given in full; 1–7 keywords; JEL codes prepared
- [ ] **Standard errors reported**; the archived 2024 Guide states no rule on significance stars (read 2026-12-27)
- [ ] Maps/figures legible in grayscale; spatial units, scale, and CRS clear in exhibits
- [ ] Author names and affiliations on the title page (single-anonymized review)
- [ ] If JUE Insight — title begins with "JUE Insight:"; ≤6,000 words / ≤5 exhibits respected; word count in the cover letter

### Files & fees on Editorial Manager
- [ ] Main manuscript uploaded; exhibits and any online appendix in the expected formats
- [ ] **US$100 submission fee** (US$50 student) ready (nonrefundable; paper considered only after payment)
- [ ] Cover letter prepared: contribution, venue fit (why JUE not RSUE/JEG/JPubE), and any **confidential-data exemption** request
- [ ] Suggested/excluded reviewers per the form, if requested
- [ ] Replication folder prepared (deposit due at acceptance, but assembled now — see `jue-replication-package`)

### Declarations
- [ ] Competing-interests declarations tool completed (even if nothing to declare); funding disclosed; CRediT roles given
- [ ] Generative-AI declaration before the references, if AI was used to prepare the manuscript
- [ ] Confirmed not under review elsewhere; authorship and contributions accurate
- [ ] Data-availability statement consistent with the replication plan (or the exemption)
- [ ] Cover letter answers "is this JUE?" and "is the design credible?" up front
- [ ] A single best exhibit (map + design figure) makes the result legible at a glance

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue jue-skills   # from a clone of the AJS repository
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

- Submitting without the **US$100 fee** ready (the paper is not considered until it is paid)
- Treating the **APC** (open-access charge) as if it were the submission fee — they are different
- Forgetting the **"JUE Insight:" title prefix** on a short-paper submission, or exceeding its limits
- Confidential data with **no exemption request in the cover letter**
- Naive (non-spatial) standard errors left in the tables at submission
- A cover letter that does not pre-empt the "why not a sibling journal" question

## What to expect after submitting

- **Editor triage first.** The Editors (or a handling editor) assess suitability before any referee sees the paper; a poorly-fit or weakly-identified spatial paper is desk-rejected here. This is why the cover letter must pre-empt the "why JUE" and the obvious sorting/SUTVA objections.
- **Then typically ≥2 referees** under single-anonymized review. Expect the design referee and the urban-economics referee personas (see `jue-referee-strategy`).
- **Outcomes** are the usual reject / major or minor revision / accept; a major revision at a field flagship is a real opportunity, not a soft reject — route the decision to `jue-rebuttal`.
- **Open-access option.** If accepted, an APC applies only if you choose open access; this is separate from the submission fee and is not a condition of acceptance (检索于 2026-12-27；以官网为准).

## Last-mile traps specific to JUE

- The **submission fee is nonrefundable even on desk-reject** — make sure the paper is genuinely JUE-fit before paying.
- Check spatial standard errors and a map of the identifying variation last: neither is a stated JUE rule, but an urban economist will look for both.
- The replication folder need not be deposited at submission, but any **confidential-data exemption** must be requested in the cover letter *now*; later requests are not considered.

## Output format

```text
【Format】Elsevier/JUE format; SEs reported; grayscale-legible exhibits? [Y/N]
【Track】full article / JUE Insight ("JUE Insight:" prefix + ≤6,000w/≤5 exhibits)?
【Fee】US$100 nonrefundable ready? [Y/N]
【Cover letter】contribution + venue fit + confidential-data exemption (if any)? [Y/N]
【Replication】folder assembled (deposit at acceptance)? [Y/N]
【Declarations】competing interests / funding / data-availability? [Y/N]
【Next step】submit via Editorial Manager → jue-rebuttal when the decision arrives
```

## Cover letter: the one document that does framing work

For a JUE submission the cover letter is not a formality — it is where you do the framing the manuscript format cannot. In a few tight paragraphs: state the spatial question and the headline magnitude; name the strand and why this is a JUE contribution rather than an RSUE/JEG/JPubE one; flag the identifying variation and that the obvious spatial confounds (sorting, SUTVA, spatial SEs) are addressed; and, if the data is proprietary or confidential, make the **replication-policy exemption request here** with the access path. Suggested/excluded reviewers, if requested, go in the form. A cover letter that pre-empts the editor's first two questions — "is this JUE?" and "is the design credible?" — materially lowers desk-reject risk.

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`templates/manuscript_template.md`](templates/manuscript_template.md) — lightweight manuscript scaffold
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official URLs and volatile facts
