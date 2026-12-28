"""Unit tests for the two `audit_repo` checks that guard the front page.

Both exist because nothing was watching the front page.

**Hero assets.** The two READMEs open with a banner. In August 2026 `assets/banner-en.png` was
overwritten by a screenshot of a bot-check interstitial — captured at exactly the
banner's 2400x860, so every dimension still agreed — and nothing in the repository
noticed: the file existed, the Markdown link resolved, the audit passed. The only
signal was the file size, because a mostly-white error page compresses to a tenth of
what the artwork does.

**README parity.** `README.en.md` exists so a reader without Chinese sees the same
catalogue. The text of both files is written by hand, and a link added to one and not the
other is invisible in review.

These tests build PNGs and READMEs from scratch rather than reading the committed ones,
so a test failure means the *rule* changed.
"""

from __future__ import annotations

import struct
import tempfile
import unittest
import zlib
from pathlib import Path
from unittest import mock

from . import context  # noqa: F401  (import for the sys.path side effect)

import audit_repo


def png(width: int, height: int, *, pixel: bytes = b"\x00\x00\x00", pad: int = 0) -> bytes:
    """A real, decodable PNG of the given size — no image library involved."""
    def chunk(kind: bytes, payload: bytes) -> bytes:
        return (struct.pack(">I", len(payload)) + kind + payload
                + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)   # 8-bit truecolour
    raw = b"".join(b"\x00" + pixel * width for _ in range(height))
    parts = [audit_repo.PNG_MAGIC, chunk(b"IHDR", ihdr),
             chunk(b"IDAT", zlib.compress(raw))]
    if pad:
        # A private chunk, so a "make this file bigger" fixture stays a valid PNG.
        parts.append(chunk(b"prVt", b"\x00" * pad))
    parts.append(chunk(b"IEND", b""))
    return b"".join(parts)


class TestPngSize(unittest.TestCase):
    def test_reads_the_dimensions_from_the_header(self):
        self.assertEqual(audit_repo.png_size(png(2400, 860)), (2400, 860))

    def test_a_non_png_is_not_a_png(self):
        self.assertIsNone(audit_repo.png_size(b"\xff\xd8\xff\xe0 JPEG"))
        self.assertIsNone(audit_repo.png_size(b"<!doctype html>"))

    def test_a_truncated_file_is_not_a_png(self):
        self.assertIsNone(audit_repo.png_size(audit_repo.PNG_MAGIC + b"\x00" * 4))


class TestHeroAssets(unittest.TestCase):
    NAME = "assets/banner-en.png"
    WIDTH, HEIGHT, FLOOR = 2400, 860, 250_000

    def run_check(self, data: bytes | None) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            if data is not None:
                (root / "assets").mkdir()
                (root / self.NAME).write_bytes(data)
            errors: list[str] = []
            with mock.patch.object(audit_repo, "ROOT", root), \
                 mock.patch.object(audit_repo, "HERO_ASSETS",
                                   [(self.NAME, self.WIDTH, self.HEIGHT, self.FLOOR)]):
                audit_repo.check_hero_assets(errors)
            return errors

    def test_the_real_artwork_passes(self):
        self.assertEqual(self.run_check(png(self.WIDTH, self.HEIGHT, pad=self.FLOOR)), [])

    def test_a_correctly_sized_but_near_empty_capture_fails(self):
        """The actual incident: right dimensions, a tenth of the bytes."""
        errors = self.run_check(png(self.WIDTH, self.HEIGHT))
        self.assertEqual(len(errors), 1)
        self.assertIn("below the", errors[0])

    def test_a_resized_banner_fails(self):
        errors = self.run_check(png(1200, 430, pad=self.FLOOR))
        self.assertEqual(len(errors), 1)
        self.assertIn("expected 2400x860", errors[0])

    def test_a_file_that_is_not_an_image_fails(self):
        errors = self.run_check(b"<html>Performing security verification</html>")
        self.assertEqual(len(errors), 1)
        self.assertIn("not a PNG", errors[0])

    def test_a_missing_asset_fails(self):
        errors = self.run_check(None)
        self.assertEqual(len(errors), 1)
        self.assertIn("missing", errors[0])

    def test_every_declared_hero_asset_exists_and_passes_today(self):
        # The guard is only worth having if the committed artwork satisfies it, and
        # this is what turns a stale HERO_ASSETS entry into a failing build.
        errors: list[str] = []
        audit_repo.check_hero_assets(errors)
        self.assertEqual(errors, [])


