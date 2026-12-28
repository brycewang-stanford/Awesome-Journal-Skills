# External Tools for Journal of Law, Economics, and Organization

What a paper on governance or institutions needs to have at hand, taken from the sources, designs and checks the `jleo-*` skills discuss. A pure theory paper needs only the last group and the row on models.

## Sources on institutions

| Tool or source | Use |
|----------------|-----|
| Procurement and firm contracts | Read the clauses to code governance form (arm's length, hybrid, integrated), duration and price terms. Note which contracts are confidential and tell the editor at submission |
| Court dockets and case files | Who heard which case, how it was assigned, whether it settled. Settlement brings selection back in even when assignment was random |
| Legislative votes, committee assignments, agency rulings | Evidence on delegation, agenda control and separation of powers |
| Constitutional and statutory texts | Date a reform and find out why it came when it did; the timing argument depends on it |
| Firm transaction and ownership records | Which trades sit inside the firm and which outside, with proxies for asset specificity and uncertainty |
| Coding manual, sample documents, a second coder | Any index of asset specificity, governance form or judicial independence built by hand. Double-code a subsample and report agreement, for example Cohen's kappa |

## Estimation and checks

| Tool or source | Use |
|----------------|-----|
| Balance table for case or judge assignment | Shows that assignment was as good as random; start from [`02_descriptive.do`](code/stata/02_descriptive.do) |
| `ivreg2`, `weakivtest`, `weakiv` | An instrument for a governance form the parties chose: strength of the first stage and an Anderson–Rubin interval; see [`04_iv.do`](code/stata/04_iv.do) |
| `csdid`, `eventstudyinteract`, `bacondecomp` | Institutional reforms adopted at different dates, with leads that would show anticipation; see [`03_did_modern.do`](code/stata/03_did_modern.do) |
| `boottest` or randomization inference | Few reforms, states or courts. The wild cluster bootstrap is in [`08_robustness.do`](code/stata/08_robustness.do) |
| `psacalc` (Oster's δ) | How strong unobserved selection into the governance form would have to be to undo the result |
| Plot of the outcome against asset specificity, split by governance form | Shows where one form starts to beat the other, which a regression table hides |
| A model from the paper's own tradition (transaction costs, incomplete contracts, agency, political agency) | Write the comparative statics down before looking at results; keep the general case and proofs in the appendix |

## Before submission

| Tool or source | Use |
|----------------|-----|
| Editorial Express (https://editorialexpress.com/jleo) | The only route in: PDF only, US$100 fee, no fee for an invited revision |
| Anonymity check of text and PDF properties | Review is double-anonymized and the submission page does not say how to anonymize |
| PDF ReadMe with a list of files, programs and logs | JLEO requires release of data, programs and logs for quantitative papers; layout in [`jleo-replication-package`](../skills/jleo-replication-package/SKILL.md) |
| `tools/preflight.py` with `--venue jleo-skills` (in a clone of this repository) | Checks the file against the limits in [`official-source-map.md`](official-source-map.md), such as the 150-word abstract |
| Journal of Law and Economics, Journal of Legal Studies, American Law and Economics Review, Organization Science | Search for the nearest paper and write the paragraph on why yours explains an organization and theirs does not |
