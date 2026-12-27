---
name: genome-biology
description: Use when targeting Genome Biology or deciding whether a genomics or computational biology manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Genome Biology (genome-biology)

## Journal positioning

Genome Biology, published by BioMed Central (Springer Nature), is a leading open-access journal at the intersection of genomics, computational biology, and quantitative biological methods. It specializes in studies that combine large-scale genomic or epigenomic data with new computational tools, statistical frameworks, or biological insights, and is notable for its software- and benchmark-friendly editorial policy. The readership spans computational biologists, functional genomicists, bioinformaticians, and experimental biologists who use large-scale sequencing approaches. Papers are judged on whether they deliver both a methodological or analytical advance and meaningful biological insight; pure software papers are also publishable when rigorously benchmarked. This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on Springer Nature Link, where BMC journals including Genome Biology have moved (link.springer.com/journal/13059; formerly genomebiology.biomedcentral.com).

## When to trigger

- The author names Genome Biology as the target venue.
- A manuscript describes a new genomics method, software tool, or computational pipeline alongside biological validation.
- A large-scale functional genomics, epigenomics, or transcriptomics study needs a venue that rewards both analytical rigor and biological interpretation.
- The author needs Genome Biology's desk-reject risks, software/data standards, and a credible alternative routing.

## Scope & topic fit

- New computational methods for genome analysis: variant calling, genome assembly, epigenome profiling, single-cell data analysis, multi-omics integration.
- Functional genomics: large-scale CRISPR screens, regulatory element mapping, chromatin organization, gene regulation mechanisms at genome scale.
- Epigenomics: DNA methylation, histone modification landscapes, 3D genome organization with functional insight.
- Single-cell genomics: new methods for cell-type classification, trajectory inference, doublet detection, or spatially resolved transcriptomics analysis.
- Comparative genomics and population genomics when the primary advance is analytical or delivers broad biological inference.
- Benchmark studies: systematic, independent comparisons of existing tools are explicitly welcomed and peer-reviewed as primary contributions.

## Method & evidence bar

- Software and methods papers must be benchmarked against existing tools on publicly available or shared datasets; performance claims require quantitative comparison.
- Biological validation of computational findings is expected: a new method should demonstrate non-trivial biological discovery on real data, not only synthetic benchmarks.
- Code must be open-source, version-controlled (GitHub or equivalent), and deposited with a persistent identifier (Zenodo); Docker/Singularity containers encouraged for reproducibility.
- All genomic data must be deposited in appropriate public repositories (GEO, SRA, ENA, ArrayExpress, ENCODE portals) prior to publication.
- Statistical rigor: multiple-testing correction, robust cross-validation, and honest reporting of failure modes are expected, especially for methods papers.

## Structure & house style

- Research, Method, and Software articles each have their own format page — verify current article-type definitions; Research articles take a structured abstract (Background / Results / Conclusions).
- Software articles are a recognized article type with specific requirements: the code must be open-source, documented, installable, and the paper must describe usage and benchmarking clearly.
- Data availability statements must include specific accession numbers for all deposited datasets; "available upon request" is not acceptable.
- Code availability statements must include a direct link to a public repository (GitHub/Zenodo) with the version used for publication.
- Figures for genomics papers should include genome-browser tracks, heatmaps, or quantitative comparisons — raw sequencing data visualization without analysis does not constitute a figure.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://link.springer.com/journal/13059/submission-guidelines (live page returned 503 on 2026-12-27; read as the archive snapshot of 2025-11-30, with the Research and Brief report pages as archive snapshots of the old BMC site, 2025-10-31 and 2025-11-22).
- Verified essentials, as of those dates:
  - Single-anonymous peer review (reviewers see author names).
  - Research article: structured abstract of at most 250 words. Brief report: unstructured abstract of at most 100 words, about 1,000–1,500 words of text, at most 2 figures or tables.
  - "Availability of data and materials" section required; for software it lists the project home page, archived version with DOI (e.g. Zenodo), operating system, language, and license.
  - Fully open access; APC in the 2025-11-30 snapshot was £3,690 / $5,490 / €4,490 (Short or Brief report £2,775 / $4,130 / €3,370), and discretionary waivers must be requested at submission. Re-check the current amount.
- Re-check article-type options (Research, Method, Software, Database, Brief report, Short report, Review, Correspondence, Matters Arising) and their respective scope and format requirements.
- Confirm data deposition: all sequencing data to GEO/SRA/ENA with accession numbers; processed data and tables as supplementary.
- Verify code/software deposition: open-source license, GitHub repository, Zenodo DOI for the version of record.
- Check reporting standards: MINSEQE for sequencing experiments, MIAME for microarray data, or relevant community standards.
- Confirm open-access licensing (CC BY or CC BY-NC-ND), article processing charge or waiver eligibility, competing-interests and AI-use disclosure.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the computational/methodological advance and the biological insight it enables — both must be present.
- [ ] The software or pipeline is publicly available with an open-source license, documentation, and a persistent Zenodo DOI.
- [ ] All genomic/sequencing data are deposited with accession numbers confirmed; processed data and count matrices included as supplementary.
- [ ] Benchmarking against existing tools uses fair, publicly available comparison datasets; failure modes are honestly reported.
- [ ] Statistical multiple-testing correction and cross-validation strategy are described explicitly.

## Common desk-reject triggers

- Software or method presented without biological validation or without benchmark comparison against existing tools.
- Genomic data not deposited or without confirmed accession numbers at submission.
- Code not publicly available at the time of submission (proprietary, "available upon request," or behind a registration wall).
- Large-scale genomics studies that are primarily descriptive catalogues without new analytical framework or mechanistic interpretation.
- Scope more appropriate for a clinical genomics or translational journal (e.g., variant association without methodological novelty).

## Re-routing decision

- Broader biological significance beyond genomics → `plos-biology` or `elife`.
- Genetics/genomics with population-scale or GWAS-to-mechanism framing → `nature-genetics`.
- Focused molecular biology mechanism → `molecular-cell` or `the-embo-journal`.
- Computational/statistical methods with broader biological or mathematical scope → PLOS Computational Biology or Bioinformatics (OUP).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Genome Biology
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the computational advance + biological validation clear Genome Biology's dual bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / data deposition / code repository / benchmarking / reporting standard / APC>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
