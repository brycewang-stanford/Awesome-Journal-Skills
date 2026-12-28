# External Tools for Journal of Health Economics

Much health data cannot be shared, and JHE has required a Data Availability Statement with every submission since 6 May 2026. Note how you obtained each source from the first day.

## Data

| Tool or source | Use |
|----------------|-----|
| Medicare and Medicaid claims (CMS VRDC, through ResDAC) | Use of care, spending and provider behavior. Record the application, the data use agreement, the fee, the wait and the rules for taking output out |
| HCUP and state inpatient and emergency databases (SID, SEDD) | Hospital stays and emergency visits by state. Name each state and year; each may need its own agreement |
| MEPS | Spending and insurance for households, with public files |
| NHANES, BRFSS, NHIS | Measured health, health behaviors and coverage. The files are public, so give code that rebuilds the sample from the named extract |
| Electronic health records and linked registers | Clinical detail that claims lack. Say who enters the system and who leaves it |
| Dated record of the reform | When it was announced, when it began, who was exempt, and what else changed in the same year |

## Estimation

| Tool or source | Use |
|----------------|-----|
| `csdid`, `did_imputation`, `bacondecomp` ([`03_did_modern.do`](code/stata/03_did_modern.do)) | Estimate insurance or payment reforms that states adopt at different dates |
| StatsPAI `honest_did_from_result` | Show how much of a pre-trend the result can stand |
| `rdrobust`, `rddensity` ([`05_rdd.do`](code/stata/05_rdd.do)) | Estimate a jump at age 65 or an income limit. Check whether people adjust income or delay care to cross the line, and what else changes there |
| `boottest` | Inference when only a few states adopt |
| Lee or Manski bounds; `psacalc` for Oster's method | Bound selection into insurance or treatment, and say how strong unobserved selection must be to remove the effect |
| Two-part model, or GLM with a log link | Spending with many zeros and a long right tail. Report any use and the amount separately. Neither is in the code kit |
| Romano–Wolf correction | Adjust when you test many diagnoses or subgroups; StatsPAI offers `romano_wolf`. Name the primary outcome first |

## Documents for the submission

| Tool or source | Use |
|----------------|-----|
| Data Availability Statement | Name the data, the holder, how to apply, and the likely cost and wait. "Available on request" is not enough |
| Replication package | Due on acceptance for empirical papers: code always, data unless a stated restriction prevents it. Build it early, with a list that maps each table to its script ([`jhe-replication-package`](../skills/jhe-replication-package/SKILL.md)) |
| Synthetic extract | Let a reader run the code when the claims cannot leave the enclave, if the licence allows one |
| [Exemplar library](exemplars/library.md) | Find the JHE papers closest to your payer, provider or behavior |
