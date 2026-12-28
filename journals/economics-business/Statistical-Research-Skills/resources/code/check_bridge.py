"""Reconcile a two-period scope change in additive levels, using synthetic data by default."""

from __future__ import annotations

import argparse
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, localcontext
from pathlib import Path
import re
import sys

FIELDS = ("item", "old_base", "restated_base", "current", "growth_pct")
EXAMPLE = Path(__file__).resolve().parent.parent / "worked-examples" / "bridge.csv"


def decimal_field(row: dict[str, str], key: str) -> Decimal:
    """Accept finite decimal inputs, with a bound for this small check."""
    raw = row[key].strip()
    if not raw:
        raise ValueError(f"missing {key}")
    if not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)", raw):
        raise ValueError(f"invalid {key}: expected a plain decimal")
    try:
        value = Decimal(raw)
    except InvalidOperation as exc:
        raise ValueError(f"invalid {key}") from exc
    if not value.is_finite() or abs(value.adjusted()) > 24 or len(value.as_tuple().digits) > 24:
        raise ValueError(f"non-finite or out-of-range {key}")
    return value


def check(row: dict[str, str]) -> tuple[bool, str]:
    """Compare reported growth on a common basis, rounding only at display."""
    if set(row) != set(FIELDS) or None in row.values():
        raise ValueError("malformed row")
    old, restated, current, printed = (decimal_field(row, k) for k in FIELDS[1:])
    if restated <= 0:
        raise ValueError("restated_base must be positive for this growth comparison")
    with localcontext() as context:
        context.prec = 130
        basis = restated - old
        change = current - restated
        expected = (change * 100 / restated).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return expected == printed, (
            f"basis={basis} change={change} total={current - old} "
            f"expected_pct={expected} reported_pct={printed}"
        )


def audit(path: Path) -> int:
    bad = False
    seen: set[str] = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source, strict=True)
        if rows.fieldnames != list(FIELDS):
            raise ValueError(f"expected header: {','.join(FIELDS)}")
        for row in rows:
            name = (row["item"] or "").strip()
            if not name or name in seen:
                raise ValueError(f"line {rows.line_num}: missing or duplicate item")
            seen.add(name)
            try:
                ok, detail = check(row)
            except ValueError as exc:
                raise ValueError(f"line {rows.line_num}: {exc}") from exc
            print(f"{'MATCH' if ok else 'MISMATCH'} {name}: {detail}")
            bad |= not ok
    if not seen:
        raise ValueError("no observations")
    return int(bad)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", nargs="?", type=Path, default=EXAMPLE)
    args = parser.parse_args()
    try:
        return audit(args.csv_path)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"INPUT ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
