"""Folder layout and the generated discipline pages.

The root once held 513 folders, 97 of which sent readers to a one-page guide without saying
that a full pack existed. These tests pin the rules that keep both from coming back.
"""

from __future__ import annotations

import unittest

from . import context  # noqa: F401  (import for the sys.path side effect)

import audit_repo
import gen_catalog
from sections import SECTIONS, section_of


def row(**kw) -> dict:
    return {"venue_id": "x", "venue_type": "journal", "discipline": "finance", "region": "international",
            "coverage": "depth", "display_name": "X", "aliases": "", **kw}


class TestSections(unittest.TestCase):
    def test_conferences_are_computer_science_whatever_their_label(self):
        # Keyword rules label ACM Asia CCS "communication" and CPAIOR "operations".
        self.assertEqual(section_of(row(venue_type="conference", discipline="communication")), "computer-science")

    def test_a_named_venue_beats_its_discipline_label(self):
        self.assertEqual(section_of(row(venue_id="nature", discipline="natural-science")), "multidisciplinary")

    def test_an_unknown_discipline_is_an_error_not_a_guess(self):
        with self.assertRaises(KeyError):
            section_of(row(discipline="astrology"))

    def test_a_pack_in_the_wrong_folder_is_reported(self):
        good = row(pack_dir="journals/economics-business/X-Skills")
        bad = row(pack_dir="journals/medicine/X-Skills")
        self.assertEqual(audit_repo.misplaced_packs([good]), [])
        self.assertEqual(len(audit_repo.misplaced_packs([bad])), 1)


class TestCovers(unittest.TestCase):
    def test_a_chinese_journal_never_borrows_a_namesake_cover(self):
        # 《管理学刊》 calls itself "Journal of Management"; that cover is the SAGE journal's.
        self.assertEqual(gen_catalog.cover_of(row(venue_id="journal-of-management-cn"), {"journal-of-management"}), "")

    def test_an_alias_does_not_match_for_chinese_journals(self):
        self.assertEqual(gen_catalog.cover_of(row(region="china", aliases="Nature"), {"nature"}), "")


class TestRootFolders(unittest.TestCase):
    def test_a_folder_git_ignores_is_not_a_layout_error(self):
        # The owner keeps design files in an ignored folder; .gitignore names it and _site/.
        self.assertEqual(audit_repo.root_folders() - audit_repo.ROOT_DIRS, set())
        self.assertIn("journals", audit_repo.root_folders())


class TestGeneratedPages(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = gen_catalog.load()

    def test_a_former_name_is_not_shown_as_an_acronym(self):
        self.assertIn("NeurIPS", {gen_catalog.label(r) for r in self.rows})

    def test_every_venue_is_on_exactly_one_discipline_page(self):
        pages = {s: gen_catalog.render_section(s, self.rows) for s in SECTIONS}
        for r in self.rows:
            entry = f"| [{gen_catalog.label(r)}]("
            hits = [s for s, page in pages.items() if entry in page]
            self.assertEqual(hits, [r["section"]], r["venue_id"])

    def test_a_venue_with_a_full_pack_is_linked_to_it(self):
        for r in self.rows:
            if r["coverage"] == "depth":
                self.assertEqual(r["target"], r["pack_dir"])

    def test_every_venue_has_an_install_name_and_a_first_skill(self):
        self.assertEqual([r["venue_id"] for r in self.rows if not (r["plugin"] and r["skill"])], [])

    def test_no_journal_fact_is_lost(self):
        # The 201 former root cards: each fact must reach a page.
        self.assertEqual(sum(1 for r in self.rows if r["facts"]), 201)


if __name__ == "__main__":
    unittest.main()
