"""Local consistency checks for CJoE authors. No manuscript input or network calls."""
from __future__ import annotations

import argparse
import json
import math
from datetime import datetime, timezone


def counts(attempted: int, valid: int, covered: int) -> dict:
    """Summarise existing counts; never impute coverage for failed draws."""
    if not (attempted > 0 and 0 <= covered <= valid <= attempted):
        raise ValueError("need attempted > 0 and 0 <= covered <= valid <= attempted")
    p = covered / valid if valid else None
    # The plug-in MCSE degenerates at the endpoints; don't suggest certainty.
    mcse = math.sqrt(p * (1 - p) / valid) if valid and 0 < covered < valid else None
    return {
        "attempted": attempted,
        "valid": valid,
        "covered": covered,
        "failed": attempted - valid,
        "failure_share": (attempted - valid) / attempted,
        "coverage_given_valid": p,
        "covered_per_attempt": covered / attempted,
        "mcse_given_valid_if_independent": mcse,
        "status": "inspect_failures" if valid < attempted else "counts_consistent",
    }


def as_utc(raw: str) -> datetime:
    """A calendar date alone cannot establish availability at forecast time."""
    if "T" not in raw:
        raise ValueError("use an ISO timestamp with T, time and UTC offset")
    stamp = datetime.fromisoformat(raw.removesuffix("Z") + ("+00:00" if raw.endswith("Z") else ""))
    if stamp.utcoffset() is None:
        raise ValueError("UTC offset required, for example +08:00")
    return stamp.astimezone(timezone.utc)


def vintage(origin: str, first_release: str, used_release: str, last_label: str) -> dict:
    """Compare release times, not the economic periods they describe."""
    point, first, used, label = map(as_utc, (origin, first_release, used_release, last_label))
    if used < first:
        raise ValueError("used release cannot precede first release of the same series value")
    late = []
    tied = []
    for name, stamp in (("used_release", used), ("last_label", label)):
        if stamp > point:
            late.append(name)
        elif stamp == point:
            tied.append(name)
    return {
        "origin_utc": point.isoformat(),
        "first_release_after_origin": first > point,
        "after_origin": late,
        "at_origin_verify_order": tied,
        "status": "look_ahead" if late else "verify_order" if tied else "timestamps_consistent",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="check", required=True)
    mc = sub.add_parser("counts", help="Audit Monte Carlo coverage denominators")
    for field in ("attempted", "valid", "covered"):
        mc.add_argument("--" + field, type=int, required=True)
    vt = sub.add_parser("vintage", help="Audit one predictor's vintage and final training label")
    for field in ("origin", "first-release", "used-release", "last-label"):
        vt.add_argument("--" + field, required=True, metavar="ISO_TIMESTAMP")
    args = vars(parser.parse_args(argv))
    check = args.pop("check")
    try:
        result = counts(**args) if check == "counts" else vintage(**args)
    except (ValueError, OverflowError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, sort_keys=True, allow_nan=False))
    return int(result["status"] not in {"counts_consistent", "timestamps_consistent"})


if __name__ == "__main__":
    raise SystemExit(main())
