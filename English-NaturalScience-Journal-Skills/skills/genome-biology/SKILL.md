---
name: genome-biology
description: Use when targeting Genome Biology or deciding whether a genomics or computational biology manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Genome Biology (genome-biology)

## Journal positioning

Genome Biology, published by BioMed Central (Springer Nature), is a leading open-access journal at the intersection of genomics, computational biology, and quantitative biological methods. It covers all areas of biology and biomedicine studied from a genomic or post-genomic perspective, including clinical genomics, and publishes new methods and software alongside research. The readership spans computational biologists, functional genomicists, bioinformaticians, and experimental biologists who use large-scale sequencing approaches. Research articles are judged on soundness, advance over previous studies, and interest; Method and Software articles must show a clear advance over the state of the art side by side, and need not provide new biological insight. This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on Springer Nature Link, where BMC journals including Genome Biology have moved (link.springer.com/journal/13059; formerly genomebiology.biomedcentral.com).

## When to trigger

- The author names Genome Biology as the target venue.
- A manuscript describes a new genomics method, software tool, or computational pipeline and compares it with existing tools.
- A large-scale functional genomics, epigenomics, or transcriptomics study needs a venue that rewards both analytical rigor and biological interpretation.
- The author needs Genome Biology's desk-reject risks, software/data standards, and a credible alternative routing.

## Scope & topic fit

- New computational methods for genome analysis: variant calling, genome assembly, epigenome profiling, single-cell data analysis, multi-omics integration.
- Functional genomics: large-scale CRISPR screens, regulatory element mapping, chromatin organization, gene regulation mechanisms at genome scale.
- Epigenomics: DNA methylation, histone modification landscapes, 3D genome organization with functional insight.
- Single-cell genomics: new methods for cell-type classification, trajectory inference, doublet detection, or spatially resolved transcriptomics analysis.
- Comparative genomics, population genomics, genomics of disease, and clinical genomics when the result is a substantial advance of wide interest.
- Benchmark studies: systematic, independent comparisons of existing tools.

## Method & evidence bar

- Software and methods papers must be benchmarked against existing tools on publicly available or shared datasets; performance claims require quantitative comparison.
- A computational method should be benchmarked on data with a known ground truth where possible and shown to be useful on real data; new biological insight is not required of a Method or Software article but helps to show its utility.
- Source code for a Method or Software article must be in a public repository under an OSI-compliant license, with the described version archived under a DOI (e.g. Zenodo); a Docker/Singularity container helps reproducibility but is not a stated requirement.
- All genomic data must be deposited in appropriate public repositories (GEO, SRA, ENA, ArrayExpress, ENCODE portals) before peer review; reviewer access tokens are allowed at first submission, but the data must be public before acceptance.
- Statistical rigor: multiple-testing correction, robust cross-validation, and honest reporting of failure modes are expected, especially for methods papers.

## Structure & house style

- Research, Method, and Software articles each have their own format page — verify current article-type definitions; Research articles take a structured abstract (Background / Results / Conclusions), while Method and Software articles take an unstructured one of at most 100 words.
- Software articles are a recognized article type with specific requirements: the code must be open-source, documented, installable, and the paper must describe usage and benchmarking clearly.
- Data availability statements must include specific accession numbers for all deposited datasets; if legal or ethical reasons prevent deposit, say so there, subject to editor approval.
- Code availability statements must include a direct link to a public repository (GitHub/Zenodo) with the version used for publication.
- Figures for genomics papers should include genome-browser tracks, heatmaps, or quantitative comparisons — avoid showing raw sequencing data without analysis.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://link.springer.com/journal/13059/submission-guidelines (live page returned 503 on 2026-12-27; read as the archive snapshot of 2025-11-30, with the Research and Brief report pages as archive snapshots of the old BMC site, 2025-10-31 and 2025-11-22, and the Method and Software pages as snapshots of 2025-07-14).
- Verified essentials, as of those dates:
  - Single-anonymous peer review (reviewers see author names); the About page (archive snapshot of 2025-11-15) says the reviewer reports are published with the article.
  - Research article: structured abstract of at most 250 words. Brief report: unstructured abstract of at most 100 words, about 1,000–1,500 words of text, at most 2 figures or tables.
  - "Availability of data and materials" section required; for software it lists the project home page, archived version with DOI (e.g. Zenodo), operating system, language, and license.
  - Fully open access; APC in the 2025-11-30 snapshot was £3,690 / $5,490 / €4,490 (Short or Brief report £2,775 / $4,130 / €3,370), and discretionary waivers must be requested at submission. The publisher's 2026 fully open access price list (linked from https://www.springernature.com/gp/open-science/journals-books/journals; archive copy, "APCs correct as of April 2026") gives £3,790 / $5,690 / €4,690. Re-check the current amount.
- Re-check article-type options (Research, Method, Software, Database, Brief report, Short report, Review, Correspondence, Matters Arising) and their respective scope and format requirements.
- Confirm data deposition: all sequencing data to GEO/SRA/ENA with accession numbers; processed data and tables as supplementary.
- Verify code/software deposition: open-source license, GitHub repository, Zenodo DOI for the version of record.
- Check reporting standards: MINSEQE for sequencing experiments, MIAME for microarray data, or relevant community standards.
- Confirm open-access licensing (CC BY or CC BY-NC-ND), article processing charge or waiver eligibility, competing-interests and AI-use disclosure.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the advance: the biological insight for a Research article, or the improvement over existing tools for a Method or Software article.
- [ ] The software or pipeline is publicly available with an open-source license, documentation, and a persistent Zenodo DOI.
- [ ] All genomic/sequencing data are deposited with accession numbers confirmed; processed data and count matrices included as supplementary.
- [ ] Benchmarking against existing tools uses fair, publicly available comparison datasets; failure modes are honestly reported.
- [ ] Statistical multiple-testing correction and cross-validation strategy are described explicitly.

## Common desk-reject triggers

- Software or method presented without a side-by-side comparison against existing tools or without a demonstration on real data.
- Genomic data not deposited at submission, or deposited privately without a reviewer access link.
- Custom code not made available to editors and reviewers at submission; for a Method or Software article, no public repository.
- Large-scale genomics studies that are primarily descriptive catalogues without new analytical framework or mechanistic interpretation.
- A clinical or disease genomics study of narrow interest (e.g., a single variant association) without a substantial advance.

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
[Method/evidence] <does the biological advance (Research) or the side-by-side improvement over existing tools (Method/Software) clear Genome Biology's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / data deposition / code repository / benchmarking / reporting standard / APC>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
