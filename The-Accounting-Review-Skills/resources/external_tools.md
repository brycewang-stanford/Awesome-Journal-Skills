# Accounting-Research Tools & Resources (TAR)

This document lists external data sources, analysis software, and writing tools commonly used when
preparing an archival/empirical or analytical accounting manuscript for **The Accounting Review
(TAR)**, published by the American Accounting Association (AAA). TAR is open to all rigorous methods
across financial accounting, capital markets, auditing, management accounting, taxation, and
accounting information systems, but the de facto core is large-sample archival work with substantial
experimental and analytical streams. Because TAR requires a
precise data description and **all computer code** at conditional acceptance (from July 1, 2026), keep
reproducible scripts from the first regression. Always verify licensing terms and current
AAA/TAR policies before using any resource.

## 1. Data Sources

### Financial accounting & capital markets (archival core)
| Source | Provider | Typical use |
|--------|----------|-------------|
| Compustat (North America / Global) | S&P Global / WRDS | Financial statements, fundamentals, accruals |
| CRSP | Center for Research in Security Prices | Returns, prices, market reactions (event studies) |
| I/B/E/S | LSEG / WRDS | Analyst forecasts, consensus, surprises |
| Thomson Reuters / Refinitiv 13F & insider | LSEG / WRDS | Institutional holdings, insider trades |
| RavenPack / EDGAR text | Various | Disclosure tone, readability, narrative measures |
| SEC EDGAR (10-K, 10-Q, 8-K, DEF 14A) | U.S. SEC | Filings, restatements, disclosure text, XBRL |

### Auditing & assurance
| Source | Provider | Typical use |
|--------|----------|-------------|
| Audit Analytics | Audit Analytics / WRDS | Auditor, fees, going-concern, restatements, ICFR |
| PCAOB inspection reports & AuditorSearch | PCAOB | Inspection deficiencies, engagement partner identity |

### Taxation
| Source | Provider | Typical use |
|--------|----------|-------------|
| Compustat tax footnote items + ETR | S&P Global / WRDS | Effective/cash tax rates, tax avoidance, BTD |
| IRS SOI / country-by-country (where available) | IRS / OECD | Aggregate tax, multinational profit shifting |

### Management accounting & AIS
| Source | Use |
|--------|-----|
| Proprietary firm field data (under NDA) | Cost systems, budgeting, internal performance metrics |
| ERP / system logs, transaction-level data | AIS controls, process and fraud-risk research |

### Experimental / behavioral stream (notable at TAR)
| Source | Use |
|--------|-----|
| Qualtrics / Prolific / professional participant pools | Investor, auditor, and manager judgment experiments |
| Practitioner panels (e.g., recruited CPAs, analysts) | Expertise-sensitive tasks requiring IRB approval |

## 2. Analysis Software & Packages

### Large-sample archival econometrics (primary)
- **Stata**: `reghdfe` (high-dimensional fixed effects: firm/year/industry), `ivreghdfe`/`ivreg2` (IV/2SLS), `xtreg`, `csdid`/`did` (staggered DiD), `psmatch2`/`teffects` (matching), `rdrobust` (RDD), `boottest` (wild-cluster bootstrap), `estout`/`outreg2` (exhibit export).
- **R**: `fixest` (fast high-dimensional FE, multiway clustering), `did`, `MatchIt`, `rdrobust`, `sandwich`/`lmtest` (clustered/robust SE), `modelsummary` (tables).
- **SAS**: still common with WRDS for sample construction and merges; `PROC SQL`, macro-driven panel building.
- **Python**: `pandas`/`linearmodels` (panel, IV), `wrds` API, `statsmodels`.

### Analytical / theory papers
- **Mathematica** or **Maple** — symbolic derivation, comparative statics, signaling/agency models.
- **LaTeX** with `amsmath`/`amsthm` — proofs, propositions, equilibrium derivations.
- Numerical solvers (MATLAB / Python `scipy`) for models without closed-form solutions.

### Experimental / behavioral
- Power analysis: **G*Power**, R `pwr`/`simr`.
- Estimation: ANOVA/ANCOVA, mediation (PROCESS / `lavaan` indirect effects), planned contrasts.
- Pre-registration: **AsPredicted**, **OSF Registries**.

### Text / disclosure measurement
- Readability and tone: Loughran-McDonald financial sentiment dictionaries; `textstat`, custom Python pipelines.

## 3. Reference & Writing Tools

| Tool | Note |
|------|------|
| Zotero | Free; configure to **Chicago Manual of Style (16th ed.)**, TAR's house style |
| EndNote | Broad style support; load a Chicago author-date style |
| Overleaf / LaTeX | Common for analytical papers; verify Editorial Manager accepts the format |
| Grammarly | Language polish; spelling per Webster's Collegiate Dictionary |

TAR uses **The Chicago Manual of Style (16th ed.)**, not APA — configure your reference manager to a
Chicago author-date style and reconcile against the current AAA Manuscript Preparation Guide.

## 4. Submission & Process

- **Submission portal**: Editorial Manager at `editorialmanager.com/accr` (verify the current link).
- **ORCID**: required for all authors — keep an ORCID linked.
- **AI disclosure**: prepare the AI disclosure statement (whether AI tools were used and, if so, tools, extent, reasons) for placement
  immediately after the abstract and before the body; update it on resubmission.
- **Conflict of Interest**: complete the COI form at submission.
- **Plagiarism/originality**: manuscripts are screened with plagiarism-detection software.
- **Submission caps**: mind the eight first-round submissions per author per rolling 24 months, and
  the 10-author byline cap.

## 5. Reproducibility & Data-Authenticity (TAR-specific)

TAR's data-authenticity policy is differentiated by data type — build your archive accordingly. For
TAR manuscripts conditionally accepted on or after July 1, 2026, the AAA Guide for Authors (re-verified
2026-11-24) requires a separate Data Description Disclosures list and submission of all computer code at
conditional acceptance, with final datasets archived for at least 7 years:

1. **Subscription databases** (Compustat, CRSP, I/B/E/S, Audit Analytics): name the precise databases
   and download dates **and** submit the code used to process the data.
2. **Data collected from public sources** (hand-collected from filings, PCAOB reports): describe the
   collection decisions and dates **and** submit the code.
3. **Proprietary, experimental, survey or interview data**: describe the collection process and the
   steps taken to verify authenticity; for proprietary data also describe the data-sharing agreement and
   be able to provide third-party verification of the source if AAA asks for it in a misconduct
   investigation. Instruments and protocols go in at **initial submission**.
4. Keep clean, commented scripts (do-files, R/SAS scripts) that regenerate every table and figure
   from raw extracts; document sample-construction steps, merges, and exclusion screens.
5. For experiments, retain IRB approval, instruments, and randomization/analysis code.

## 6. Verify Before You Rely

Editorial team, the Editorial Manager link, formatting limits, the submission fee, submission caps,
and data-authenticity policy change over time. Always confirm current requirements on the official
TAR Editorial Policy, Guide for Authors, and the AAA Manuscript Preparation Guide before submitting.