class TestUnroutedProfiles(unittest.TestCase):
    def test_a_longer_slug_does_not_count_as_naming_a_shorter_one(self):
        text = "| Materials | `nature-materials`, `chem` |"
        self.assertEqual(
            audit_repo.unrouted_profiles(text, ["chem", "nature", "nature-materials"]), ["nature"])


class TestUnlabelledChinaPacks(unittest.TestCase):
    def test_a_cn_serial_number_requires_the_china_label(self):
        packs = {
            "Journal-of-Software-Skills": "ISSN 1000-9825，CN 11-2560/TP",      # labelled
            "New-Journal-Skills": "**CN 11-1234/F**",
            "ACM-CCS-Skills": "CNS and ISSN 1002-1234 are not CN numbers",
        }
        self.assertEqual(audit_repo.unlabelled_china_packs(packs), ["New-Journal-Skills"])


class TestUnsafeYamlScalar(unittest.TestCase):
    def test_values_a_strict_yaml_reader_rejects_or_truncates(self):
        for bad in ("Use when judging KDD papers: per-review rebuttal", "Use when the title ends in:",
                    "Use when ranking #1 and #2 venues", "[draft] use when", "- use when", "`x` use when",
                    '"Use when" quoting starts and stops', "'It's here'"):
            with self.subTest(bad=bad):
                self.assertTrue(audit_repo.unsafe_yaml_scalar(bad))

    def test_safe_values(self):
        for ok in ("Use when targeting QJE at https://example.org/a:b or C#", "用于《经济研究》：选题与定位",
                   '"Use when judging: a \\"hard\\" case #1"', "'It''s fine: really'", "Use when it's -5%, a:b"):
            with self.subTest(ok=ok):
                self.assertEqual(audit_repo.unsafe_yaml_scalar(ok), "")


