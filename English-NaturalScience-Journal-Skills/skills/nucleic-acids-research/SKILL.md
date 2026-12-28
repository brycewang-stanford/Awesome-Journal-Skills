---
name: nucleic-acids-research
description: Use when targeting Nucleic Acids Research (NAR) or deciding whether a nucleic-acid biology, database, or web-server manuscript fits this venue. Encodes the journal's fit, framing, method-and-evidence bar, house style, official-submission re-check, and desk-reject heuristics.
---

# Nucleic Acids Research (nucleic-acids-research)

## Journal positioning

Nucleic Acids Research is an Oxford University Press open-access journal covering the full breadth of nucleic-acid biology — DNA, RNA, and their interactions with proteins, small molecules, and cellular machinery — from biochemistry and structural biology through genomics and computational analysis. NAR is structurally unique in publishing two recurring special issues per year: the Database Issue (the first issue each year), which describes new and significantly updated databases and is by invitation after a pre-submission inquiry, and the Web Server Issue (July), covering freely available web-based tools and open only to authors whose proposal has been approved. These special issues operate under separate editorial criteria from the main research track. The readership spans molecular biologists, structural biochemists, genomicists, and bioinformaticians who share the common currency of nucleic-acid science. This skill is a **fit / venue-selection / re-framing** tool. It does not replace the journal's current official submission guidelines. Before submitting, re-check the live author instructions on the NAR Oxford Academic site.

## When to trigger

- The author names NAR as the target for a nucleic-acid biology study, a new biological database, or a web-based analysis tool.
- A manuscript combines sequence analysis, structural data, or biochemical experiments on DNA/RNA with computational or bioinformatics methods.
- The author is deciding whether to submit to the Database Issue or the Web Server Issue versus the regular research track.
- The author needs NAR's scope limits and desk-reject triggers before submission, especially for borderline cases that are more genomic or protein-centered than nucleic-acid-centered.

## Scope & topic fit

- Biochemistry and structural biology of DNA replication, repair, recombination, and genome stability; RNA biogenesis, processing, and degradation mechanisms.
- Nucleic-acid–protein interactions: transcription factor binding, RNA-binding proteins, ribosomes, spliceosomes, helicases — structural and mechanistic.
- Non-coding RNA biology: regulatory mechanisms of lncRNAs, miRNAs, siRNAs, and other small RNAs, especially mechanism-oriented studies.
- Nucleic-acid–based methods and technologies: CRISPR tools, antisense oligonucleotides, aptamers, synthetic nucleic-acid systems.
- Computational genomics and sequence analysis methods with a clear nucleic-acid biology application: sequence alignment, genome annotation, epigenomics, transcriptomics, motif analysis.
- Database Issue: new databases or major updates to existing databases of high value to the biological community, not only nucleic-acid ones; a narrow topic, such as one protein family, must be shown to benefit NAR's wide readership. Must be publicly accessible.
- Web Server Issue: free-to-use web tools for DNA, RNA, and protein sequences or structures, high-throughput data, metagenomics, networks and pathways, biological text mining, synthetic biology, or visualization.

## Method & evidence bar

- Research articles must present a conceptual advance in nucleic-acid biology, not merely a new dataset or protocol without mechanistic or analytical insight.
- Biochemical and structural studies require standard validation: reproducibility across biological replicates, appropriate controls, deposition in public databases (GenBank, PDB, EMDB, GEO, SRA as appropriate).
- Computational methods must be benchmarked against existing tools on representative datasets; code and any required databases must be publicly available.
- Database Issue submissions: the database must be freely accessible on the web with no login or registration (the only exemption is legally protected individual human data), kept at the same URL for at least 5 years, and described with sufficient technical detail for independent re-use; content coverage and growth should be documented.
- Web Server Issue submissions: the tool must not require login, registration, or an email address, and guest logins are not approved (exception: servers handling sensitive human data); it must be maintained for at least five years and benchmarked or validated on real biological data.
- Reproducibility and open-data standards are integral to NAR's open-access ethos.

## Structure & house style

- The author guidelines list five paper types: standard research articles, Methods articles, Critical Reviews and Perspectives, Database articles, and Web Server articles. Breakthrough Articles appear as a site collection, not as a submission type in that list.
- Materials and Methods come before Results in all submission types, with essential procedures in the main text rather than the supplement.
- Text abstracts are a single paragraph, and a graphical abstract is required at initial submission; the opening sentences should state the biological question and the main finding, not background.
- Database and Web Server papers follow the special-issue template: motivation for the resource, technical implementation, example use cases, and comparison to related resources; availability and update frequency must be stated.
- Figures for computational tools should include performance benchmarks with real data, alongside illustrative examples.
- Supplementary data and code availability are expected; software must stay available for 5 years after publication, for example on GitHub, with the code also deposited in Zenodo or Figshare and its DOI given in the Data Availability statement at revision or acceptance.
- NAR is fully open access (Oxford Academic); authors must choose a Creative Commons licence.

