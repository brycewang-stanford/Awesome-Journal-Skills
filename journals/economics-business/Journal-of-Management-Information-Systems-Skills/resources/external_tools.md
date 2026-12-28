# External Tools for Journal of Management Information Systems

What a JMIS paper needs to have at hand depends on its kind, so the table is grouped that way. Rows come from the designs and checks the `jmis-*` skills discuss.

## IT value and platform studies

| Tool or source | Use |
|----------------|-----|
| Firm IT spending and system go-live dates | Returns to IT. A staged go-live across plants or units gives the timing variation that a comparison of adopters and non-adopters lacks |
| Platform logs, seller and transaction records | Network effects, exit and pricing. Write down who saw which version of a ranking or feature and when, since the algorithm shapes the outcome you measure |
| Breach records and disclosure-law dates | Security and privacy economics: outside shocks to a firm's incentive to protect data |
| `csdid`, `eventstudyinteract`, `bacondecomp` | Rollouts and redesigns at different dates, with leads plotted; see [`03_did_modern.do`](code/stata/03_did_modern.do) |
| `ivreg2`, `weakivtest`, `weakiv` | Instruments for IT investment, which firms choose themselves; see [`04_iv.do`](code/stata/04_iv.do) |
| `psacalc` (Oster's δ) | How much hidden selection into IT or a platform would overturn the result; see [`08_robustness.do`](code/stata/08_robustness.do) |

## Surveys and experiments

| Tool or source | Use |
|----------------|-----|
| Validated scales, pretest, attention and manipulation checks | Settle measurement before collection. Attach the instrument as a separate anonymized file if it is not in the paper |
| Predictor and outcome from different times or sources, plus a marker variable | Protection against common-method bias; a Harman test alone will not do |
| CB-SEM or PLS software | Loadings, composite reliability, AVE and HTMT first, structural paths second, bootstrapped indirect effects for mediation. The code folder has no SEM or PLS script |

## Models and built systems

| Tool or source | Use |
|----------------|-----|
| Proof appendix and comparative-static plots | Show the one result intuition would not give, and that it survives another functional form |
| Strong incumbent methods as baselines, held-out data, an ablation | Tests whether a built system is better than what a firm would use today, with uncertainty reported, for a named managerial decision |
| DoubleML ([`dml_doubleml.py`](code/python/dml_doubleml.py)) | Flexible controls when the aim is an effect, not a prediction. It does not cure selection on what you cannot see |

## Before the e-mail to the editor

| Tool or source | Use |
|----------------|-----|
| Page count of the complete file, 12-point and double-spaced | The 50-page limit includes figures, tables and references |
| Scrub of names, funding, logos, screenshots and file properties | Review is double-blind; author details and funding go in the separate cover letter |
| Alphabetized, numbered references, cited as [9] | JMIS house style. Set the reference manager to it early, and keep citations out of the abstract |
| `tools/preflight.py` with `--venue jmis-skills` (in a clone of this repository) | Checks the file against the limits in [`official-source-map.md`](official-source-map.md) |
| Earlier JMIS papers on the same topic, then MISQ, ISR, Journal of the AIS, Management Science | Referees notice when JMIS's own work on platforms, IT value or security is missing from the references |
