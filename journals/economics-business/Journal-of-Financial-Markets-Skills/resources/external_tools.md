# External Tools for Journal of Financial Markets

At JFM the argument is often about measurement. For each measure, write down the feed, the filters and the horizon before the first regression.

## Market data

| Tool or source | Use |
|----------------|-----|
| TAQ | US equity trades and quotes. Drop corrected and cancelled trades and locked or crossed quotes, and state how trades were matched to the prevailing quote |
| LOBSTER or Nasdaq ITCH | Rebuild the order book for depth, cancellations and queue position, which TAQ cannot show |
| TRACE | Corporate-bond trades reported by dealers. Reports arrive late and large sizes are capped, so use round-trip costs instead of quoted spreads |
| BrokerTec, EBS | Treasury and FX trading. Name the platform: there is no single market-wide spread |
| Exchange and regulator notices | Date the announcement and the start of a tick-size change, a circuit breaker or a new venue, and see which stocks were assigned |

## Measures

| Tool or source | Use |
|----------------|-----|
| Lee–Ready, tick rule, bulk volume classification | Sign trades, and state the likely error. Show that the main result does not depend on the rule |
| Effective spread, realized spread and price impact | Split what a trade costs into what the liquidity supplier keeps and what is lost to better-informed traders. State the horizon |
| Kyle's lambda | Price response to signed order flow. Report the sampling interval |
| Amihud, Roll, Corwin–Schultz | Daily proxies for long samples or markets without quotes. They cannot support an intraday claim |
| PIN and VPIN | Informed trading. The likelihood has many local maxima: record the solver, the starting values and the share of stock-periods that fail to converge |

## Estimation and records

| Tool or source | Use |
|----------------|-----|
| Two-way clustering by stock and by day (`reghdfe`) | Default for a stock-by-day panel, where liquidity persists within a stock and all stocks share daily shocks |
| Newey–West standard errors | Time-series regressions and overlapping horizons. State the lag length |
| `boottest` | Inference when a rule reaches only a few venues |
| `csdid`, `did_imputation` ([`03_did_modern.do`](code/stata/03_did_modern.do)) | Estimate a rule that arrives in waves, and check that untreated stocks do not respond through shared liquidity suppliers |
| [Code kit](code/) | Covers panel, instrument and discontinuity designs. It does not clean tick data, sign trades or build spreads; those scripts are yours to write and document |
| Internet Appendix codebook | Give each filter, measure and solver setting, and the vendor, product and query for data you cannot share ([`jfm-internet-appendix`](../skills/jfm-internet-appendix/SKILL.md)) |
| Elsevier submission system (https://submit.elsevier.com/JFM) | Submit with the title page separate from the anonymized manuscript. Depositing data is encouraged, not required (Option B) |
| [Exemplar library](exemplars/library.md) | See which measures and shocks earlier JFM papers on your market used |
