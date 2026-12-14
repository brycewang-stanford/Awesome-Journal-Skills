# Replaying a change of statistical scope

Run from the **pack root**, using Python 3.10+ with no packages or network access:

```sh
python resources/code/check_bridge.py
python resources/code/check_bridge.py resources/worked-examples/wrong-base.csv
python -m unittest discover -s resources/code -p "test_bridge.py" -v
```

The first command reads the invented [bridge.csv](../worked-examples/bridge.csv) and returns 0 for two arithmetic matches. The second deliberately returns 1 for an inconsistent growth figure. A malformed input, missing restated base, duplicate item or nonpositive restated denominator returns 2. Do not continue as if a partially read file passed.

**CSV contract.** Use UTF-8 and the header `item,old_base,restated_base,current,growth_pct` in that order. The first column is a short non-identifying row ID; the next three are additive levels in one unit. The last column holds the displayed percentage, e.g. `6.25` for 6.25%, not `0.0625`. Use plain decimal values; this demonstration bounds significant digits and absolute adjusted exponents at 24. It rounds calculated growth to two decimal places, half up. The rounding convention belongs to this example, not to the journal.

The script reads only one CSV and prints the row ID and numerical comparisons locally. Use cleared aggregates. It cannot validate the restatement itself, a chain-linked decomposition, data rights, causal identification, anonymous files or editorial acceptance. For a missing middle cell, report that the comparable change cannot be checked. Do not insert a guessed number.

[Worked interpretation](../worked-examples/bridge.md) · [Article-level handoff](../worked-examples/handoff.md)
