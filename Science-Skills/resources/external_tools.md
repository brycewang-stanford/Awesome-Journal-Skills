# External Tools & Resources for Science Submissions

A working list of repositories, software, and references useful when preparing a manuscript for *Science* (AAAS). Always confirm specifics against the current [Science Author Guidelines](https://www.science.org/content/page/science-information-authors).

## 1. Data & code deposition (with accession/DOI)

| Data type | Deposit in |
|-----------|-----------|
| Nucleotide / genome sequences | [GenBank](https://www.ncbi.nlm.nih.gov/genbank/), [ENA](https://www.ebi.ac.uk/ena), [DDBJ](https://www.ddbj.nig.ac.jp/) |
| High-throughput sequencing | [GEO](https://www.ncbi.nlm.nih.gov/geo/), [SRA](https://www.ncbi.nlm.nih.gov/sra), [ArrayExpress](https://www.ebi.ac.uk/biostudies/arrayexpress) |
| Protein/macromolecular structures | [PDB](https://www.rcsb.org/); maps → [EMDB](https://www.ebi.ac.uk/emdb/) |
| Proteomics | [PRIDE](https://www.ebi.ac.uk/pride/) / [ProteomeXchange](http://www.proteomexchange.org/) |
| Small-molecule crystallography | [CCDC / CSD](https://www.ccdc.cam.ac.uk/) |
| Generic datasets | [Dryad](https://datadryad.org/), [Zenodo](https://zenodo.org/), [Figshare](https://figshare.com/). OSF: no new OSF projects since 2026-11-16, and all become read-only after 2027-02-19 (https://www.cos.io/osf-changes, read 2026-12-28) |
| Code (archive a release for a DOI) | GitHub/GitLab + [Zenodo integration](https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content) |
| Materials / plasmids | [Addgene](https://www.addgene.org/) |

> "Available upon request" is not acceptable for the primary data behind the figures. Get accession numbers/DOIs **before** submission.

## 2. Reporting & integrity standards

- [CRediT](https://credit.niso.org/) — author contribution taxonomy.
- [ORCID](https://orcid.org/) — author identifiers (*Science* requires them from first and corresponding authors at revision and encourages them for all).
- [RRID / SciCrunch](https://scicrunch.org/resources) — Research Resource Identifiers for reagents, antibodies, software.
- [ARRIVE 2.0](https://arriveguidelines.org/) — animal research reporting.
- [EQUATOR Network](https://www.equator-network.org/) — index of reporting guidelines by study type.

## 3. Figures & visualization

- Vector tools: Adobe Illustrator, [Inkscape](https://inkscape.org/) (free).
- Plotting: [matplotlib](https://matplotlib.org/), [ggplot2](https://ggplot2.tidyverse.org/), [SciencePlots](https://github.com/garrettj403/SciencePlots).
- Colorblind-safe palettes: [viridis](https://bids.github.io/colormap/), [ColorBrewer](https://colorbrewer2.org/), [Okabe-Ito](https://jfly.uni-koeln.de/color/).
- Image integrity: keep unprocessed source images; [Fiji/ImageJ](https://imagej.net/software/fiji/) with logging.

## 4. Statistics & reproducibility

- R ([tidyverse](https://www.tidyverse.org/), [lme4](https://cran.r-project.org/package=lme4), [emmeans](https://cran.r-project.org/package=emmeans)), Python ([statsmodels](https://www.statsmodels.org/), [scipy.stats](https://docs.scipy.org/doc/scipy/reference/stats.html), [pingouin](https://pingouin-stats.org/)).
- Power analysis: [G*Power](https://www.psychologie.hhu.de/arbeitsgruppen/allgemeine-psychologie-und-arbeitspsychologie/gpower).
- Environments: [conda](https://docs.conda.io/), [renv](https://rstudio.github.io/renv/), [Docker](https://www.docker.com/); record versions and seeds.
- Pre-registration: [OSF Registrations](https://osf.io/registries), [AsPredicted](https://aspredicted.org/).

## 5. References & writing

- Reference managers: [Zotero](https://www.zotero.org/), [EndNote](https://endnote.com/) — use the **Science** CSL/style; verify full author lists and journal abbreviations on a final pass.
- LaTeX: Science prefers Word (.docx) and asks LaTeX users to convert, or, if that is not possible, to upload a PDF made with its LaTeX template; see the Science/AAAS template ([scifile](https://www.overleaf.com/latex/templates/tagged/aaas)). Overleaf for collaboration.
- Journal abbreviations: [CASSI / ISO 4](https://cassi.cas.org/).

## 6. Useful pages

| Page | URL |
|------|-----|
| Science Information for Authors | https://www.science.org/content/page/science-information-authors |
| Science Editorial Policies | https://www.science.org/content/page/science-journals-editorial-policies |
| Science Submission (cts) | https://cts.sciencemag.org/ |
| Data & code deposition policy | https://www.science.org/content/page/science-journals-editorial-policies |
| Science family scope (Advances, etc.) | https://www.science.org/ |

## 7. Notes

1. Review is **single-blind** in effect: authors and affiliations go on the opening page, so do not anonymize.
2. Press/embargo: Science operates under embargo; send press questions to the *Science* Journals Press Package Team.
3. Family fit: if the work is solid but not of broad general interest, consider **Science Advances** (open access) — a referral may be offered.
4. Keep raw source data and unprocessed images; editors/reviewers can request them at any stage.
