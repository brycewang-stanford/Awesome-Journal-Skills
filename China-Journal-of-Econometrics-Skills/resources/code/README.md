# Local consistency checks · 本地核对

Use Python 3.10+ from this directory. No packages, account, network or manuscript file are required. These commands operate on existing aggregate counts or timestamps, not raw observations. Run them locally; do not share submission contents or confidential logs with public AI systems.

```bash
python -B -m unittest -v test_audit
python -B audit.py counts --attempted 1000 --valid 950 --covered 912
python -B audit.py vintage --origin 2025-04-30T09:30:00+08:00 --first-release 2025-04-15T09:00:00+08:00 --used-release 2025-05-08T09:00:00+08:00 --last-label 2025-04-15T09:00:00+08:00
```

The last two commands deliberately return **1** on the synthetic problem cases. See the [worked runs](../worked-examples/README.md) for clean controls. A successful parse writes one JSON object to stdout. Exit status 0 means no inconsistency was signaled by this check, 1 requests human inspection and 2 indicates an invalid input. A clean status does not mean a result is credible or publishable.

## counts

- `attempted` is the total number of replications, including numerical failures; `valid` is the number with usable intervals; `covered` is the count covering the known target among those intervals. The checker rejects impossible counts.
- `coverage_given_valid` is conditional on success; `covered_per_attempt` counts a failure as no covered interval, not an estimate of what the missing interval would have done.
- `mcse_given_valid_if_independent` is a plug-in standard error for independent Bernoulli coverage indicators among valid runs. It is `null` at the boundaries or with no valid replications. It does not correct nonrandom convergence failures or estimate the covariance between paired methods.

## vintage

All four timestamps require `T` and an explicit UTC offset or `Z`. Provide the first release of the predictor value, the release of the actual vintage used, the availability time of the latest training outcome and the forecast origin. Use the time the author could access information if later than the nominal publication time. Do not use file modification dates.

A release later than the origin is flagged, a tie requires manual ordering, and an impossible release sequence is invalid. Check each predictor and origin separately. The utility cannot find missing rows, misreported dates, unrecorded feature selection, revisions elsewhere in the pipeline or excess tuning on the test set.
