"""Unit tests for the alias matcher behind the resubmission ladder.

`gen_ladder` builds the venue-adjacency graph by scanning every pack's prose for the
names of other venues. That scan runs 743 aliases over the whole corpus, so it uses a
hand-rolled Aho-Corasick automaton — no dependency, and one pass instead of 743. Two
things can go wrong with it and neither shows up as a crash:

* a **missed** alias silently thins the ladder, and
* a **spurious** alias wires two unrelated venues together, which is worse: the ladder
  is advice about where to send a rejected paper next.

The substring trap is the concrete one. "AER" occurs inside "AERONAUTICS"; matching raw
substrings once made every aerospace pack adjacent to the American Economic Review.
"""

from __future__ import annotations

import csv
import unittest

from . import context  # noqa: F401  (import for the sys.path side effect)

from gen_ladder import (INDEX, OTHER_MEANINGS, OUT, WRITTEN_NAMES, alias_automaton, alias_mentions,
                        aliases_for, counts_as_mention, owners)


def mentions(text: str, aliases: list[str]) -> set[str]:
    return set(alias_mentions(text, alias_automaton(aliases)))


class TestAliasMatching(unittest.TestCase):
    def test_finds_a_free_standing_name(self):
        self.assertEqual(
            mentions("Consider submitting to the Journal of Finance next.",
                     ["Journal of Finance"]),
            {"Journal of Finance"})

    def test_finds_several_aliases_in_one_pass(self):
        found = mentions("Alternatives include QJE, AER and the Review of Economic Studies.",
                         ["QJE", "AER", "Review of Economic Studies"])
        self.assertEqual(found, {"QJE", "AER", "Review of Economic Studies"})

    def test_an_acronym_inside_a_longer_word_is_not_a_mention(self):
        # The failure this guard exists for: "AER" inside "AERONAUTICS".
        self.assertEqual(mentions("Journal of AERONAUTICS and space", ["AER"]), set())

    def test_a_name_touching_punctuation_still_matches(self):
        # Only letters and digits block a boundary; a comma or bracket does not.
        self.assertEqual(mentions("(AER), among others", ["AER"]), {"AER"})
        self.assertEqual(mentions("AER.", ["AER"]), {"AER"})

    def test_a_trailing_letter_blocks_the_match(self):
        self.assertEqual(mentions("AERx", ["AER"]), set())

    def test_a_leading_letter_blocks_the_match(self):
        self.assertEqual(mentions("xAER", ["AER"]), set())

    def test_a_chinese_alias_matches_without_a_word_boundary(self):
        # Chinese prose has no spaces, so the Latin boundary rule cannot apply to it.
        self.assertEqual(mentions("可以考虑投稿《经济研究》或其他期刊", ["经济研究"]),
                         {"经济研究"})

    def test_an_alias_that_is_a_prefix_of_another_is_still_found(self):
        # The automaton's failure links exist for exactly this: a shorter alias ending
        # inside a longer one must still be reported.
        found = mentions("the Journal of Finance and Economics is separate",
                         ["Journal of Finance", "Journal of Finance and Economics"])
        self.assertIn("Journal of Finance and Economics", found)

    def test_a_name_inside_a_longer_venue_name_is_not_a_mention(self):
        # "AER: Insights" names one journal, and it is not the AER. The same shape made
        # 中国软科学 count as a mention of 软科学.
        self.assertEqual(mentions("try AER: Insights first", ["AER", "AER: Insights"]),
                         {"AER: Insights"})
        self.assertEqual(mentions("可投《中国软科学》", ["软科学", "中国软科学"]),
                         {"中国软科学"})

    def test_one_written_name_is_one_mention(self):
        # Both spellings are aliases of one journal; counting both would double its edge.
        found = list(alias_mentions(
            "AEJ: Applied Economics",
            alias_automaton(["AEJ: Applied", "AEJ: Applied Economics"])))
        self.assertEqual(found, ["AEJ: Applied Economics"])

    def test_the_shorter_name_still_counts_where_it_stands_alone(self):
        found = list(alias_mentions("AER: Insights, then the AER",
                                    alias_automaton(["AER", "AER: Insights"])))
        self.assertEqual(found, ["AER: Insights", "AER"])

    def test_a_name_used_as_an_adjective_is_not_a_mention(self):
        # "An AER:Insights-style short paper" describes a format. All 14 times the
        # Economic Journal pack writes that name, it is this one.
        for text in ("an AER:Insights-style paper", "the **AER:Insights** style",
                     "the AER:Insights style — short"):
            with self.subTest(text=text):
                self.assertEqual(mentions(text, ["AER:Insights"]), set())
        self.assertEqual(mentions("AER:Insights stylesheets", ["AER:Insights"]),
                         {"AER:Insights"})

    def test_an_absent_alias_is_not_invented(self):
        self.assertEqual(mentions("no venues named here", ["QJE"]), set())

    def test_an_empty_corpus_yields_nothing(self):
        self.assertEqual(mentions("", ["QJE"]), set())


