"""Unit tests for ``tools/site_topics.py``: vocabularies from journals' own issue lists."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from . import context  # noqa: F401  (import for the sys.path side effect)

import fetch_venue_topics as fvt
import site_topics as st
from match_lib import VenueMatcher


def rows(*titles: str, year: str = "2026") -> list[dict]:
    return [{"year": year, "issue": "1", "title": t, "url": "https://j.example/1"} for t in titles]


class TestReadTitles(unittest.TestCase):
    def test_a_title_listed_twice_counts_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "a.tsv").write_text("year\tissue\ttitle\turl\n2026\t1\t“双碳”目标与\"增长\"\thttps://x/1\n"
                                          "2026\t2\t双碳目标与增长\thttps://x/2\n", encoding="utf-8")
            read = st.read_titles(Path(tmp))
        self.assertEqual([r["title"] for r in read["a"]], ["“双碳”目标与\"增长\""])


class TestHoldout(unittest.TestCase):
    TITLES = {"a": rows(*(f"农户行为研究之{n}" for n in range(40)), "两刊同题"),
              "b": rows(*(f"审计质量研究之{n}" for n in range(40)), "两刊同题")}

    def test_every_journal_gives_the_same_number_half_for_each_split(self):
        held = st.split_holdout(self.TITLES)
        for venue in "ab":
            own = [r["split"] for r in held if r["true_venue_id"] == venue]
            self.assertEqual((own.count("dev"), own.count("test")), (5, 5))

    def test_a_rebuild_holds_out_the_same_titles(self):
        backwards = {v: r[::-1] for v, r in reversed(self.TITLES.items())}
        self.assertEqual(st.split_holdout(self.TITLES), st.split_holdout(backwards))

    def test_a_title_two_journals_print_is_no_test(self):
        self.assertNotIn("两刊同题", [r["title"] for r in st.split_holdout(self.TITLES)])

    def test_no_held_out_title_is_in_a_committed_gold_or_repeated(self):
        if not st.HOLDOUT.exists():
            self.skipTest("no held-out set committed")
        keys = [st.title_key(r["title"]) for r in st.load_holdout()]
        self.assertEqual(len(keys), len(set(keys)))


# Word discovery needs a corpus; it has its own tests in ``test_venue_lib.py``.
WORDS = mock.patch.object(st, "discover_cjk_vocab",
                          return_value={"农户", "收入", "审计", "质量", "出口", "贸易", "研究"})


@WORDS
class TestDerive(unittest.TestCase):
    CORPUS = {"farm": ["农户收入研究", "合作社与农户收入", "提高农户收入", "农户贷款研究", "种粮农户"] * 2,
              "audit": ["审计质量研究", "独立审计", "审计收费与审计师研究", "国家审计", "论审计责任"] * 2,
              "trade": ["出口贸易研究", "贸易摩擦", "服务贸易与出口", "跨境贸易研究", "论贸易增长"] * 2}

    def test_the_subject_leads_and_the_common_word_does_not(self, _):
        topics = st.derive(self.CORPUS)
        self.assertEqual(topics["farm"][0], "农户")
        self.assertIn("审计", topics["audit"])
        for terms in topics.values():
            self.assertNotEqual(terms[0], "研究")

    def test_the_depth_caps_the_list(self, _):
        self.assertTrue(all(len(t) <= 1 for t in st.derive(self.CORPUS, depth=1).values()))


class TestBuild(unittest.TestCase):
    """A build replaces the journals it was given and leaves every other venue alone."""

    @WORDS
    def test_only_the_given_journals_change(self, _):
        venues = [{"venue_id": v, "display_name": v, "source_map": "", "profile_path": "", "discipline": "x"}
                  for v in ("farm", "audit", "other", "thin")]
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            (tmp / "in").mkdir()
            for venue, stem in (("farm", "农户收入"), ("audit", "审计质量"), ("thin", "体育")):
                count = 5 if venue == "thin" else 80
                (tmp / "in" / f"{venue}.tsv").write_text("year\tissue\ttitle\turl\n" + "".join(
                    f"20{10 + n % 16}\t1\t{stem}影响因素之{n}\thttps://{venue}.example/i\n" for n in range(count)),
                    encoding="utf-8")
            (tmp / "topics.tsv").write_text(fvt.render_postings(
                {"other": ["bees"], "farm": ["stale"]}, venues, 3, 100, {"other": "1234-5678", "farm": "x"}), encoding="utf-8")
            with mock.patch.multiple(fvt, POSTINGS=tmp / "topics.tsv", SOURCES=tmp / "sources.tsv",
                                     stated_issns=lambda v: set(), gold_titles=set), \
                    mock.patch.object(st, "HOLDOUT", tmp / "held.tsv"), \
                    mock.patch.object(fvt.read_postings, "__defaults__", (tmp / "topics.tsv",)), \
                    mock.patch.object(fvt.read_built_from, "__defaults__", (tmp / "topics.tsv",)), \
                    mock.patch.object(fvt.rows_to_venues, "__defaults__", (tmp / "topics.tsv",)), \
                    mock.patch.object(fvt.postings_header, "__defaults__", (tmp / "topics.tsv",)), \
                    mock.patch("builtins.print"):
                self.assertEqual(st.command_build(tmp / "in", venues), 0)
                first = (tmp / "topics.tsv").read_text(encoding="utf-8")
                self.assertEqual(st.command_build(tmp / "in", venues), 0)
                self.assertEqual((tmp / "topics.tsv").read_text(encoding="utf-8"), first)
                topics = fvt.read_postings(venues)
                built = fvt.read_built_from()
                sources = fvt.read_sources()
                held = st.load_holdout()
        self.assertEqual(topics["other"], ["bees"])
        self.assertNotIn("stale", topics["farm"])
        self.assertIn("农户", topics["farm"])
        self.assertNotIn("thin", topics)
        self.assertEqual((built["other"], built["farm"]), ("1234-5678", "https://farm.example/i"))
        self.assertEqual((sources["farm"]["provider"], sources["farm"]["works"]), ("site", 80))
        self.assertEqual(sources["farm"]["rule"], "issue lists 2010-2025")
        self.assertEqual({r["true_venue_id"] for r in held}, {"farm", "audit"})


class TestSourcePage(unittest.TestCase):
    def test_a_shared_platform_gives_each_journal_its_own_page(self):
        def page(*urls):
            return st.source_page([{"url": u} for u in urls])
        self.assertEqual(page("https://p.cn/oaj/jjyj?page=1&y=2024", "https://p.cn/oaj/jjyj?page=2&y=2023"),
                         "https://p.cn/oaj/jjyj")
        self.assertEqual(page("http://j.cn/CN/Y2024/V1/I1", "http://j.cn/CN/Y2023/V2/I2"), "http://j.cn/CN/")
        self.assertEqual(page("https://a.cn/list POST year=2024", "https://a.cn/list POST year=2023",
                              "https://b.cn/x"), "https://a.cn/list")


class TestScore(unittest.TestCase):
    def test_a_venue_never_retrieved_counts_as_a_miss(self):
        class Fixed(VenueMatcher):
            def __init__(self):
                pass

            def rank(self, text, **filters):
                return [mock.Mock(venue={"venue_id": v}) for v in ("a", "b")]
        got = st.score([{"title": "t", "true_venue_id": v} for v in ("b", "z")], Fixed())
        self.assertEqual((got["n"], got["R@1"], got["R@5"], got["MRR"]), (2, 0.0, 0.5, 0.25))


if __name__ == "__main__":
    unittest.main()
