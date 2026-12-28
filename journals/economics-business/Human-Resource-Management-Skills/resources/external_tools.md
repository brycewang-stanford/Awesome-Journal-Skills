# External Tools for Human Resource Management

Data, software and checks a paper for this journal calls on, by task.

## Data sources to ask for

| Source | What it gives you |
|--------|-------------------|
| Personnel records | Exits, transfers, absence, pay and promotion. An outcome from records does not share a method with a survey predictor, which removes the first objection about common-method bias |
| Employee survey in two or more waves | Perceived HR practices, climate and attitudes, with predictor and outcome separated in time |
| Line-manager or supervisor survey | The HR practice as carried out, and performance ratings that do not come from the employee |
| HR director interview or policy documents | The practice as intended. With the two surveys you can show the gap between intended, implemented and perceived HR |
| Establishment or firm panel | HR systems and performance over several years, for fixed effects or a staggered adoption design |
| Roll-out calendar of an HR change | Dates and units of adoption, the raw material for a natural or field experiment |

## Analysis

| Tool | What to use it for |
|------|--------------------|
| Multilevel (HLM or mixed) model routine | Employees in units. Report the variance between units, and say whether predictors are centred on the group or the grand mean |
| r_wg, ICC(1) and ICC(2) calculation | Evidence that individual ratings may be averaged into a unit-level HR construct |
| SEM or CFA software | The measurement model first: fit and discriminant validity, then the paths |
| Bootstrap for indirect effects | Confidence intervals for a mediation argued for in advance |
| Interaction plot in the scale's own units | Every supported moderation, with simple slopes at one standard deviation above and below |
| Qualitative coding record | First-order codes, themes, dimensions, and how coders reached agreement |
| Meta-analysis coding sheet | Study, sample, effect size, moderators and coder, with agreement between coders and tests for publication bias |
| [`code/`](code/) | Stata scripts for staggered difference-in-differences, instruments and robustness when firms or units adopt a practice at different dates |
| [`execution-with-mcp`](shared/empirical-methods/execution-with-mcp.md) | Runs and audits those estimates where StatsPAI or Stata is connected; includes corrections for testing many outcomes |

## Checks before submission

| Check | What it catches |
|-------|-----------------|
| Journal name | *Human Resource Management*, not *Human Resource Management Journal*. Both are Wiley titles |
| One-line test of the practical half | Decision-maker, decision, condition, size of effect. If one is missing, return to [`hrm-contribution-framing`](../skills/hrm-contribution-framing/SKILL.md) |
| Anonymity sweep | Company name, authors, acknowledgements and file properties in the main file; the title page is uploaded separately |
| Data availability statement and IRB statement | Both are required. Add a data transparency table if the dataset appears in other studies |
| Reference manager set to APA, and an ORCID iD | The journal asks for both |
| `tools/preflight.py` (repository root) | Compares the file with the journal's stated limits: `--venue human-resource-management-skills` |
| Wiley Research Exchange, authors.wiley.com/journal/HRM | The submission site; not ScholarOne |

Rules and dates are in [`official-source-map.md`](official-source-map.md).
