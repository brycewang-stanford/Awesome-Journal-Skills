# External Tools for Journal of Economic Behavior and Organization

JEBO prints laboratory and field experiments, observational work, behavioral theory and simulations. Use the part that matches your paper.

## Experiments

| Tool or source | Use |
|----------------|-----|
| z-Tree or oTree | Program the experiment. Deposit the `.ztt` files or the oTree app with the version and setup notes, so that another laboratory can run a session |
| Separate instructions file | One file with the full instructions in the original language and in English, with screenshots (or record sheets for a paper experiment). The February 2024 Guide returns papers without it unevaluated; the current wording is 待核实 (to be verified) |
| AEA RCT Registry, AsPredicted or OSF Registries | Fix the primary outcome and comparison before data collection. No JEBO requirement was found, but the entry settles arguments about which comparison was planned. Check that the registry still takes new entries before you choose it |
| Demand treatment | Tell one group outright what you expect, and compare that shift with your treatment effect (bounds in the style of de Quidt) |
| Romano–Wolf correction | Adjust p-values when several arms or outcomes are compared; StatsPAI offers `romano_wolf` |
| Lee bounds | Bound the effect when people drop out of the arms at different rates |

## Field data

| Tool or source | Use |
|----------------|-----|
| `csdid`, `did_imputation`, `bacondecomp` ([`03_did_modern.do`](code/stata/03_did_modern.do)) | Estimate a policy or an organizational change that reaches units at different dates, and see how much a two-way fixed effects estimate relies on bad comparisons |
| `rdrobust`, `rddensity` ([`05_rdd.do`](code/stata/05_rdd.do)) | Estimate a jump at an eligibility rule, and test whether people sorted across it |
| `boottest` | Inference with few firms, villages or laboratory sessions. The session is the unit whenever participants interact |
| [`07_mechanism.do`](code/stata/07_mechanism.do) | Test whether the treatment moves the measured behavioral channel. It does not show that the channel moves the outcome |

## Simulations

| Tool or source | Use |
|----------------|-----|
| Parameter file, seed list and sweep scripts | Show the headline pattern over a grid of parameters and many seeds, and deposit the scripts that draw each figure. The code kit has no template for this |

## Deposit and submission

| Tool or source | Use |
|----------------|-----|
| Mendeley Data or another repository | Deposit data, code and experiment files, then cite and link them; or state why they cannot be shared (Elsevier Option C) |
| [Exemplar library](exemplars/library.md) | Find the JEBO papers closest to your behavior and mechanism |
| [Source map](official-source-map.md) | Check fee, format and instructions rule, with the date each was read |
