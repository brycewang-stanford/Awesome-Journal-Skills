"""The generated website: every venue has a page, every link lands somewhere."""

import html
import json
import re
import tempfile
import unittest
from pathlib import Path

import gen_site
import site_rules
from venue_lib import ROOT

BLOB = re.compile(re.escape(gen_site.REPO) + r"/(?:blob|tree)/main/([^#]+)")


class SiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / "site"
        cls.count = gen_site.build(cls.out)
        cls.pages = {p: p.read_text(encoding="utf-8") for p in cls.out.rglob("index.html")}
        cls.venues = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["venues"]

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_every_venue_has_a_page_in_both_languages(self):
        for venue in self.venues:
            for root in ("", "en/"):
                page = self.pages[self.out / f"{root}j/{venue['venue_id']}/index.html"]
                self.assertIn(f"/plugin install {venue['plugin']}<", page)
                self.assertIn(venue["start_with"], page)
        self.assertEqual(self.count, len(self.pages))

    def test_links_resolve(self):
        broken = set()
        for path, text in self.pages.items():
            for link in re.findall(r'(?:href|src|action)="([^"]*)"', text):
                link = html.unescape(link)
                repo_file = BLOB.match(link)
                if repo_file:
                    if not (ROOT / repo_file[1]).exists():
                        broken.add(link)
                elif not link.startswith(("http", "mailto:")):
                    found = path.parent / link.split("#")[0]
                    if not (found / "index.html" if found.is_dir() else found).exists():
                        broken.add((path.relative_to(self.out).as_posix(), link))
        self.assertEqual(broken, set())

    def test_no_markdown_left_in_the_text(self):
        left = []
        for path, text in self.pages.items():
            plain = re.sub(r"<(pre|code|script)\b.*?</\1>", "", text, flags=re.S)
            plain = re.sub(r'<section class="rules".*?</section>', "", plain, flags=re.S)  # "** p < 0.01" is meant there
            plain = re.sub(r"<[^>]+>", "", plain)
            if re.search(r"\*\*|\]\(|^\s*\||^#+ ", plain, re.M):
                left.append(path.relative_to(self.out).as_posix())
        self.assertEqual(left, [])

    def test_full_packs_show_their_submission_rules(self):
        for venue in self.venues:
            for root in ("", "en/"):
                page = self.pages[self.out / f"{root}j/{venue['venue_id']}/index.html"]
                self.assertEqual('id="rules"' in page, venue["coverage"] == "depth", venue["venue_id"])
        page = self.pages[self.out / "en/j/aaai/index.html"]
        self.assertIn("Main text up to 7 pages; references do not count toward the limit", page)
        self.assertRegex(page, r'<small class="source">Source: <a href="https://aaai\.org/')

    def test_comparison_pages_list_venues(self):
        for root in ("", "en/"):
            for topic in gen_site.COMPARE:
                self.assertGreater(self.pages[self.out / f"{root}rules/{topic}/index.html"].count("<tr>"), 200)

    def test_no_internal_rule_names_on_the_pages(self):
        for path, text in self.pages.items():
            shown = re.sub(r"<[^>]+>", "", text)
            self.assertIsNone(site_rules._KEY.search(shown), path)

    def test_home_page_keeps_the_search_console_tag(self):
        tag = f'<meta name="google-site-verification" content="{gen_site.GOOGLE_VERIFICATION}">'
        self.assertIn(tag, self.pages[self.out / "index.html"])
        self.assertNotIn(tag, self.pages[self.out / "j/nature/index.html"])

    def test_search_data_covers_the_catalog(self):
        rows = json.loads((self.out / "static/venues.json").read_text(encoding="utf-8"))
        self.assertEqual({r[0] for r in rows}, {v["venue_id"] for v in self.venues})
        names = {r[0]: r[2] for r in rows}
        self.assertIn("qje", names["quarterly-journal-of-economics"])
        self.assertIn("管理世界", names["journal-of-management-world"])

    def test_a_folder_that_is_not_a_build_is_left_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            keep = Path(folder) / "notes.txt"
            keep.write_text("mine", encoding="utf-8")
            with self.assertRaises(SystemExit):
                gen_site.build(Path(folder))
            self.assertTrue(keep.exists())


