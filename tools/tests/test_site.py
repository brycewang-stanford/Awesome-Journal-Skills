"""The generated website: every venue has a page, every link lands somewhere."""

import html
import json
import re
import shutil
import subprocess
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

    def venue(self, venue_id, root=""):
        return self.pages[self.out / f"{root}j/{venue_id}/index.html"]

    def test_every_venue_page_says_something_about_the_venue(self):
        # 107 full-pack pages ended after the list of skills.
        empty = [p.relative_to(self.out).as_posix() for p, text in self.pages.items()
                 if p.parent.parent.name == "j" and not re.search(r"<article[^>]*>.*?<(?:p|li|td)\b", text, re.S)]
        self.assertEqual(empty, [])

    def test_chinese_pages_show_the_chinese_introduction(self):
        # From README.zh-CN.md; the 53 packs whose Chinese README is in English are marked as such.
        for venue_id in ("quarterly-journal-of-economics", "neurips"):
            self.assertIn('<article lang="zh-CN">', self.venue(venue_id))
            self.assertIn('<article lang="en">', self.venue(venue_id, "en/"))

    def test_text_in_the_other_language_is_marked_and_explained(self):
        page = self.venue("economic-research-journal", "en/")
        self.assertIn(gen_site.TEXT["en"]["facts_note"], page)
        self.assertIn('<dd lang="zh-CN">', page)
        for root, lang in (("", "zh"), ("en/", "en")):
            for venue in self.venues:
                page = self.venue(venue["venue_id"], root)
                written = re.search(r'<article lang="([^"]+)">', page)[1]
                self.assertEqual(written != gen_site.TEXT[lang]["lang"], gen_site.TEXT[lang]["guide_note"] in page,
                                 venue["venue_id"])

    def test_no_instructions_for_the_agent(self):
        for venue in self.venues:
            if venue["coverage"] == "breadth":
                article = re.search(r"<article.*?</article>", self.venue(venue["venue_id"]), re.S)[0]
                plain = html.unescape(re.sub(r"<[^>]+>", "", article))
                self.assertIsNone(re.search(r"(?<!\.)\.\./|\b[Tt]his\s+skill\b|本\s*skill", plain), venue["venue_id"])

    def test_what_a_guide_says_about_its_own_limits_stays(self):
        # Dropped with the instructions for the agent, these left house rules looking like the journal's.
        for root in ("", "en/"):
            self.assertIn("these are this guide's working standards, not the journal's rules",
                          html.unescape(self.venue("joule", root)))
        self.assertIn("未核到权威的主办/创刊/收费信息", self.venue("organization-and-management"))
        for venue_id in ("quarterly-journal-of-economics", "jama"):
            self.assertRegex(self.venue(venue_id, "en/"), "official (journal page|Instructions for Authors page)")

    def test_the_introduction_is_about_the_venue(self):
        # "12 个技能的定位" was taken for what the journal values; COLT's introduction stopped at a colon.
        article = re.search(r"<article.*?</article>", self.venue("journal-on-communications"), re.S)[0]
        self.assertIn("这本刊看重什么", article)
        self.assertNotIn("jonc-workflow", article)
        for root, about in (("", "简介"), ("en/", "About")):
            self.assertIn(f"<h2>{about}</h2>", self.venue("eccv", root))      # "The facts this pack is built around"
        for path, page in self.pages.items():
            article = re.search(r"<article[^>]*>(.*?)</article>", page, re.S)
            if article:
                self.assertNotRegex(re.sub(r"<[^>]+>", "", article[1]).strip(), "[:：]$", path)
                self.assertNotRegex(article[1], r"<p>(?:<a [^>]*>)?(?:简体中文|English)(?:</a>)? [·|]", path)

    def test_a_linked_chinese_name_is_not_repeated(self):
        twice = re.compile(r"(《[^》]+》)</a>\s?[（(]\1[）)]")
        self.assertEqual([str(p) for p, text in self.pages.items() if twice.search(text)], [])

    def test_a_chinese_journal_shows_what_it_has_lately_printed(self):
        for venue_id in ("economic-research-journal", "soft-science"):    # a pack and a one-page guide
            self.assertIn("<h2>近年选题（按标题统计）</h2>", self.venue(venue_id))
        self.assertNotIn("近年选题", self.venue("economic-research-journal", "en/"))

    def test_an_acronym_comes_with_its_full_name(self):
        self.assertIn("<title>PMLA (Publications of the Modern Language Association)", self.venue("pmla", "en/"))
        self.assertIn("Conference on Neural Information Processing Systems", self.venue("neurips"))
        self.assertRegex(self.venue("neurips"), "<title>NeurIPS .Conference on Neural Information Processing Systems")

    def test_quotation_marks_are_not_escaped(self):
        self.assertEqual([p.relative_to(self.out).as_posix() for p, text in self.pages.items()
                          if re.search(r"\\(?:&quot;|\")", re.sub(r"<(pre|script)\b.*?</\1>", "", text, flags=re.S))], [])

    def test_a_full_pack_elsewhere_comes_with_its_commands(self):
        for root in ("", "en/"):
            page = self.venue("american-economic-review", root)
            self.assertIn("/plugin marketplace add https://github.com/brycewang-stanford/AER-skills<", page)
            self.assertIn("/plugin install aer-skills<", page)

    def test_the_home_page_says_what_a_skill_is(self):
        for root, lang in (("", "zh"), ("en/", "en")):
            home = self.pages[self.out / f"{root}index.html"]
            self.assertIn(gen_site.inline(gen_site.TEXT[lang]["what"].format(c=gen_site.CLAUDE_CODE)), home)

    def test_a_conference_is_not_called_a_journal(self):
        pages = [self.venue(v["venue_id"]) for v in self.venues if v["venue_type"] == "conference"]
        self.assertTrue(any("这个会议看重什么" in page for page in pages))
        self.assertFalse(any("这本刊看重什么" in page for page in pages))

    def test_buttons_say_what_they_copy_and_text_covers_are_silent(self):
        page = self.venue("neurips", "en/")
        self.assertIn('aria-label="Copy /plugin install neurips-skills"', page)
        self.assertRegex(page, r'<span class="cover blank[^"]*" aria-hidden="true">NeurIPS</span>')

    def test_the_focus_ring_shows_on_the_dark_header(self):
        css = (self.out / "static/style.css").read_text(encoding="utf-8")
        self.assertRegex(css, r"\.hero :focus-visible[^}]*outline-color:\s*#fff")

    def test_a_folder_that_is_not_a_build_is_left_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            keep = Path(folder) / "notes.txt"
            keep.write_text("mine", encoding="utf-8")
            with self.assertRaises(SystemExit):
                gen_site.build(Path(folder))
            self.assertTrue(keep.exists())

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def browse(self, *steps):
        """What a visitor sees after each step; the page's own script runs in node."""
        script = Path(__file__).parent / "fixtures/site_search.js"
        done = subprocess.run(["node", str(script), str(self.out), json.dumps(steps)],
                              capture_output=True, text=True, encoding="utf-8", timeout=120)
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    def test_searches_visitors_made(self):
        wanted = {
            "经济学季刊": "china-economic-quarterly", "经 济 研 究": "economic-research-journal",
            "经济研究期刊": "economic-research-journal", "管理世界杂志": "journal-of-management-world",
            "NeurIPS 2026": "neurips", "AAAI-26": "aaai", "KDD'26": "kdd",
            "T-PAMI": "ieee-transactions-on-pattern-analysis-and-machine-intelligence",
            "柳叶刀": "lancet", "British Medical Journal": "the-bmj", "ESEC/FSE": "fse",
            "american economic review": "american-economic-review", "IEEE S&P": "ieee-sp",
        }
        steps = [["type", q] for q in wanted]
        for (query, venue_id), seen in zip(wanted.items(), self.browse(*steps)):
            with self.subTest(query=query):
                self.assertEqual(seen["hits"][:1], [venue_id])

    def test_every_venue_is_found_by_the_name_it_is_shown_with(self):
        rows = json.loads((self.out / "static/venues.json").read_text(encoding="utf-8"))
        seen = self.browse(*(["type", r[1]] for r in rows))
        self.assertEqual([r[1] for r, s in zip(rows, seen) if r[0] not in s["hits"]], [])

    def test_search_says_when_the_filter_hides_the_venue(self):
        typed, filtered, shown = self.browse(["type", "qje"], ["kind", "china"], ["all"])
        self.assertFalse(typed["elsewhere"])
        self.assertTrue(filtered["elsewhere"] and not filtered["hits"] and not filtered["none"])
        self.assertEqual(shown["hits"], typed["hits"])

    def test_search_survives_a_failed_load(self):
        _, failed, _, again = self.browse(["offline"], ["type", "qje"], ["online"], ["type", "qje"])
        self.assertTrue(failed["failed"] and not failed["none"])
        self.assertTrue(again["hits"] and not again["failed"])

    def test_enter_on_an_empty_box_opens_nothing(self):
        *_, last = self.browse(["type", "qje"], ["type", ""], ["enter"])
        self.assertEqual((last["opened"], last["hits"]), (0, []))


