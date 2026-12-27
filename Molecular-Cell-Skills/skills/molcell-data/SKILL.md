---
name: molcell-data
description: Use to build Molecular Cell's data and code deposition plan and the Data and Code Availability statement in the main-text Resource Availability section — approved repositories (GEO, PDB/EMDB, PRIDE), accessions/DOIs before acceptance, and Cell Press's standardized availability format with Mendeley Data as Elsevier's default.
---

# Data & Code Availability (molcell-data)

## When to trigger

- There is no Data and Code Availability statement, or it says "available on request."
- Sequencing / structures / proteomics / datasets are not deposited or lack accessions.
- Custom analysis code is not in a public, archived repository.
- You need to draft the standardized statement for the Resource Availability section.

## Where the statement lives

Molecular Cell's **Data and Code Availability** statement is a required subsection of **Resource Availability**, a main-text section between the Discussion and the Acknowledgments (see `molcell-star-methods`). It is no longer placed inside STAR Methods. Datasets deposited for *this paper* must also appear in the **Key Resources Table** under "Deposited Data."

## Deposit in approved repositories (with accession/DOI)

| Data type | Deposit in (examples) |
|-----------|------------------------|
| High-throughput sequencing (ChIP/RNA/ATAC/CLIP-seq) | **GEO** / **SRA** |
| Nucleotide / genome sequences | GenBank / ENA / DDBJ |
| Macromolecular structures | **PDB** |
| Cryo-EM maps (and half-maps) | **EMDB** (map) + **PDB** (model) |
| Crystallography | PDB (coordinates + structure factors) |
| Proteomics / mass spec / cross-linking MS | **PRIDE** / **ProteomeXchange** (+ **jPOST** where used) |
| NMR | **BMRB** + PDB |
| Imaging / general structured datasets | **BioStudies** / BioImage Archive |
| Generic datasets (Elsevier default) | **Mendeley Data**, or Zenodo / Dryad |
| Plasmids / unique reagents | **Addgene** |
| Code (archive a release for a DOI) | GitHub/GitLab **+ Zenodo** (citable DOI) |

> **Mendeley Data is Elsevier's default repository** for datasets without a dedicated community repository. Prefer a community repository (GEO, PDB/EMDB, PRIDE) when one exists for the data type — Molecular Cell's molecular focus means most primary data have one.

- Cell Press requires standardized datasets to be deposited **before acceptance**, with accession numbers in the published paper and public access by publication. Obtaining **accession numbers / DOIs before submission** is still good practice: reviewers may ask, and for structures they will check map-model fit against the deposited entry.
- Original code must be deposited in a repository that mints DOIs, or included in the supplement, **before acceptance** (e.g., Zenodo) — a bare GitHub link is not durable.

## Cell Press Data and Code Availability format

Cell Press uses a standardized statement. Provide a sentence for each item:

```
Data and Code Availability

• [DATA] The [datatype] data generated in this study have been deposited at
  [GEO / PDB+EMDB / PRIDE] and are publicly available as of the date of
  publication. Accession numbers are listed in the Key Resources Table. /
  This paper analyzes existing, publicly available data [accessions in KRT].

• [CODE] All original code has been deposited at [Zenodo/Mendeley Data] and is
  publicly available as of the date of publication. DOIs are listed in the Key
  Resources Table. / This paper does not report original code.

• [ADDITIONAL] Any additional information required to reanalyze the data
  reported in this paper is available from the Lead Contact upon request.
```

Each item must be addressed even if the answer is "this paper does not report…". Restricted human/clinical data must state the controlled-access procedure and the controlling body.

## Structure-specific deposition (Molecular Cell-heavy)

- **Cryo-EM**: deposit the map (and typically half-maps and mask) at **EMDB** and the model at **PDB**; report the resolution and the FSC threshold used.
- **X-ray**: deposit coordinates **and structure factors** at PDB.
- Validation reports should be generatable from the deposited entries — reviewers may request them.

## Materials & ethics cross-links

- Unique materials sharing belongs in **Materials Availability** (`molcell-star-methods`); use Addgene/MTA and state how.
- Ethics approvals (IRB/IACUC, consent, permits) belong in **Experimental Model and Study Participant Details**.
- Identify key reagents with **RRIDs** in the Key Resources Table.

## Output format

```
【Data deposited】 type → repository → accession/DOI (list each)  | gaps
【Structures】 EMDB/PDB (map+model) or PDB (coords+SF)? resolution/FSC stated?
【Code public + archived DOI】 yes/no (repo + Zenodo/Mendeley DOI)
【Statement】 DATA ☐ / CODE ☐ / ADDITIONAL ☐ — all drafted?
【In KRT "Deposited Data"】 accessions listed? yes/no
【Restricted data】 controlled-access procedure stated where needed?
【Next】 molcell-summary
```

## Anti-patterns

- **Do not** write "available on request" for the primary data behind the figures.
- **Do not** deposit a structure model without its map/structure factors.
- **Do not** link only to a personal/lab website — use an archival repository with a DOI.
- **Do not** forget to mirror accessions into the Key Resources Table.
- **Do not** leave deposition until after acceptance; it is a condition of acceptance.

> Confirm repository requirements and the exact availability wording against current Cell Press / STAR Methods guidelines.
