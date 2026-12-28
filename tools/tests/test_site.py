"""The generated website: every venue has a page, every link lands somewhere."""

import html
import json
import re
import tempfile
import unittest
from pathlib import Path

import gen_site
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
            plain = re.sub(r"<[^>]+>", "", plain)
            if re.search(r"\*\*|\]\(|^\s*\||^#+ ", plain, re.M):
                left.append(path.relative_to(self.out).as_posix())
        self.assertEqual(left, [])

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
