# External Tools for The Journal of Law and Economics

What a paper on the effects of a legal rule needs to have at hand, taken from the sources, designs and checks the `jle-*` skills discuss.

## Sources on the law

| Tool or source | Use |
|----------------|-----|
| Statute texts and effective-date records | Signing date, effective date, start of enforcement, exemptions and phase-ins. Date treatment from when behavior could respond and show the other dates as checks |
| PACER and state court dockets | Case outcomes, judge assignment and settlement. Record the query, the pull date and how sealed cases were handled |
| SEC EDGAR and agency dockets | Disclosure rules, securities enforcement and rulemaking. Name the form types and keep the parsing code |
| Licensed enforcement and litigation databases | Coverage that public dockets lack. State the vendor and terms, and supply a synthetic extract if the data cannot be shared |
| Table of other reforms in every comparison state | Finds control states that changed their own law in the same years; the referee who knows the field will look for them |
| Hand-built index of a rule (cap amount, liability standard, enforcement strength) | Deposit the coding manual, the list of sources and agreement between coders |

## Estimation and checks

| Tool or source | Use |
|----------------|-----|
| `csdid`, `eventstudyinteract`, `did_imputation`, `bacondecomp` | Laws adopted state by state: an estimate that never uses treated states as controls, flat leads, and the share of the simple estimate that came from bad comparisons; see [`03_did_modern.do`](code/stata/03_did_modern.do) |
| Honest-DID bounds (Rambachan–Roth) | How large a break in parallel trends the result can bear. Not in the code folder |
| Leave-one-out judge leniency with `ivreg2` and `weakiv` | Judge-assignment designs, with the balance test, first stage and monotonicity argument; see [`04_iv.do`](code/stata/04_iv.do) |
| `rdrobust` and `rddensity` | Regulatory cutoffs; if firms bunch below the line, estimate the bunching; see [`05_rdd.do`](code/stata/05_rdd.do) |
| `boottest`, randomization inference, synthetic control | Few adopting states, or only one. The bootstrap is in [`08_robustness.do`](code/stata/08_robustness.do); the code folder has no synthetic-control script |
| Placebo on conduct the rule does not reach | An uncapped tort, an exempt class of firms, an unregulated neighboring market. A null there says more than another set of controls |

## Before submission

| Tool or source | Use |
|----------------|-----|
| JLE disclosure statement form, one per coauthor | No form, no review, even with nothing to disclose; needed again with each revision |
| Editorial Manager (https://www.editorialmanager.com/jlawecon/) | Title page with all names, US$100 fee, and a cover letter that referees will see |
| Star scale `+ P < .10`, `* P < .05`, `** P < .01` | JLE's scale is not the software default, so change the export in [`09_tables.do`](code/stata/09_tables.do) |
| `tools/preflight.py` with `--venue jle-skills` (in a clone of this repository) | Checks the file against the limits in [`official-source-map.md`](official-source-map.md), such as the strict 150-word abstract |
| Journal of Legal Studies, JLEO, American Law and Economics Review, Journal of Public Economics | Search with JLE's own archive for the three closest papers before writing the contribution sentence |