class TextTest(unittest.TestCase):
    def test_every_skill_has_a_label_in_both_languages(self):
        used = set()
        for row in gen_site.load():
            if row["coverage"] == "depth":
                prefix = row["skill"].removesuffix("workflow")
                used |= {p.parent.name.removeprefix(prefix)
                         for p in (ROOT / row["pack_dir"] / "skills").glob("*/SKILL.md")}
        self.assertEqual(used - set(gen_site.LABELS), set())
        self.assertTrue(all(len(pair) == 2 and all(pair) for pair in gen_site.LABELS.values()))

    def test_yaml_quotes_are_read(self):
        self.assertEqual(gen_site.scalar(r'"a \"b\" \\ c"'), r'a "b" \ c')
        self.assertEqual(gen_site.scalar("'it''s'"), "it's")

    def test_only_the_sentence_for_the_agent_is_dropped(self):
        self.assertEqual(gen_site.for_people("- Keep this. Load ../../resources/a.md first.\n- This\nskill does x."),
                         "- Keep this.\n- This guide does x.")
        self.assertEqual(gen_site.for_people("本 skill 未核到，勿据此 skill 臆断。"), "本指南未核到，勿据本指南臆断。")

    def test_only_the_sentence_about_other_packs_is_dropped(self):
        text = 'Generic "writing" packs do not\ndo this. Fees change.'
        self.assertEqual(gen_site.OTHER_PACKS.sub("", text), "Fees change.")
        row = '| Discipline | Generic "management" reads as off-fit |\n| Theory | A. B |'
        self.assertEqual(gen_site.OTHER_PACKS.sub("", row), row)

    def test_a_skill_name_means_the_journal_of_its_own_bundle(self):
        # Management Science pointed to 《管理科学》, whose English name is the same.
        named = gen_site.venue_names(gen_site.load())
        for bundle, skill, venue_id in (("Chinese", "journal-of-management", "journal-of-management-cn"),
                                        ("English", "management-science", "management-science"),
                                        ("English", "journal-of-management-en", "journal-of-management"),
                                        ("English", "international-economic-review", "international-economic-review")):
            folder = f"journals/economics-business/{bundle}-SocialScience-Journal-Skills/skills"
            self.assertEqual(named[folder][skill]["venue_id"], venue_id)

    def test_a_venue_named_by_its_skill_becomes_a_link(self):
        venues = {"the-bmj": {"venue_id": "the-bmj", "display_name": "The BMJ", "name_zh": "", "aliases": "BMJ"}}
        self.assertEqual(gen_site.link_venues("try `the-bmj` or `rt-triage`", venues, "lancet"),
                         "try [The BMJ](venue:the-bmj) or `rt-triage`")
        self.assertEqual(gen_site.link_venues("`the-bmj`", venues, "the-bmj"), "`the-bmj`")
        self.assertIn('href="../the-bmj/"', gen_site.inline("[The BMJ](venue:the-bmj)"))

    def test_a_chinese_name_does_not_make_a_text_chinese(self):
        self.assertFalse(gen_site.chinese("Economic Research Journal (经济研究) publishes in Beijing every month"))
        self.assertTrue(gen_site.chinese("《经济研究》发表 empirical 论文"))


class ReadmeTest(unittest.TestCase):
    def test_commands_are_for_claude_code_not_a_terminal(self):
        for name in ("README.md", "README.en.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertLess(text.index("https://github.com/anthropics/claude-code"), text.index("/plugin marketplace"))
            for fence in re.findall(r"```(?:bash|sh|shell)\n(.*?)```", text, re.S):
                self.assertNotRegex(fence, r"(?m)^/", name)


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