class TestAliasesFor(unittest.TestCase):
    def row(self, display_name: str, venue_id: str = "some-venue") -> dict:
        return {"display_name": display_name, "venue_id": venue_id}

    def test_a_long_english_name_is_its_own_alias(self):
        aliases = aliases_for(self.row("Quarterly Journal of Economics"), "")
        self.assertIn("Quarterly Journal of Economics", aliases)

    def test_a_chinese_name_is_an_alias(self):
        self.assertIn("经济研究", aliases_for(self.row("经济研究"), ""))

    def test_a_declared_acronym_that_fits_the_name_is_an_alias(self):
        aliases = aliases_for(
            self.row("Quarterly Journal of Economics", "quarterly-journal-of-economics"),
            "The Quarterly Journal of Economics (QJE) publishes ...")
        self.assertIn("QJE", aliases)

    def test_a_society_acronym_that_fits_nothing_is_not_an_alias(self):
        # "Anesthesiology (ASA)" is the American Society of Anesthesiologists. Left
        # unguarded, it made every sociology pack look adjacent to Anesthesiology.
        aliases = aliases_for(self.row("Anesthesiology", "anesthesiology"),
                              "Anesthesiology (ASA) is published by ...")
        self.assertNotIn("ASA", aliases)

    def test_aliases_shorter_than_three_characters_are_dropped(self):
        self.assertTrue(all(len(a) >= 3 for a in aliases_for(self.row("AI"), "")))

    def test_a_short_generic_english_name_is_not_an_alias_on_its_own(self):
        # A common short word as a venue name would match everywhere. Only long names
        # and acronym-shaped ones become aliases.
        self.assertNotIn("Science", aliases_for(self.row("Science", "science"), ""))

    def test_an_aej_journal_is_found_however_its_colon_is_written(self):
        # The index calls it "AEJ Applied Economics"; the packs write "AEJ: Applied".
        aliases = sorted(aliases_for(
            self.row("AEJ Applied Economics", "aej-applied-economics"), ""))
        for text in ("AEJ Applied Economics", "AEJ: Applied Economics", "AEJ: Applied",
                     "AEJ:Applied", "AEJ Applied",
                     "American Economic Journal: Applied Economics"):
            with self.subTest(text=text):
                self.assertEqual(len(list(alias_mentions(
                    f"send it to {text} next", alias_automaton(aliases)))), 1)

    def test_one_aej_journal_is_not_another(self):
        aliases = sorted(aliases_for(
            self.row("AEJ Applied Economics", "aej-applied-economics"), ""))
        for text in ("AEJ: Macro", "AEJ: Economic Policy", "Applied Economics",
                     "the AEJ applied a new rule"):
            with self.subTest(text=text):
                self.assertEqual(mentions(text, aliases), set())

    def test_an_ampersand_and_the_word_and_are_the_same_name(self):
        self.assertIn("Past and Present", aliases_for(self.row("Past & Present"), ""))
        self.assertIn("Journal of Banking & Finance",
                      aliases_for(self.row("Journal of Banking and Finance"), ""))

    def test_a_colon_in_the_index_name_may_be_left_out(self):
        aliases = aliases_for(self.row("Light: Science & Applications"), "")
        self.assertIn("Light Science and Applications", aliases)

    def test_every_written_name_belongs_to_an_indexed_venue(self):
        with INDEX.open(encoding="utf-8") as handle:
            known = {row["venue_id"] for row in csv.DictReader(handle, delimiter="\t")}
        self.assertEqual(set(WRITTEN_NAMES) - known, set())

    def test_a_name_that_is_also_a_common_word_is_not_an_alias(self):
        self.assertNotIn("Governance", aliases_for(self.row("Governance", "governance"), ""))


