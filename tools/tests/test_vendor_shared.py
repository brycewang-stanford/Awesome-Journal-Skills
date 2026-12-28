"""What an installed pack finds behind its links: only its own folder travels with it."""

from __future__ import annotations

import unittest

from . import context  # noqa: F401  (import for the sys.path side effect)

import vendor_shared as vs
from venue_lib import pack_path

PACK = pack_path("Quarterly-Journal-of-Economics-Skills")
README = PACK / "README.md"
SKILL = PACK / "skills/qje-workflow/SKILL.md"
SCRIPT = "ml-conference-methods/code/check_repro_package.py"


class TestPackLinks(unittest.TestCase):
    def rewrite(self, text: str, where=SKILL) -> str:
        self.needed: set[str] = set()
        return vs.rewrite_pack_links(PACK, where, text, self.needed)

    def test_a_command_names_the_vendored_copy(self):
        self.assertTrue((vs.SHARED / SCRIPT).exists())
        self.assertEqual(self.rewrite(f"python3 ../../../shared-resources/{SCRIPT} ."),
                         f"python3 ../../resources/shared/{SCRIPT} .")
        self.assertEqual(self.needed, {"ml-conference-methods"})
        self.assertEqual(self.rewrite(f"python3 ../shared-resources/{SCRIPT} .", README),
                         f"python3 resources/shared/{SCRIPT} .")

    def test_the_label_of_a_link_follows_its_target(self):
        path = f"../../resources/shared/{SCRIPT}"
        self.assertEqual(self.rewrite(f"[`../../../shared-resources/{SCRIPT}`]({path})"), f"[`{path}`]({path})")

    def test_a_file_that_is_not_copied_is_named_by_its_place_in_the_repository(self):
        self.assertEqual(self.rewrite("see ../../../shared-resources/empirical-methods/no-such-file.md now"),
                         "see shared-resources/empirical-methods/no-such-file.md now")

    def test_a_link_to_another_pack_is_absolute(self):
        # The other pack is not there after an install.
        other = pack_path("Econometrica-Skills")
        self.assertEqual(self.rewrite("[E](../../../Econometrica-Skills/README.md#a)"),
                         f"[E]({vs.github_url(other / 'README.md')}#a)")
        self.assertEqual(self.rewrite("[own](../../README.md) [gone](../../../No-Skills/README.md)"),
                         "[own](../../README.md) [gone](../../../No-Skills/README.md)")

    def test_no_committed_link_leaves_its_pack(self):
        left = []
        for pack in vs.packs():
            for md in vs.pack_markdown(pack):
                text = md.read_text(encoding="utf-8")
                left += [f"{md}: {m[0]}" for m in vs.MENTION.finditer(text)]
                left += [f"{md}: {raw}" for _, raw, _ in vs.LINK.findall(text)
                         if raw.startswith("../") and pack not in (md.parent / raw.split("#")[0]).resolve().parents]
        self.assertEqual(left[:5], [])


if __name__ == "__main__":
    unittest.main()
