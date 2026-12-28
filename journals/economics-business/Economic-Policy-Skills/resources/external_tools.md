# External Tools for Economic Policy

The list follows the life of an invited paper: find the policy debate, estimate the effect, defend its size before two discussants, then hand over files the journal will re-run.

| Tool or source | Use it for | Skill |
|----------------|------------|-------|
| Documents from the European Commission, ECB, IMF, OECD, and CEPR and CESifo policy outlets | Establishing what policymakers currently assume, so the introduction can say which assumption your result changes | [`ecopol-literature-positioning`](../skills/ecopol-literature-positioning/SKILL.md) |
| Administrative, central-bank or comparable cross-country data | The estimate itself. Settle early whether the raw data can be shared; if not, prepare the access procedure, a synthetic dataset with the same structure, and the reason to give the editors | [`ecopol-replication-package`](../skills/ecopol-replication-package/SKILL.md) |
| Stata `csdid`, `did_imputation`, `eventstudyinteract`, `bacondecomp` ([`code/`](code/)) | Reforms adopted at different dates: an estimator that allows for that, an event-study figure, and a check on which comparisons drive the two-way fixed-effects result | [`ecopol-identification`](../skills/ecopol-identification/SKILL.md) |
| Stata `rdrobust`, `rddensity` | Eligibility thresholds, such as a firm-size cutoff: the effect at the cutoff, and whether anyone sorted around it | [`ecopol-identification`](../skills/ecopol-identification/SKILL.md) |
| Stata `boottest` | Confidence intervals when only a handful of countries or regions changed policy | [`ecopol-robustness`](../skills/ecopol-robustness/SKILL.md) |
| StatsPAI `honest_did_from_result`, `oster_delta` ([guide](shared/empirical-methods/execution-with-mcp.md)) | Showing how far the policy number moves if pre-trends or unobserved confounders are worse than assumed | [`ecopol-robustness`](../skills/ecopol-robustness/SKILL.md) |
| Source list for calibrated parameters | One line per parameter: value, source, range tried. Put the one or two that drive the counterfactual in the main text | [`ecopol-theory-model`](../skills/ecopol-theory-model/SKILL.md) |
| Main figure in euros, jobs or share of GDP | Baseline, reform date or threshold marked, interval visible, and an "Alt text:" line directly under the legend, which the guidelines require for every figure | [`ecopol-tables-figures`](../skills/ecopol-tables-figures/SKILL.md) |
| Objection ledger and backup slides | Two columns, academic and policy: fix before the conference, or prepare the spoken answer and one exhibit for it | [`ecopol-referee-strategy`](../skills/ecopol-referee-strategy/SKILL.md) |
| Master script and exhibit-to-code map | One command rebuilds every number, with software versions and seeds recorded. The journal replicates before publication, and a discussant may ask where a figure comes from | [`ecopol-replication-package`](../skills/ecopol-replication-package/SKILL.md) |
| Brookings Papers on Economic Activity | Reading published papers beside their discussants' comments, the nearest model for what you will face | [`ecopol-literature-positioning`](../skills/ecopol-literature-positioning/SKILL.md) |
| Commissioning template and `tools/preflight.py` in this repository | The template sets length and style, since no public limit exists. The script checks references, exhibit numbering and required statements | [`ecopol-submission`](../skills/ecopol-submission/SKILL.md) |

Where data must be deposited is not stated publicly; ask the editorial office. Official pages are listed in [`official-source-map.md`](official-source-map.md).
