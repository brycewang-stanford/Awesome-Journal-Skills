---
name: nature-genetics
description: Use when targeting Nature Genetics or deciding whether a genetics/genomics manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Nature Genetics (nature-genetics)

## Journal positioning

Nature Genetics is the Nature Portfolio's flagship genetics and genomics journal, publishing studies that advance understanding of the genetic basis of biological processes or disease — either through population-scale genomic discovery (GWAS, whole-genome sequencing, multi-ancestry analyses) or through functional genomics that mechanistically interprets genetic variation. Its aims page covers human and plant traits and other model organisms, not only human disease. As a working bar, aim for a genomic or genetic discovery that is either exceptionally large in scale and rigorously interpreted, or paired with functional mechanistic follow-through that converts a statistical association into biological insight. The readership spans geneticists, genomicists, computational biologists, and disease biologists.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Nature Portfolio site or submission system.

## When to trigger

- The author names Nature Genetics as the target venue.
- A GWAS, multi-ancestry genomics, or large-scale sequencing study is assessing whether its scale and biological interpretation meet the bar.
- A functional genomics study (CRISPR screens, eQTL mapping, chromatin architecture, regulatory element dissection) needs to assess its significance level.
- The author is choosing between Nature Genetics, American Journal of Human Genetics, or a disease-specific journal.

## Scope & topic fit

- Population genetics and complex trait genomics: large-scale GWAS, multi-ancestry meta-analyses, polygenic architecture, heritability partitioning — when the biological interpretation is substantive, not merely incremental.
- Functional genomics and gene regulation: eQTL, sQTL, chromatin accessibility, 3D genome organization, regulatory element function — interpreted mechanistically or in disease context.
- Rare-variant discovery in cohorts or families: Mendelian disease gene identification or de novo variant studies when the biology is novel and the phenotyping is rigorous.
- Somatic genetics and cancer genomics: mutational signatures, driver gene discovery, clonal dynamics — at population or multi-tumor scale.
- Single-cell genomics applied to genetic or epigenomic questions: cell-type-specific eQTLs, single-cell ATAC-seq in genetic context — when the genetic question drives the analysis.
- Plant, agricultural, and model-organism genetics and genomics — in the stated scope alongside human work.
- Evolutionary and population genetics: demographic inference, selection scans, admixture — when the finding reframes human or organismal genetic history significantly.

## Method & evidence bar

- Scale is a distinguishing feature: GWAS and multi-ancestry studies must be sufficiently powered and must go beyond listing loci to interpreting functional and biological mechanisms.
- Functional follow-through is increasingly expected: statistical genomic discoveries should be accompanied by experimental validation (reporter assays, allele-specific expression, CRISPR perturbation, animal model) or by strong computational evidence linking variants to regulatory mechanism.
- Computational methods and statistical rigor: appropriate multiple-testing correction (genome-wide significance thresholds), LD score regression, conditional analyses, and fine-mapping; inflated signals must be addressed.
- Diversity and ancestry (human studies): prefer multi-ancestry analyses; single-ancestry studies should justify scope and acknowledge limitations.
- Data sharing: GWAS summary statistics, individual-level data access agreements, and code deposition are expected; Nature Portfolio reporting summary required.
- Reproducibility: replication cohorts or independent functional validation strengthens genomic discovery claims.

## Structure & house style

