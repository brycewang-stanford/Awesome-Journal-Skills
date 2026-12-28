---
name: nature-methods
description: Use when targeting Nature Methods or deciding whether a methods/tools manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Nature Methods (nature-methods)

## Journal positioning

Nature Methods is the Nature Portfolio's dedicated venue for new methods, approaches, and technologies in the life sciences and related disciplines, with the distinguishing requirement that a published method must be generalizable — applicable by other researchers to their own biological questions — and thoroughly benchmarked against alternatives. Its aims page asks for novel methods and significant improvements to established techniques, so an incremental improvement is a poor fit; what wins is a genuinely new capability or a significant improvement to an established technique that opens new experiments. The readership is broadly all life scientists who need to understand and adopt new tools, making technical clarity and honest benchmarking as important as scientific novelty.

This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the Nature Portfolio site or submission system.

## When to trigger

- The author names Nature Methods as the target venue.
- A new method, computational tool, or technology platform is being submitted and the author is choosing between Nature Methods, Nature Biotechnology, Genome Biology, or Bioinformatics.
- A biological study whose primary advance is a new analytical or experimental tool needs to assess whether the method's generalizability and benchmarking meet the bar.
- The author needs Nature Methods' specific desk-reject triggers and re-routing options.

## Scope & topic fit

- New experimental techniques in imaging, sequencing, proteomics, metabolomics, structural biology, or single-cell analysis — when the method enables previously impossible or substantially more efficient experiments.
- Computational and statistical methods for biology: new algorithms for sequence analysis, spatial transcriptomics, protein structure prediction, variant calling, or multi-omics integration — when rigorously benchmarked.
- Synthetic-biology and genome-engineering tools: new CRISPR variants, base editors, prime editors, or delivery systems — when generalizability and performance are demonstrated at method level.
- Microscopy and biophysical methods: super-resolution, live-cell imaging, cryo-EM workflows, single-molecule techniques — when the methodological advance is the contribution.
- Organoid, organ-on-chip, or model-system methods when the platform itself (not only its biological application) is the advance.
- Data analysis pipelines and benchmarking studies for widely used method classes — when the result changes best practices across the community.

## Method & evidence bar

- Generalizability is the primary test: the method must be demonstrated to work on multiple biological systems or datasets, not just the authors' system of development.
- Benchmarking against the current best alternatives is mandatory, using objective performance metrics; claims of superiority must be supported by head-to-head comparison on the same datasets or experimental conditions.
- Biological application is required: a method must demonstrate what new biology it enables or what question it answers; a pure engineering advance without biological demonstration does not qualify.
- Code or protocols for methods that generate data must be made fully available; software tools must be well-documented, installable, and actively maintainable.
- Usability matters: the aims page stresses immediate practical relevance, so show that other labs can actually adopt the tool; inaccessible instruments or reagents requiring specialized infrastructure weaken the case.
- Reproducibility reporting: Nature reporting summary required; reagents and protocols should be described in sufficient detail for independent replication.

## Structure & house style

- Original research appears as Articles, Brief Communications, Resources, Analyses (performance comparisons of established methods), and Registered Reports (pre-registered comparisons; not for method development).
- Nature Portfolio format: unstructured abstract; main text followed by Methods section; Extended Data figures (up to current limit) for additional benchmarking; Supplementary Information for large datasets, code, and extended protocols.
- Nature reporting summary required; methods-specific checklists (e.g., ARRIVE for animal-based validation, human-subjects for clinical data) where applicable.
- The introduction must establish the biological problem the method solves and why existing approaches are insufficient; avoid leading with engineering specifications.
- Results should be organized as: (1) method concept and design, (2) performance validation, (3) benchmarking against alternatives, (4) biological demonstration.
- Figures should include performance metrics with error bars, representative data showing the biological application, and honest failure-mode analysis.
- Code deposited in a public repository (GitHub, Zenodo); a stable versioned release should accompany submission; protocols deposited to protocols.io where appropriate.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://www.nature.com/nmeth/submission-guidelines (hub) and https://www.nature.com/nmeth/content (content types). nature.com returned HTTP 503 on 2026-12-27, so the content-types page was read that day as an archive snapshot of 2026-03-14.
- Verified essentials, as of that snapshot:
  - Article, Resource, and Analysis: main text 3,000 words, up to 5,000 at the editor's discretion (excluding abstract, Methods, references, and legends); unreferenced abstract up to 150 words; up to 6 display items; about 50 references.
  - Brief Communication: 1,200 words, up to 1,600 at the editor's discretion (including abstract, references, and legends); abstract up to 70 words; 2 display items; about 20 references.
  - Hybrid journal: subscription route or gold open access. The publisher's 2026 hybrid price list (linked from https://www.springernature.com/gp/open-science/journals-books/journals; archive copy, "APCs correct as of April 2026") gives GBP 9,390 / USD 12,850 / EUR 10,850. A separate 2027 list exists but could not be opened, so check https://www.nature.com/nmeth/submission-guidelines/publishing-options for the current figure. Reviews and other non-primary types are subscription-only.
  - Nature Portfolio policy (https://www.nature.com/nature-portfolio/editorial-policies/reporting-standards, snapshot 2026-12-22; https://www.nature.com/nature-portfolio/editorial-policies/ai, snapshot 2026-12-03): every original-research paper needs a data availability statement, and a code availability statement if custom code is central; a Reporting Summary is required; AI use beyond light language polishing or formatting help must be disclosed (extensive copy editing or writing support counts).
- Re-check the Extended Data limit, which the content-types page does not give.
- Confirm Nature reporting summary requirements and any field-specific checklists.
- Re-check code/software deposition and documentation standards (README, installation, example data).
- Verify data availability: raw benchmarking data, test datasets, and protocol deposition requirements.
- Re-check competing-interests (particularly tool-commercialization disclosures), funding, and AI-use disclosure requirements.
- Confirm preprint policy.
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating what new experimental or analytical capability this method provides that was previously impossible or substantially impractical.
- [ ] Benchmarking against the current best alternatives is complete, objective, and uses the same evaluation conditions.
- [ ] The method is demonstrated in at least two biological contexts or datasets to establish generalizability.
- [ ] Code or protocols are fully documented, deposited, and independently installable/reproducible.
- [ ] Nature reporting summary is prepared; biological application data show what new biology the method enables.
- [ ] Usability for a typical lab — reagent access, computational requirements — is honestly assessed.

## Common desk-reject triggers

- A method demonstrated only on the authors' own biological system with no generalizability evidence.
- Incremental improvement over an existing method — faster by 10%, slightly better sensitivity — without a step-change in capability or a qualitatively new application.
- A computational tool paper without rigorous benchmarking against current alternatives on publicly available datasets.
- A method paper where the biological discovery, not the method, is the real advance — better submitted to the appropriate biology journal.
- Code is not released, is available only on reasonable request, or is undocumented and non-reproducible.

## Re-routing decision

- New method primarily enabling biotech/therapeutic applications → `nature-biotechnology` (broader applied-science scope, more tolerant of translational framing).
- Genomics/bioinformatics tool with strong biological application → `genome-biology` (OA, bioinformatics-friendly, benchmark papers welcome).
- Excellent method below Nature Methods significance or generalizability bar → `nature-communications`, Bioinformatics, or a specialty methods journal.
- New method for a specific biological field where the biology is the primary advance → the relevant biology journal (e.g., `neuron` for a neuroscience imaging technique).

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Nature Methods
[Topic tags] <2–3 closest topics>
[Method/evidence] <is the method generalizable, benchmarked, and enabling of new biology?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / Extended Data limit / reporting summary / code deposition / protocols / disclosure>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