## Official-submission checklist

- Before giving submission-ready advice, read `../../resources/source-basis.md` and `../../resources/official-source-map.md`; start from the official source anchors for this journal family, then cite the current journal-specific page you checked.
- Official author guidelines: https://academic.oup.com/nar/pages/author-guidelines (OUP refuses automated reads; read 2026-12-27 as an archive snapshot of 2026-05-20).
- Verified essentials, as of the snapshot date:
  - Single-anonymized review; abstract of one paragraph, at most 200 words, without URLs except in Database and Web Server papers, where the URL is required.
  - Data must be accessible at submission through a Data Availability statement; AI use is disclosed in the cover letter and in the Methods or Acknowledgements; name at least six suggested reviewers.
  - Fully open access with an open-access charge and no page or colour charges; a search rendering of the author guidelines on 2026-12-28 showed USD 3,992 for CC BY and CC BY-NC, undated, so confirm it live. Any word limit for research articles was not verified.
- Database Issue (https://academic.oup.com/nar/pages/Ms_Prep_Database, archive snapshot of 2025-11-17): inquiry to the Executive Editor by July 1; manuscripts from June 1, due August 15 for new databases and September 15 for updates; updates normally only after 18 months (ask the Executive Editor about anything sooner). Re-check the dates for the current cycle.
- Web Server Issue (https://academic.oup.com/nar/pages/Submission_Webserver, archive snapshot of 2026-12-06): since November 2026 proposals (one page at most) are accepted at any time; an approved manuscript is due 2 months after the approval email. Unapproved manuscripts are not reviewed, and updates of applications published within the last 2 years are not considered. Stand-alone command-line or graphical applications are also eligible if a container version is provided.
- Re-check article-type definitions, length and figure limits, abstract format, and open-access licence options (CC-BY is standard).
- Re-check data deposition requirements: sequence data (GenBank/SRA), structure data (PDB/EMDB), gene-expression data (GEO/ArrayExpress), etc., as appropriate.
- For Database/Web Server papers: confirm that the resource URL, availability statement, and update-frequency statements meet current editorial requirements.
- Confirm competing-interests, funding, and AI-use disclosures; re-check the current policy on preprint compatibility (bioRxiv posting is generally supported).
- If the live official instructions conflict with this skill, the official instructions win.

## Pre-submission self-check

- [ ] One sentence stating the nucleic-acid biology insight, the database's scope and value, or the tool's capability that is novel relative to existing resources.
- [ ] The submission track (regular research, Database Issue, or Web Server Issue) matches the manuscript type, and any required Database Issue invitation or Web Server Issue proposal approval is in hand.
- [ ] For research articles: the mechanistic or analytical advance is clear and not reducible to "we generated a large dataset."
- [ ] For Database/Web Server: the resource is publicly accessible at a stable URL; benchmarking or example use cases are included.
- [ ] All data are deposited in appropriate public archives; accession numbers are included in the manuscript.
- [ ] Methods and code are sufficiently described for independent reproducibility.

## Common desk-reject triggers

- A regular research article that is more protein-centered than nucleic-acid-centered without a clear RNA/DNA mechanistic hook.
- A Database or Web Server Issue paper submitted without the required invitation or proposal approval, or describing a resource that is not publicly accessible without login.
- A computational study that lacks benchmarking against existing methods and does not make code or data available.
- A study that is essentially a large-dataset repository paper without biological insight or analytical advance.
- Insufficient novelty for the regular research track: incremental biochemical characterization of a nucleic-acid system without conceptual advance.

## Re-routing decision

- Mechanistic molecular biology of transcription or RNA processing with cell-biological emphasis: `the-embo-journal` or `molecular-cell`.
- Structural mechanism of a nucleic-acid complex at NSMB bar: `nature-structural-and-molecular-biology`.
- Genome-scale functional genomics / epigenomics method with broader computational biology scope: `genome-biology`.
- Bioinformatics method with scope beyond nucleic-acid biology: Bioinformatics (OUP) or PLOS Computational Biology. A free web tool of wide biological use can still be proposed for the Web Server Issue.

## Output format

```text
[Fit] High / Medium / Low (one-line reason)
[Target] Nucleic Acids Research
[Topic tags] <2–3 closest topics>
[Method/evidence] <does the nucleic-acid focus and evidence bar — or database/tool accessibility — clear NAR's bar?>
[Top risk] <the single most likely reason for rejection>
[Official items to re-check] <article type / issue track & deadline / data deposition / open-access licence / resource URL for DB/WS>
[Re-route suggestion] <if not a fit, a better-matched venue>
```
