"""Run from the pack root: python3 resources/code/test_precision_bounds.py."""

import itertools
import json
import unittest
from pathlib import Path

from precision_bounds import audit, unique_keys


class TestBounds(unittest.TestCase):
    def test_fixture(self):
        path = Path(__file__).with_name("paired.json")
        result = audit(json.loads(path.read_text(encoding="utf-8")))
        first, second = result["queries"]
        self.assertEqual(first["candidate"], [0.5, 1.0])
        self.assertEqual(first["delta"], [0.0, 0.5])
        self.assertEqual(first["judge_for_delta"], ["c"])
        self.assertEqual(second["unjudged_shared"], ["d"])
        self.assertEqual(second["delta"], [-0.5, -0.5])
        self.assertEqual(result["macro_delta"], [-0.25, 0.0])

    def test_all_partial_labels_against_brute_force(self):
        for states in itertools.product([None, 0, 1], repeat=3):
            qrels = {d: x for d, x in zip("abc", states) if x is not None}
            row = dict(query_id="q", baseline=["a", "b"], candidate=["b", "c"], qrels=qrels)
            bounds = audit({"k": 2, "queries": [row]})["queries"][0]
            unknown = [d for d in "abc" if d not in qrels]
            exact = []
            for values in itertools.product([0, 1], repeat=len(unknown)):
                labels = {**qrels, **dict(zip(unknown, values))}
                exact.append((labels["c"] - labels["a"]) / 2)
            self.assertEqual(bounds["delta"], [min(exact), max(exact)])

    def test_exact_macro_tie(self):
        baseline = [f"b{i}" for i in range(10)]
        candidate = [f"c{i}" for i in range(10)]
        rows = []
        for i, (old, new) in enumerate([(0, 1), (0, 2), (3, 0)]):
            qrels = {doc: int(j < old) for j, doc in enumerate(baseline)}
            qrels.update({doc: int(j < new) for j, doc in enumerate(candidate)})
            rows.append(dict(query_id=str(i), baseline=baseline, candidate=candidate, qrels=qrels))
        self.assertEqual(audit({"k": 10, "queries": rows})["macro_delta"], [0.0, 0.0])

    def test_bad_inputs(self):
        row = dict(query_id="q", baseline=["a", "b"], candidate=["c", "d"], qrels={})
        for malformed in [dict(row, baseline=["a", "a"]), dict(row, candidate=["c"]),
                          dict(row, qrels={"a": True}), dict(row, qrels={"a": 2}),
                          dict(row, query_id="")]:
            with self.assertRaises(ValueError):
                audit({"k": 2, "queries": [malformed]})
        for payload in [{"k": 2, "queries": [row, row]}, {"k": True, "queries": [row]},
                        {"k": 2, "queries": []}]:
            with self.assertRaises(ValueError):
                audit(payload)
        with self.assertRaises(ValueError):
            json.loads('{"a": 1, "a": 0}', object_pairs_hook=unique_keys)


if __name__ == "__main__":
    unittest.main()