- Nature Portfolio format: unstructured abstract (up to 150 words for an Article); main text with no mandatory STAR Methods equivalent, but Methods section must be complete and well-organized.
- Extended Data figures (up to 10 typically; re-check current limit) carry additional analyses; Supplementary Information carries large tables, code, and extended methods.
- Nature reporting summary required for life-science research; covers study design, statistics, data sharing, and field-specific reporting.
- Titles should be informative and accessible to a broad genetics audience; avoid highly technical jargon.
- The introduction establishes the genetic question and its significance; the contribution is stated explicitly and distinguished from previous GWAS or functional genomics studies.
- Data/code availability statement required; summary statistics should be deposited to GWAS Catalog or equivalent.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.nature.com/ng/submission-guidelines (hub) and https://www.nature.com/ng/content (content types). nature.com returned HTTP 503 on 2026-12-27, so the content-types page was read that day as an archive snapshot of 2026-11-25.
- Verified essentials, as of that snapshot:
  - Article: main text up to 4,000 words (excluding abstract, Methods, references, and legends); unreferenced abstract up to 150 words; up to 8 display items; about 50 references.
  - Letter: up to 2,000 words after a referenced opening paragraph of up to 150 words, 6 display items. Analysis: up to 3,000 words, 6 display items. Brief Communication: 1,000–1,500 words including abstract, references, and legends, 2 display items. Technical Report (an influential new technique): Article-like, 5–8 display items.
  - Hybrid journal: subscription route or gold open access. The publisher's 2026 hybrid price list (linked from https://www.springernature.com/gp/open-science/journals-books/journals; archive copy, "APCs correct as of April 2026") gives GBP 9,390 / USD 12,850 / EUR 10,850. A separate 2027 list exists but could not be opened, so check https://www.nature.com/ng/submission-guidelines/publishing-options for the current figure. Reviews and other non-primary types are subscription-only.
  - Nature Portfolio policy (https://www.nature.com/nature-portfolio/editorial-policies/reporting-standards, snapshot 2026-12-22; https://www.nature.com/nature-portfolio/editorial-policies/ai, snapshot 2026-12-03): every original-research paper needs a data availability statement, and a code availability statement if custom code is central; a Reporting Summary is required; AI use beyond light language polishing or formatting help must be disclosed (extensive copy editing or writing support counts).
- Re-check the Extended Data limit, which the content-types page does not give.
- Confirm Nature reporting summary requirements and any genetics-specific checklists (e.g., ARRIVE for animal studies, human-subjects consent).
- Re-check data availability requirements: GWAS Catalog deposition, SRA/dbGaP for raw sequencing, code on GitHub/Zenodo.
- Verify competing-interests, funding, and AI-use disclosure requirements.
- Confirm preprint policy and open-access/APC options.
- For human studies, re-check the current multi-ancestry and diversity reporting expectations.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the genetic or genomic principle established and its significance beyond the immediate trait or disease.
- [ ] The advance goes beyond locus discovery: functional or mechanistic interpretation is substantive.
- [ ] For human studies, multi-ancestry representation and population diversity are addressed in the study design and limitations.
- [ ] Multiple-testing, LD, and confounding are handled appropriately; genome-wide significance thresholds are applied.
- [ ] GWAS summary statistics or equivalent data are ready for deposition; code is documented and deposited.
- [ ] Nature reporting summary is prepared; data/code availability statement is complete.

## Common desk-reject triggers

- A single-ancestry GWAS that identifies loci already known or trivially close to known signals, with no functional interpretation.
- Functional genomics study (chromatin, eQTL) without a clear genetic question or disease connection and insufficient scale for Nature Genetics significance.
- Computational genomics tool paper with only an incremental method advance — an influential new technique can go in as a Technical Report; otherwise `nature-methods` or `genome-biology`.
- Clinical genetics study (variant classification, population prevalence of a Mendelian condition) below the discovery significance threshold — better suited to American Journal of Human Genetics or Genetics in Medicine.
- Analyses with inflated genomic signals (lambda inflation unaddressed), inadequate multiple-testing correction, or missing replication in independent cohorts.

## Re-routing decision

- Strong genetic discovery in a specific disease area with clinical implications → `nature-medicine` (if translational impact is primary) or a disease-specific journal.
- Excellent functional genomics or gene-regulation study → `nature-cell-biology` (if cell biology is primary) or `molecular-cell` (if molecular mechanism dominates).
- Large-scale genomics below Nature Genetics significance → `nature-communications`, `genome-biology`, or PLOS Genetics.
- Methods-first genomics tool with biological application → `nature-methods` or `genome-biology`.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Nature Genetics
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the scale + functional interpretation clear Nature Genetics's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / Extended Data limit / reporting summary / GWAS Catalog deposition / ethics / disclosure>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