class TestOwnRepoUrls(unittest.TestCase):
    """Issue #21: install lines must not name repositories that were never created."""

    def run_check(self, name: str, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "Pack-Skills" / name
            path.parent.mkdir(parents=True)
            path.write_text(text, encoding="utf-8")
            errors: list[str] = []
            with mock.patch.object(audit_repo, "ROOT", root):
                audit_repo.check_own_repo_urls(errors)
            return errors

    def test_the_monorepo_marketplace_passes(self):
        self.assertEqual(self.run_check(
            "README.md",
            "/plugin marketplace add https://github.com/brycewang-stanford/awesome-journal-skills\n"
            "git clone https://github.com/brycewang-stanford/Awesome-Journal-Skills.git\n"
            "[x](https://github.com/brycewang-stanford/awesome-journal-skills/tree/main/CI-Skills)\n"), [])

    def test_a_standalone_pack_repo_that_does_not_exist_fails(self):
        errors = self.run_check(
            "README.md", "/plugin marketplace add https://github.com/brycewang-stanford/ci-skills\n")
        self.assertEqual(len(errors), 1)
        self.assertIn("brycewang-stanford/ci-skills", errors[0])

    def test_the_short_owner_slash_repo_form_is_caught(self):
        self.assertEqual(len(self.run_check(
            "README.md", "/plugin marketplace add brycewang-stanford/qje-skills\n")), 1)

    def test_manifest_urls_are_checked_and_git_suffix_is_ignored(self):
        self.assertEqual(len(self.run_check(
            ".claude-plugin/plugin.json",
            '{"repository": "https://github.com/brycewang-stanford/ci-skills.git"}')), 1)
        self.assertEqual(self.run_check(
            ".claude-plugin/plugin.json",
            '{"repository": "https://github.com/brycewang-stanford/AER-skills.git"}'), [])

    def test_the_committed_tree_names_only_real_repositories(self):
        errors: list[str] = []
        audit_repo.check_own_repo_urls(errors)
        self.assertEqual(errors, [])


class TestStaleReferences(unittest.TestCase):
    """The move to journals/ broke 239 install commands that no link check read."""

    PACK = "journals/economics-business/Quarterly-Journal-of-Economics-Skills"

    def problems(self, text: str) -> list[int]:
        return [lineno for lineno, _ in audit_repo.stale_references(text)]

    def test_a_folder_in_an_install_command_must_exist(self):
        for command in ("/plugin marketplace add ./", "claude --plugin-dir ./"):
            self.assertEqual(self.problems(f"```\n{command}{self.PACK}\n```"), [])
            self.assertEqual(self.problems(f"```\n{command}Quarterly-Journal-of-Economics-Skills\n```"), [2])

    def test_a_page_of_this_repository_must_exist(self):
        url = "https://github.com/brycewang-stanford/Awesome-Journal-Skills/tree/main/"
        self.assertEqual(self.problems(f"[a]({url}{self.PACK}), <{url}README.md#x>."), [])
        self.assertEqual(self.problems(f"[a]({url}Quarterly-Journal-of-Economics-Skills)"), [1])

    def test_an_in_page_link_must_meet_a_heading(self):
        text = "[a](#omitted-do-not-attribute-to-jbf) [b](#二-要求) [c](#gone) [d](#here)\n" \
               "## Omitted (do not attribute to _JBF_)\n## 二. 要求\n<a id=\"here\"></a>\n```\n# gone\n```\n"
        self.assertEqual([p for _, p in audit_repo.stale_references(text)], ["no heading for the link #gone"])

    def test_a_repeated_heading_gets_a_number(self):
        self.assertEqual(audit_repo.heading_anchors("## A b\n## A b\n"), {"a-b", "a-b-1"})

    def test_a_skill_name_over_64_characters_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("a" * 64, "b" * 65):
                skill = Path(tmp) / "Pack/skills" / name / "SKILL.md"
                skill.parent.mkdir(parents=True)
                skill.write_text(f"---\nname: {name}\ndescription: x\n---\n", encoding="utf-8")
            errors: list[str] = []
            with mock.patch.object(audit_repo, "ROOT", Path(tmp)):
                audit_repo.check_skill_frontmatter(errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("65 characters", errors[0])


class TestReadmeParity(unittest.TestCase):
    """The English README must present the same catalogue as the Chinese one."""

    ZH = ('<a href="Journal-of-Finance-Skills/"><img src="assets/covers/jof.png"></a>\n'
          '<a href="Econometrica-Skills/"><img src="assets/covers/ecta.png"></a>\n'
          '<img src="assets/banner-zh.png">\n')
    EN = ('<a href="Journal-of-Finance-Skills/"><img src="assets/covers/jof.png"></a>\n'
          '<a href="Econometrica-Skills/"><img src="assets/covers/ecta.png"></a>\n'
          '<img src="assets/banner-en.png">\n')

    def run_check(self, zh: str, en: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text(zh, encoding="utf-8")
            (root / "README.en.md").write_text(en, encoding="utf-8")
            errors: list[str] = []
            with mock.patch.object(audit_repo, "ROOT", root):
                audit_repo.check_readme_parity(errors)
            return errors

    def test_matching_catalogues_pass(self):
        self.assertEqual(self.run_check(self.ZH, self.EN), [])

    def test_the_language_specific_banner_is_not_a_difference(self):
        # The one asset that is *supposed* to differ.
        self.assertNotIn("banner", " ".join(self.run_check(self.ZH, self.EN)))

    def test_each_readme_may_link_the_website_in_its_own_language(self):
        site = audit_repo.WEBSITE
        self.assertEqual(self.run_check(f"{self.ZH}[a]({site})\n", f"{self.EN}[b]({site}en/)\n"), [])

    def test_a_pack_card_added_to_only_one_readme_fails(self):
        zh = self.ZH + '<a href="Management-Science-Skills/">new</a>\n'
        errors = self.run_check(zh, self.EN)
        self.assertEqual(len(errors), 1)
        self.assertIn("README.en.md is missing", errors[0])
        self.assertIn("Management-Science-Skills", errors[0])

    def test_the_check_is_symmetric(self):
        en = self.EN + '<a href="Management-Science-Skills/">new</a>\n'
        errors = self.run_check(self.ZH, en)
        self.assertEqual(len(errors), 1)
        self.assertIn("README.md is missing", errors[0])

    def test_a_cover_image_added_to_only_one_readme_fails(self):
        zh = self.ZH + '<img src="assets/covers/new.png">\n'
        errors = self.run_check(zh, self.EN)
        self.assertTrue(any("asset" in e for e in errors))

    def test_markdown_style_links_count_too(self):
        # Both link syntaxes appear in these files.
        zh = self.ZH + "[Management Science](Management-Science-Skills/)\n"
        self.assertEqual(len(self.run_check(zh, self.EN)), 1)

    def test_the_committed_readmes_are_in_parity(self):
        errors: list[str] = []
        audit_repo.check_readme_parity(errors)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
