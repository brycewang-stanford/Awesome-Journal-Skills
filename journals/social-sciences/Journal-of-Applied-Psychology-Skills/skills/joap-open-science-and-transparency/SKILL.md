---
name: joap-open-science-and-transparency
description: Use when meeting the Journal of Applied Psychology (JAP) open-science requirements. JAP holds empirical work (including meta-analyses) to the TOP framework — disclosure of whether data, materials, and code are posted, a "Transparency and openness" subsection, a data transparency appendix, and preregistration status. Prepares compliance; it does not waive requirements.
---

# Open Science & Transparency (joap-open-science-and-transparency)

JAP is a TOP-aligned APA journal. Empirical submissions (including meta-analyses) are held to the
**Transparency and Openness Promotion (TOP)** standards: state whether **data, materials, and analysis code**
are posted to a trusted repository and how to reach them, and report **preregistration** status. The rule
is disclosure; depositing with **persistent identifiers** is this pack's advice. Prepare this early, not
at acceptance. TOP levels re-verified 2026-11-24 on the APA guidelines page: Citation L2; Data, Code
and Materials transparency **L1 (disclosure)**; Design & Analysis L2 (JAP methods checklist + JARS);
Study and Analysis-plan preregistration **L2**. Report them in a one-paragraph Method subsection
titled **"Transparency and openness"**.

## When to trigger

- Building the data/materials/code deposits and the "Transparency and openness" subsection
- Deciding how to state that some data, materials or code are not shared
- Linking a preregistration and reporting its status
- A reviewer or editor flagged transparency, data access, or reproducibility

## What to prepare (JAP rules re-verified 2026-11-24)

1. **Data, materials, and code availability.** Make the dataset, study materials (scales, manipulations,
   instructions), and analysis scripts available, or state that they are not and why. Sensitive personnel /
   organizational data often cannot be posted: say so and give an access path.
2. **"Transparency and openness" subsection + data transparency appendix.** The subsection says whether data
   are posted and how they can be accessed; the appendix (last manuscript page) details every **prior,
   concurrent or planned use** of the data.
3. **Persistent identifiers (DOIs, advisable).** Provide DOIs for shared data/materials/code (ICPSR,
   Dataverse, Zenodo) — not transient personal links. OSF still takes preregistrations, but no new OSF
   projects can be created since 2026-11-16, and all become read-only after 2027-02-19 (https://www.cos.io/osf-changes, read 2026-12-28).
4. **Preregistration.** Report preregistration honestly and link it (anonymized for masked review); if
   the study was preregistered, a masked copy must be available at submission. No official page read mentions Registered Reports (待核实).

## Build-it-right checklist

- [ ] **Data** deposited with a **DOI**; a **codebook/data dictionary** included (or the reason it is not)
- [ ] **Analysis code** deposited; results regenerate in a fresh session
- [ ] **Materials** (scales, manipulations, instructions) deposited with a DOI
- [ ] **"Transparency and openness"** Method subsection drafted per current TOP requirements
- [ ] **Data transparency appendix** (last manuscript page): prior, concurrent and planned uses of the data
- [ ] **Preregistration** linked (anonymized for review); confirmatory vs. exploratory consistent with it
- [ ] Shared links **anonymized** for masked submission (no author-identifying repository info)

## Exemptions (do them honestly)

- Personnel and organizational data are often legally or contractually constrained. State exactly
  **what** is withheld, **why** (confidentiality, proprietary, IRB), and **how** others can access or
  approximate it (synthetic/aggregated data, application path, full code release). Unjustified opacity
  counts against the paper.

## Transparency statement — worked draft (illustrative)

The points to cover for the servant-leadership package. In the manuscript, write them as one paragraph under
"Transparency and openness" and put prior use in the data transparency appendix.

```
Data availability: Team- and individual-level data for the field study and
  trial-level data for the experiment are available on Zenodo
  (DOI 10.XXXX/zenodo.aaaaa), with a codebook.
Materials: All scales, the leadership manipulation, and instructions are
  deposited (DOI 10.XXXX/zenodo.bbbbb).
Code: Mplus/R scripts reproduce all reported values in a fresh session; a run
  log is included (DOI 10.XXXX/zenodo.ccccc).
Preregistration: The experiment was preregistered (osf.io/pqrst) before data
  collection; one field-study serial-mediation analysis is reported as exploratory.
Prior use: The field dataset has not been used in any other manuscript.
  (If applicable, list overlapping papers and the constructs each uses.)
Exemptions: None. (If applicable: what is withheld, why, and the access path.)
```

## Transparency-readiness decision table

| Situation | Editorial read | What to deposit / state |
|-----------|----------------|-------------------------|
| Fully shareable data + materials + code | strongest case (posting is not required) | DOIs for data, materials, code + run log |
| Proprietary organizational data | acceptable if the status and reason are stated | synthetic/aggregated data + access path + full code |
| Archival / third-party dataset | acceptable with provenance | link source, share derivation scripts, document version |
| Dataset reused across papers | requires disclosure | state overlap, which constructs each paper uses |
| "Available on request" | discloses the status but reads as weak | replace with a persistent DOI where a deposit is possible |

## Reviewer / editor pushback and the venue fix

- "No DOI, just a personal link" → swap every transient link for a persistent identifier before the
  masked submission goes out.
- "Statement says open but the repo is empty" → deposit first; draft the statement from the live DOIs.
- "Is this the same data as your other paper?" → complete the data transparency appendix; JAP requires it.
- "Preregistration deviates from the analysis" → add a deviations note; relabel post hoc work exploratory.
- "Preregistration or data page reveals author identity" → for an OSF registration, create an anonymized
  view-only link (keep the registration embargoed: a public one can be opened outside the link). For data, use a
  [Figshare private link](https://info.figshare.com/user-guide/how-to-use-private-links/), which removes author
  metadata but not names inside files. An existing OSF project can still get an anonymous link until 2027-02-19.

## Anti-patterns

- Leaving unstated whether data, materials and code are posted
- Omitting the "Transparency and openness" subsection or the data transparency appendix
- Personal/transient links instead of DOIs
- Withholding data without giving a reason or access path
- Identifying author info in repository links during masked review

## Output format

```
【Data】deposited + DOI + codebook (or status and reason stated)? [Y/N]
【Materials】deposited + DOI? [Y/N]
【Code】deposited + fresh-session reproducible? [Y/N]
【Transparency and openness】subsection drafted per current TOP wording? [Y/N]
【Prior-use disclosure】dataset overlap stated? [Y/N/NA]
【Preregistration】linked (anonymized) + consistent with reporting? [Y/N/NA]
【Next】joap-review-process
```

## Supplementary resources

- [`../../resources/external_tools.md`](../../resources/external_tools.md) — ICPSR, Dataverse, Zenodo, preregistration templates, DOIs
- [`../../resources/official-source-map.md`](../../resources/official-source-map.md) — TOP levels, required subsection and appendix, preregistration policy
