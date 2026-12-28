# External Tools for Financial Management

Corporate and asset-pricing papers need different rows below. The common aim is a short main paper with a main estimate that a reader can find and size.

| Tool or source | Use it for | Skill |
|----------------|------------|-------|
| CRSP and Compustat, or the vendor data for your market | The sample. Report the merge key, the match rate and the firms left unmatched; keep delisted firms; use accounting data as they were known at the time, not as restated later | [`finman-empirical-design`](../skills/finman-empirical-design/SKILL.md) |
| Attrition table | The count dropped at each screen, from the raw universe to the estimation sample. "Standard filters" is not an answer | [`finman-empirical-design`](../skills/finman-empirical-design/SKILL.md) |
| Stata `csdid`, `eventstudyinteract`, `bacondecomp` ([`code/`](code/)) | Rules that reached firms or states at different dates, with an event-study figure showing the years before | [`finman-identification`](../skills/finman-identification/SKILL.md) |
| Stata `ivreg2`, `weakivtest`, `weakiv` | Instruments for policies firms choose, such as leverage, payout or board structure: first-stage strength, and inference that holds when it is modest | [`finman-identification`](../skills/finman-identification/SKILL.md) |
| Stata `psacalc`, or `oster_delta` in StatsPAI ([guide](shared/empirical-methods/execution-with-mcp.md)) | The objection that an omitted firm characteristic drives the result. One bound says more than another set of controls | [`finman-robustness`](../skills/finman-robustness/SKILL.md) |
| Stata `boottest` | Standard errors when treatment is assigned to a few states or industries | [`finman-empirical-design`](../skills/finman-empirical-design/SKILL.md) |
| Factor regressions, Fama–MacBeth with the Shanken correction | Return papers: alphas after known factors, and returns after realistic trading costs | [`finman-empirical-design`](../skills/finman-empirical-design/SKILL.md) |
| `romano_wolf` or `benjamini_hochberg` in StatsPAI | Return papers that screened many signals: say how many, and report what survives | [`finman-empirical-design`](../skills/finman-empirical-design/SKILL.md) |
| Internet appendix with an index | Winsorization and control-set tables, full variable definitions and secondary samples, numbered IA.1, IA.2 and each tied to a sentence in the paper | [`finman-internet-appendix`](../skills/finman-internet-appendix/SKILL.md) |
| Journal of Corporate Finance, JFQA, Journal of Banking & Finance | Finding the two or three closest papers, and checking whether a specialist journal has the better claim | [`finman-literature-positioning`](../skills/finman-literature-positioning/SKILL.md) |
| Financial Management Dataverse | Programs, with data or pseudo-data, after acceptance. Encouraged, not required | [`finman-internet-appendix`](../skills/finman-internet-appendix/SKILL.md) |
| FMA submission form, then Wiley Research Exchange | The two steps of submission, in that order. Check that the files arrived at the second | [`finman-submission`](../skills/finman-submission/SKILL.md) |
| `tools/preflight.py` in this repository | References, exhibit numbering, standard-error notes, and abstract numbers traced to the tables | [`finman-submission`](../skills/finman-submission/SKILL.md) |

Fees and official pages are in [`official-source-map.md`](official-source-map.md).