class RulesTest(unittest.TestCase):
    def rules(self, lang, **rules):
        return site_rules.Rules({"rules": rules, "verified": "2026-12-27", "venue": "X"}, lang, {"free of charge": "免费"})

    def test_every_rule_can_be_worded_in_both_languages(self):
        for name, entry in site_rules.load_rules().items():
            for key, rule in entry["rules"].items():
                self.assertIn(key, site_rules.ROW_OF, name)
                for lang in ("zh", "en"):
                    text = site_rules.Rules(entry, lang, {}).value(key)
                    self.assertEqual(bool(text), rule["value"] is not None, (name, key))
                    self.assertNotIn("{n}", text)

    def test_limits_ranges_and_guidance(self):
        shown = self.rules("zh", main_text_words_max={"value": 12000, "soft": True}, keywords_min={"value": 3},
                           keywords_max={"value": 5}, keywords_required={"value": True})
        self.assertEqual(shown.row("length")[0], "正文不超过 12,000 词（建议值，不是硬性上限）")
        self.assertEqual(shown.row("keywords")[0], "3–5 个；须提供")
        self.assertIsNone(shown.row("fee"))

    def test_missing_is_told_apart_from_unread(self):
        shown = self.rules("en", submission_fee={"value": None, "note": "not stated on the official pages as of 2026-12-27"},
                           apc={"value": None, "note": "could not be checked: page unreadable (HTTP 403)"},
                           cover_letter={"value": None, "note": "not stated as required, but AI use must be disclosed in it"})
        self.assertEqual(shown.row("fee"), ("No stated rule", [], []))
        self.assertEqual(shown.row("apc")[0], "Not verified")
        self.assertEqual(len(shown.row("cover_letter")[1]), 1)
        self.assertIn("<dt>No stated rule</dt><dd>Submission fee</dd>", shown.table())

    def test_names_keep_their_capitals_and_chinese_is_used(self):
        self.assertEqual(self.rules("en", preprint_policy={"value": "arXiv allowed"}).row("preprint")[0], "arXiv allowed")
        self.assertEqual(self.rules("en", submission_fee={"value": "free of charge"}).row("fee")[0], "Free of charge")
        self.assertEqual(self.rules("en", portal={"value": "https://x.org/a"}).row("portal")[0], "https://x.org/a")
        self.assertEqual(self.rules("zh", submission_fee={"value": "free of charge"}).row("fee")[0], "免费")


class ChineseTest(unittest.TestCase):
    """``site_rules.zh.json`` is only right while it says what the original says."""

    MONTHS = ("January February March April May June July August September October November December").split()
    WORDS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8",
             "nine": "9", "ten": "10", "eleven": "11", "twelve": "12", "fifteen": "15", "twenty": "20", "first": "1",
             "each": "1", **{month.lower(): str(i) for i, month in enumerate(MONTHS, 1)}}

    def setUp(self):
        self.chinese = site_rules.load_chinese()

    def test_no_translation_of_a_text_that_is_gone(self):
        used = {rule.get(field) for entry in site_rules.load_rules().values() for rule in entry["rules"].values()
                for field in ("value", "note") if isinstance(rule.get(field), str)}
        self.assertEqual(sorted(set(self.chinese) - used), [], "delete these from site_rules.zh.json")

    def test_web_addresses_survive(self):
        address = re.compile(r"https?://[^\s，。；、）)]+[^\s，。；、）).,;]")
        for original, chinese in self.chinese.items():
            self.assertLessEqual(set(address.findall(original)), set(address.findall(chinese)), original)

    def test_numbers_match(self):
        def numbers(text):
            text = re.sub(r"(?<!\d)(\d{1,2})-(?=\d{1,2},000)", r"\1,000-", text)     # 8-10,000
            text = re.sub(r"(?<=\d),(?=\d{3})", "", text)
            return {n.lstrip("0") or "0" for n in re.findall(r"\d+(?:\.\d+)?", text)}

        months = {m[:size]: str(i) for i, m in enumerate(self.MONTHS, 1) for size in (3, len(m))}
        named = "|".join(sorted(months, key=len, reverse=True))
        date = re.compile(rf"\b({named})\b(?=\.?[ -]?\d| of \d)|(?<=\d )\b({named})\b")
        wrong = []
        for original, chinese in self.chinese.items():
            here = numbers(date.sub(lambda m: f" {months[m[1] or m[2]]} ", original))
            there = numbers(chinese)
            words = {self.WORDS[w] for w in re.findall(r"[a-z]+", original.lower()) if w in self.WORDS}
            if here - there or there - here - words:
                wrong.append((original, chinese))
        self.assertEqual(wrong, [])


class MarkdownTest(unittest.TestCase):
    def test_nested_list_and_inline(self):
        self.assertEqual(
            gen_site.markdown("- **a** `x|y`\n  - b\n- c <d>", "journals/x/README.md"),
            "<ul><li><strong>a</strong> <code>x|y</code><ul><li>b</li></ul></li><li>c &lt;d&gt;</li></ul>")

    def test_relative_link_points_at_the_repository(self):
        self.assertIn(f'href="{gen_site.REPO}/blob/main/journals/x/a.md#b"',
                      gen_site.markdown("[t](a.md#b)", "journals/x/README.md"))


if __name__ == "__main__":
    unittest.main()
