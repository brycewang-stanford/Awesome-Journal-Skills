---
name: plos-biology
description: Use when targeting PLOS Biology (PLOS Biol) or deciding whether a general biology manuscript fits this open-access venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, transparency culture, official-submission re-check, and desk-reject heuristics.
---

# PLOS Biology (plos-biology)

## Journal positioning

PLOS Biology is the flagship journal of the Public Library of Science (PLOS) and one of the most prominent fully open-access journals in general biology. It publishes significant, rigorous advances across the biological sciences — from cell and molecular biology to ecology, evolution, neuroscience, and systems biology — judged on significance, originality, and relevance as well as scientific rigor, with a strong editorial culture around data sharing, reporting transparency, and methods reproducibility. The readership is the broad biological research community, and the journal's open-access mandate means papers are accessible worldwide without institutional subscription. This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on journals.plos.org/plosbiology.

## When to trigger

- The author names PLOS Biology or PLOS Biol as the target venue.
- A manuscript has clear biological significance but benefits from an open-access outlet with strong transparency and data-sharing norms.
- A manuscript spans multiple biological disciplines or uses computational/quantitative methods alongside experimental data.
- The author needs PLOS Biology's desk-reject risks, reporting-guideline expectations, and a credible routing alternative.

## Scope & topic fit

- Cell and molecular biology, genetics, genomics, and systems biology with clear mechanistic or conceptual insight.
- Evolutionary biology, ecology, and organismal biology — PLOS Biology publishes both fundamental and quantitative ecological work.
- Neuroscience and computational neuroscience at the level of significant biological insight.
- Methods and resources are published when the new tool, dataset, or approach offers clear and broadly applicable biological utility.
- Interdisciplinary work bridging quantitative/computational approaches with experimental biology is well-suited.
- Research types beyond the Research Article: Short Reports (3-4 figures or fewer), Discovery Reports, Update Articles, Methods and Resources, Meta-Research, and Preregistered Research Articles.
- Magazine articles (Essays, Reviews, Unsolved Mysteries, Perspectives, Community Pages, and others) are mostly commissioned, but some unsolicited pieces are published: email a presubmission enquiry first. Unsolicited Primers are not considered.

## Method & evidence bar

- Significance bar is high: a paper must represent a substantial advance in understanding, not merely an incremental addition to an existing paradigm.
- Data availability is non-negotiable: underlying data for all figures must be deposited in a public repository or provided as supporting files; PLOS checks for a data availability statement at full submission, before peer review.
- Reporting guidelines must be applied: CONSORT for randomized trials, STROBE for epidemiological studies, PRISMA for systematic reviews, and STARD for diagnostic accuracy; upload the relevant checklist as supporting information. PLOS also endorses the MDAR framework for life-science work and encourages ARRIVE for vertebrate and cephalopod studies (https://journals.plos.org/plosbiology/s/animal-research).
- Statistical reporting: exact p-values (for values of 0.001 or more), effect sizes and confidence intervals where appropriate, and how sample sizes were determined.
- Where software is central to the paper, its source code must be openly available under a suitable license in an open archive; for other papers, sharing code is encouraged. Deposit analysis scripts in Zenodo, GitHub, or equivalent.

## Structure & house style

- Research articles run Abstract, Introduction, Results, Discussion, Materials and Methods, with a single-paragraph abstract that carries no headers or citations. Unlike some other PLOS journals, PLOS Biology's current guidelines do not ask for an Author Summary.
- Initial submission is format-free: a PDF of the manuscript, a cover letter, and supporting information.
- All numerical values used to generate graphs must be provided, in a repository or as supporting information.
- Supporting information (supplemental figures, tables, methods) is hosted alongside the paper under the same open-access license.
- Review is single-anonymized by default; authors may opt to publish the peer-review history, and reviewers may choose to sign.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://journals.plos.org/plosbiology/s/submission-guidelines (read 2026-12-27; article types at https://journals.plos.org/plosbiology/s/what-we-publish).
- Verified essentials, as of that date:
  - No limit on manuscript length or number of figures, and no abstract word limit stated; title at most 250 characters, short title 70; cover letter at most 600 words.
  - Corresponding author's ORCID iD at submission. Data availability, funding, and competing-interest statements are entered in the system, and funding stays out of the manuscript file. AI use beyond language editing is disclosed in the article.
  - Fees follow PLOS's Community Action Publishing model: none if the institution is a member, otherwise USD 5,500 for a Research Article or Short Report, 4,675 for a Discovery Report, 3,150 for an Update Article (https://plos.org/fees/, archive snapshot of 2026-12-21; the rate in force on the submission date applies).
- Re-check required reporting checklists (CONSORT, STROBE, PRISMA, or equivalent) and confirm all applicable guidelines have been completed and attached.
- Confirm data availability statement and deposition: all primary data underlying figures must be accessible; repository deposition (Zenodo, Dryad, GEO, SRA, etc.) is strongly recommended, and supporting-information files are also accepted.
- Re-check code availability: software central to the paper needs an open archive and an open-source license.
- Confirm whether the institution is a Community Action Publishing member, or fee-assistance eligibility.
- Check the competing-interests policy and preprint posting policy (PLOS actively supports preprints).
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence articulating why this paper advances biological understanding for the broad PLOS Biology readership, not only for specialists in one subfield.
- [ ] The cover letter (600 words at most) answers the guideline's questions, including significance for the field and for the broader community.
- [ ] All primary data are deposited or ready for deposition; source data files are prepared for each quantitative figure.
- [ ] Applicable reporting guidelines (ARRIVE, CONSORT, etc.) have been completed and the checklist is ready to attach.
- [ ] Code and computational workflows are in a public repository with documentation sufficient for reproduction.

## Common desk-reject triggers

- Insufficient significance: incremental advances that refine an established finding without conceptual or mechanistic novelty. Being second is not itself a bar: work that confirms, replicates, or extends a significant advance can be submitted up to six months after that paper appeared, if it is at least as rigorous (https://journals.plos.org/plosbiology/s/journal-information).
- Missing or incomplete data availability — journal staff check for the statement at full submission and may return the manuscript.
- Required reporting checklist absent or incomplete for clinical studies, epidemiology, or systematic reviews.
- Manuscripts framed as clinical research without appropriate reporting compliance (CONSORT, trial registration).
- Reviews or opinion pieces submitted without a presubmission enquiry — most magazine content is commissioned, though some unsolicited pieces are published.

## Re-routing decision

- Flagship-level conceptual advance → `nature`, `science`, `cell`, or `pnas`.
- Prefer eLife's Reviewed-Preprint model and public reviews → `elife`.
- Genomics and computational biology are the primary focus → `genome-biology`.
- Clinical/translational emphasis → `plos-medicine` or `nature-medicine`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] PLOS Biology
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the advance and evidence clear PLOS Biology's significance and transparency bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <reporting checklist / data deposition / code availability / article type / publication fee / ethics>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
