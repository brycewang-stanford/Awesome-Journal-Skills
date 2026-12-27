"""The clone audit skips pairs that cannot matter; the ones it reports must not change."""

from __future__ import annotations

import itertools
import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import clone_audit  # noqa: E402


class TestFindPairs(unittest.TestCase):
    def test_skipping_by_size_keeps_the_same_top_pairs(self):
        rng = random.Random(7)
        docs = [
            clone_audit.SkillDoc(
                path=clone_audit.ROOT / f"Pack-{i}/skills/s/SKILL.md", group="g",
                normalized="",
                shingles=frozenset(str(rng.randrange(60)) for _ in range(rng.randrange(1, 50))))
            for i in range(60)
        ]
        every = sorted(
            ((clone_audit.jaccard(a.shingles, b.shingles),
              clone_audit.rel(a.path), clone_audit.rel(b.path))
             for a, b in itertools.combinations(docs, 2)), reverse=True)
        found = [(p.score, clone_audit.rel(p.left), clone_audit.rel(p.right))
                 for p in clone_audit.find_pairs(docs, top=15)]
        self.assertEqual([f[0] for f in found], [e[0] for e in every[:15]])
        self.assertTrue(set(found) <= set(every))


if __name__ == "__main__":
    unittest.main()