class TestWhatAnAcronymMeans(unittest.TestCase):
    """ASR is speech recognition in an Interspeech pack, and JEL a list of codes in all of economics."""

    ROWS = {
        "asr": {"venue_id": "asr", "display_name": "American Sociological Review", "discipline": "sociology"},
        "jel": {"venue_id": "jel", "display_name": "Journal of Economic Literature", "discipline": "economics"},
        "qje": {"venue_id": "qje", "display_name": "Quarterly Journal of Economics", "discipline": "economics"},
        "ajs": {"venue_id": "ajs", "display_name": "American Journal of Sociology", "discipline": "sociology"},
        "pnas": {"venue_id": "pnas", "display_name": "PNAS", "discipline": "multidisciplinary"},
        "interspeech": {"venue_id": "interspeech", "display_name": "Interspeech", "discipline": "computer-science",
                        "venue_type": "conference"},
        "isca": {"venue_id": "isca", "display_name": "International Symposium on Computer Architecture",
                 "discipline": "computer-science", "venue_type": "conference"},
    }

    def counts(self, alias: str, source: str, target: str, named: bool = False) -> bool:
        rows = {k: {"venue_type": "journal", **v} for k, v in self.ROWS.items()}
        return counts_as_mention(alias, rows[source], rows[target], named)

    def test_an_acronym_counts_within_its_field(self):
        self.assertTrue(self.counts("ASR", "ajs", "asr"))

    def test_an_acronym_outside_its_field_counts_only_beside_the_name(self):
        self.assertFalse(self.counts("ASR", "interspeech", "asr"))
        self.assertTrue(self.counts("ASR", "interspeech", "asr", named=True))

    def test_a_full_name_counts_anywhere(self):
        self.assertTrue(self.counts("American Sociological Review", "interspeech", "asr"))
        self.assertTrue(self.counts("PNAS", "interspeech", "pnas"))

    def test_jel_needs_the_name_even_in_economics(self):
        self.assertFalse(self.counts("JEL", "qje", "jel"))
        self.assertTrue(self.counts("JEL", "qje", "jel", named=True))

    def test_the_name_before_codes_is_a_list_of_subjects(self):
        for text in ("Journal of Economic Literature codes", "Journal of Economic Literature classification"):
            self.assertEqual(mentions(text, ["Journal of Economic Literature"]), set())
        self.assertEqual(mentions("the Journal of Economic Literature surveys", ["Journal of Economic Literature"]),
                         {"Journal of Economic Literature"})

    def test_a_stated_other_meaning_never_counts(self):
        self.assertFalse(self.counts("ISCA", "interspeech", "isca", named=True))

    def test_two_venues_with_one_acronym_get_no_mentions(self):
        self.assertEqual(owners({"a": {"JME", "A"}, "b": {"JME"}}, {}), {"A": "a"})

    def test_a_venue_keeps_its_own_name_when_another_ones_initials_spell_it(self):
        # ICML and CHI had vanished from the ladder this way.
        self.assertEqual(owners({"icml": {"ICML"}, "other": {"ICML"}}, {"ICML": "icml"}), {"ICML": "icml"})

    def test_the_committed_ladder(self):
        with INDEX.open(encoding="utf-8") as handle:
            known = {row["venue_id"] for row in csv.DictReader(handle, delimiter="\t")}
        self.assertEqual(set(OTHER_MEANINGS) - known, set())
        with OUT.open(encoding="utf-8") as handle:
            edges = {(e["from_venue"], e["to_venue"]) for e in csv.DictReader(handle, delimiter="\t")}
        self.assertIn("icml", {to for _, to in edges})
        self.assertNotIn(("interspeech", "american-sociological-review"), edges)
        self.assertNotIn(("quarterly-journal-of-economics", "journal-of-economic-literature"), edges)


if __name__ == "__main__":
    unittest.main()
