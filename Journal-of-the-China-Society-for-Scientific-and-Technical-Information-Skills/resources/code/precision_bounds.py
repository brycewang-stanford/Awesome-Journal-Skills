"""Sharp paired bounds for precision@k with incomplete binary judgments.

A missing document judgment may be 0 or 1, but it must take the same value
for both runs of a query. This is not a confidence interval or a recall metric.
Only Python's standard library is needed.
"""

import argparse
import json
from pathlib import Path


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key!r}")
        result[key] = value
    return result


def identifier(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def top(row, key, k):
    ranked = row.get(key)
    if not isinstance(ranked, list) or len(ranked) < k:
        raise ValueError(f"{key}: supply at least {k} document IDs")
    ids = ranked[:k]
    if not all(map(identifier, ids)) or len(set(ids)) != k:
        raise ValueError(f"{key}: top {k} requires distinct, nonblank string IDs")
    return set(ids)


def paired_bounds(row, k):
    old = top(row, "baseline", k)
    new = top(row, "candidate", k)
    labels = row.get("qrels")
    if not isinstance(labels, dict) or not all(
        identifier(doc) and type(label) is int and label in (0, 1)
        for doc, label in labels.items()
    ):
        raise ValueError("qrels must map document IDs to integers 0 or 1; omit unjudged IDs")

    def precision(docs):
        relevant = sum(labels.get(doc, 0) for doc in docs)
        return [relevant / k, (relevant + len(docs - labels.keys())) / k]

    # P@k ignores within-cutoff order. Shared unjudged documents cancel
    # exactly; subtracting the two marginal intervals would be too loose.
    gain = new - old
    loss = old - new
    known = sum(labels.get(doc, 0) for doc in gain) - sum(labels.get(doc, 0) for doc in loss)
    low = known - len(loss - labels.keys())
    high = known + len(gain - labels.keys())
    return {
        "query_id": row["query_id"],
        "baseline": precision(old),
        "candidate": precision(new),
        "delta": [low / k, high / k],
        "judge_for_delta": sorted((gain | loss) - labels.keys()),
        "unjudged_shared": sorted((old & new) - labels.keys()),
    }, low, high


def audit(payload):
    if not isinstance(payload, dict):
        raise ValueError("expected a JSON object")
    k = payload.get("k")
    if type(k) is not int or k <= 0:
        raise ValueError("k must be a positive integer")
    rows = payload.get("queries")
    if not isinstance(rows, list) or not rows:
        raise ValueError("queries must be a nonempty list")
    seen = set()
    pairs = []
    total_low = total_high = 0
    for row in rows:
        if not isinstance(row, dict) or not identifier(row.get("query_id")):
            raise ValueError("each query needs a nonblank string query_id")
        query_id = row["query_id"]
        if query_id in seen:
            raise ValueError(f"duplicate query_id: {query_id!r}")
        seen.add(query_id)
        pair, low, high = paired_bounds(row, k)
        pairs.append(pair)
        total_low += low
        total_high += high
    # Sum integer numerators before dividing: an exact tie must stay zero.
    count = k * len(pairs)
    mean = [total_low / count, total_high / count]
    return {"k": k, "queries": pairs, "macro_delta": mean}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="paired rankings and binary qrels in JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
        print(json.dumps(audit(data), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
