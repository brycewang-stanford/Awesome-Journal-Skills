# External Tools for Journal of the Academy of Marketing Science

Official rules are in [`official-source-map.md`](official-source-map.md). The code kit in [`code/`](code/) serves secondary data only. It has no SEM, PLS, multilevel or meta-analysis template.

## Surveys

| Tool or method | Use it to |
|----------------|-----------|
| Mplus, lavaan or AMOS | Fit the measurement model, then the structural model. Report CFI, TLI, RMSEA and SRMR |
| PLS-SEM software | Handle formative constructs or a prediction goal. Report HTMT, R², Q², f² and bootstrapped paths |
| HTMT matrix beside the Fornell–Larcker table | Show that neighboring constructs are distinct |
| Marker variable, or separate sources or waves | Defend against common method bias; Harman's test alone will not do |
| Early-versus-late respondent comparison and informant checks | Test for non-response bias, and show that a key informant can speak for the firm |

## Experiments

| Tool or method | Use it to |
|----------------|-----------|
| Prolific or Qualtrics panels | Recruit participants. Document screening and exclusions |
| Pretested stimuli with manipulation and attention checks | Show that only the intended factor changed |
| Power analysis for the interaction or indirect effect | Set the sample size for the effect that carries the contribution |
| PROCESS or lavaan with bootstrapping | Estimate indirect and conditional indirect effects with confidence intervals |
| AsPredicted | Register hypotheses; anonymize the link for review. For OSF, read the note on its closing dates in [`jams-rebuttal`](../skills/jams-rebuttal/SKILL.md) first |

## Secondary data and meta-analysis

| Tool or source | Use it to |
|----------------|-----------|
| Scanner and panel data such as NielsenIQ or Circana | Measure sales, share and price response. Report the sample construction |
| CRM records from a partner company | Follow retention, margin and customer lifetime value |
| [`03_did_modern.do`](code/stata/03_did_modern.do) and [`04_iv.do`](code/stata/04_iv.do) | Deal with prices, advertising or entry that firms chose, through staggered adoption or an instrument |
| Gaussian-copula control function | Address an endogenous regressor when no instrument exists. It needs its own code |
| Coding sheet with two coders | Report inter-coder reliability in a meta-analysis |
| Funnel plot, trim-and-fill, PET-PEESE | Test a meta-analysis for publication bias |

## Exhibits and submission

| Tool | Use it to |
|------|-----------|
| Conceptual model figure checked against the hypothesis list | Make sure every arrow is tested and every hypothesis is drawn |
| Table that turns the main estimate into sales, margin or retention | Give the managerial implications a number to rest on |
| [Instructions for Authors, 2023 PDF](https://media.springer.com/full/springer-instructions-for-authors-assets/pdf/11747_Instructions%20for%20Authors%20-%202023.pdf) | Check format and declarations. It is the newest edition this pack found, so compare the [live page](https://link.springer.com/journal/11747/submission-guidelines) |
| [AMS data policy](https://www.ams-web.org/data-policy) | Write the required data availability statement. Deposit of data and code is encouraged, not required |
| Mendeley Data or Zenodo | Hold a voluntary deposit, with links that do not name you during review |
| `python3 tools/preflight.py paper.docx --venue jams-skills` (from the repository root) | Check the 150-word abstract, the keywords and the conflict-of-interest line |
