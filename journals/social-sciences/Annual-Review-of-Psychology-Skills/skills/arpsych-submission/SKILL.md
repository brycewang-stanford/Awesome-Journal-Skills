---
name: arpsych-submission
description: Use when running the final delivery preflight for a commissioned Annual Review of Psychology (ARPsych) review via the Annual Reviews production system — disclosures, reference/format compliance, figure permissions, length, and the transparency of any embedded meta-analysis. Final checks; it does not draft content or handle the post-review revision (arpsych-revision).
---

# Delivery Preflight (arpsych-submission)

## When to trigger

- "Delivering soon" — last check before handing the commissioned review to Annual Reviews
- Unsure which files, declarations, and permissions the production system expects
- Confirming length, reference completeness, and figure specs are Annual Reviews-ready
- Verifying transparency obligations for any quantitative synthesis the review reports

## Process facts (检索于 2026-12-27；以官网为准 — re-confirm on the Annual Reviews author pages)

- **Publisher / venue.** ARPsych is published by **Annual Reviews** (nonprofit), founded **1950**, as an **annual volume**, edited by **Susan T. Fiske** (listed as Editor by Annual Reviews, page archived 2026-12-22; a June 2026 check also recorded **Daniel L. Schacter** as co-editor for Volume 77, not re-confirmed, 待核实); it is a **review series**, distinct from *Psychological Bulletin* (submitted reviews/meta-analyses), *Annual Review of Clinical Psychology* (clinical sister), and *Perspectives on Psychological Science* (essays). Articles are **commissioned by the Editorial Committee**; **unsolicited manuscripts are not considered**, though topic **proposals** are (see `arpsych-proposal-and-commissioning`). Your Production Editor sends the upload URL and due date (检索于 2026-12-27；以官网为准).
- **Open access.** Volumes since 2023 are published under **Subscribe to Open (S2O)**: the final article is open (CC BY-NC-ND 4.0) **if the year's subscription threshold is met**, and paywalled otherwise. Annual Reviews **charges no author fees** either way (检索于 2026-12-27；以官网为准). If your funder mandates open access, ask the Production Editor about your volume's status.
- **Length.** Each article has a **length assigned in the invitation letter**, including figures and tables; keep to it (检索于 2026-12-27；以官网为准). There is no single journal-wide word limit — it is per-invitation. The **maximum number of references** also comes from your Production Editor.
- **Front matter.** Abstract **150 words maximum**; **as many as 6 keywords**; running title up to 40 characters; title page with every author's affiliation and e-mail, plus ORCID iDs if available (检索于 2026-12-27；以官网为准).
- **Manuscript prep.** **Double spaced in 12-point type**, Word or LaTeX, plus a PDF of the whole article. The author handbook asks for references **formatted to the journal's specification**: *Psychology* uses Annual Reviews' **Harvard (name-and-year) style** — not APA — with EndNote and LaTeX style files on the Author Resource Center (检索于 2026-12-27；以官网为准). Copyediting polishes this; it does not replace it.
- **Optional elements.** Up to 8 Summary Points, up to 8 Future Issues, up to 20 defined terms, up to 10 annotated references, and sidebars of 50–200 words.
- **Disclosure (required).** Every author signs a **disclosure-of-bias form after acceptance**, covering interests including funding and grants from the past three years; it becomes the published disclosure statement. The author handbook also asks you to flag financial interests at submission. Funding that is not a conflict goes in Acknowledgments (检索于 2026-12-27；以官网为准).
- **Author contributions.** The submitting author indicates each author's contribution areas during submission.
- **Generative AI.** AI may query completeness or improve readability, but must **not** replace the authors in producing the outline or first draft, text or figures. **Any** use must be noted in **Acknowledgments** (and in the caption of an AI-made figure). Every submitted article is run through an AI-text detector and iThenticate (检索于 2026-12-27；以官网为准).
- **Transparency of the review itself.** A pure review reports no new data; the obligation bites on the **documented search** (from `arpsych-literature-synthesis`) and on **any meta-analysis** the review contributes — where that applies, Annual Reviews asks for a data-availability statement and deposit under FAIR principles (检索于 2026-12-27；以官网为准).
- **Figures / permissions.** Separate, editable, high-resolution files, plus one PDF with all figures. Obtain permission for any reproduced/adapted exhibit, and pay any fee, **before submitting** (检索于 2026-12-27；以官网为准).
- **Preprints.** You may post a preprint or accepted manuscript with the required acknowledgment wording, but not the typeset proof. Avoid citing non-peer-reviewed work; label it as unpublished if you must.

## Preflight checklist

### Article & files
- [ ] This is a **commissioned/invited** article delivered in the invited workflow (not a cold submission)
- [ ] Manuscript within the **assigned length** (figures and tables included)
- [ ] Double-spaced, 12-point; references complete, accurate, in Annual Reviews Harvard style, and within the Production Editor's maximum
- [ ] Title page: title, complete author affiliations and e-mails; up to 6 keywords; review-style abstract of at most 150 words
- [ ] Figures meet current specs; reproduced exhibits have permission and attribution

### Transparency
- [ ] Search account documented (databases, terms, dates, in/out) — near-PRISMA where applicable
- [ ] Any meta-analysis: effect data + code reproducible and depositable (repository DOI)

### Declarations
- [ ] Conflict-of-interest / potential-bias disclosure prepared per Annual Reviews policy
- [ ] Funding sources stated
- [ ] AI not listed as an author; any AI use noted in Acknowledgments; no AI-generated outline or first draft

### Volatile re-confirms
- [ ] Assigned length, current reference style, figure specs, disclosure format, S2O/OA status — re-checked on the Annual Reviews author pages (检索于 2026-12-27)

## Automated preflight (run this first)

Before working through this checklist by hand, run the repository's deterministic preflight
on the actual file (`.tex`, `.md`, `.docx` or `.pdf`):

```bash
python3 tools/preflight.py paper.pdf --venue annual-review-of-psychology-skills   # from a clone of the AJS repository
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

- Treating ARPsych like a journal with a cold-submission portal — it is invited; deliver through the commissioned workflow
- Treating S2O open access as a pay-to-publish APC (it is not author-funded under S2O)
- Over-running the assigned length or omitting figures/tables from the length count
- Omitting the conflict-of-interest / bias disclosure Annual Reviews requires
- Asserting a length limit, fee, or editor name from memory rather than the live author pages
- Delivering a meta-analysis with no reproducible data/code, or a review with no documented search

## Output format

```text
【Article type】commissioned/invited review (not cold submission)? Y/N
【Length】within the assigned length (figures/tables included)? Y/N
【Manuscript prep】double-spaced 12pt; references complete + accurate + Harvard style? Y/N
【Abstract + front matter】review-style abstract ≤ 150 words, ≤ 6 keywords, affiliations? Y/N
【Transparency】search documented; meta-analysis (if any) reproducible? Y/N
【Disclosure】COI / bias disclosure + funding prepared; AI use acknowledged? Y/N
【Figures】specs met; permissions secured? Y/N
【Volatile re-confirms】length / style / OA / disclosure checked on Annual Reviews pages? Y/N
【Next step】deliver to Annual Reviews → arpsych-revision when the editor/peer-review letter arrives
```

## Supplementary resources

- [`templates/checklist.md`](templates/checklist.md) — submission self-check
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — official Annual Reviews URLs and volatile facts
