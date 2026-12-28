#!/usr/bin/env python3
"""Repository-level consistency checks for Awesome Journal Skills.

The checks are intentionally dependency-free so they can run in CI and on a
fresh clone.
"""

from __future__ import annotations

import csv
import json
import re
import struct
import subprocess
import sys
import urllib.parse
from pathlib import Path

from sections import BUNDLE_SECTION, SECTIONS, section_of
from venue_lib import BUNDLES, CHINA, pack_dirs, pack_path


ROOT = Path(__file__).resolve().parents[1]

# Tripwire counts: these guard against accidental bulk deletion or stray
# additions. When you intentionally add/remove packs, update these values
# (and the README badges) in the same commit. Run `python3 tools/audit_repo.py
# --counts` to print the live numbers to copy in.
EXPECTED_SKILL_COUNT = 4202
EXPECTED_PACK_COUNT = 303
EXPECTED_VENUE_COUNT = 740
# Executed evidence cases under showcase/: five real MCP empirical runs plus, since
# 2026-11-23, the pre-submission benchmark and a real-preprint pipeline run. Each is
# committed documentation of something that was actually run; removing one silently
# would weaken the claim it supports.
EXPECTED_SHOWCASE_CASES = 7

IMPORTED_ROOTS = {
    "AER-Skills",
    "AER-skills",
    "Nature-Skills",
    "nature-skills",
    "nature-paper-skills",
    "claude-scholar",
    "codex-claude-academic-skills",
}

README_FILES = [ROOT / "README.md", ROOT / "README.en.md"]
CHINESE_DEPTH_PACKS_REQUIRING_SOURCE_MAPS = {
    "China-Journal-of-Econometrics-Skills",
    "Statistical-Research-Skills",
    "Journal-of-the-China-Society-for-Scientific-and-Technical-Information-Skills",
    "Accounting-Research-Skills",
    "China-Economic-Quarterly-Skills",
    "China-Industrial-Economics-Skills",
    "China-Rural-Economy-Skills",
    "Chinese-Public-Administration-Skills",
    "Economic-Research-Journal-Skills",
    "Journal-of-Finance-and-Economics-Skills",
    "Journal-of-Financial-Research-Skills",
    "Journal-of-Management-Sciences-in-China-Skills",
    "Journal-of-Management-World-Skills",
    "Journal-of-Quantitative-and-Technological-Economics-Skills",
    "Journal-of-World-Economy-Skills",
    "Nankai-Business-Review-Skills",
    "Social-Sciences-in-China-Skills",
    "Sociological-Studies-Skills",
}
# Repositories under the maintainer's account that actually exist. Every pack
# lives inside this monorepo; 173 packs once advertised standalone repositories
# (`/plugin marketplace add .../ci-skills`) that were never created, so a user
# following the README hit "Repository not found" (issue #21). Any other
# brycewang-stanford/<name> URL is presumed to be that mistake again. Add a name
# here only after the repository is public.
OWN_ACCOUNT = "brycewang-stanford"
KNOWN_OWN_REPOS = {
    "awesome-journal-skills",
    "aer-skills",
    "auto-empirical-research-skills",
    "statspai",
    # The StatsPAI ecosystem block at the foot of both READMEs, and the plugin they
    # tell readers to install. All public as of 2026-12-28.
    "statspai-plugin",
    "statspai-book",
    "stata-code",
    "awesome-econometric-books-with-code",
    "p-hacking-lab",
    "free-research-crew",
    "paper-workflow",
}
OWN_REPO_RE = re.compile(
    r"(?:github\.com/|marketplace add\s+)" + OWN_ACCOUNT + r"/([A-Za-z0-9._-]+?)(?:\.git)?(?![A-Za-z0-9_-])",
    re.IGNORECASE,
)
LINK_RE = re.compile(
    r"(?<!!)\[[^\]]*]\(([^)]+)\)"
    r"|<a\s+[^>]*href=[\"']([^\"']+)[\"']"
    r"|<img\s+[^>]*src=[\"']([^\"']+)[\"']",
    re.IGNORECASE,
)
# A folder given to Claude Code, relative to the root of a clone, and a page of this repository.
LOCAL_PLUGIN_RE = re.compile(r"(?:marketplace add|--plugin-dir)\s+\./([\w./-]*\w)")
OWN_PAGE_RE = re.compile(
    r"github\.com/" + OWN_ACCOUNT + r"/awesome-journal-skills/(?:blob|tree)/main/([^\s)\"'`<>#?]*[^\s)\"'`<>#?.,;:])",
    re.IGNORECASE)
# Codex, among others, drops a skill whose name is longer.
MAX_SKILL_NAME = 64
FENCE_RE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
FRONTMATTER_KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):", re.MULTILINE)
FRONTMATTER_NAME_RE = re.compile(r"^name:\s*[\"']?([^\"'\n]+)", re.MULTILINE)
FRONTMATTER_DESCRIPTION_RE = re.compile(r"^description:\s*\S+", re.MULTILINE)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def is_hidden_or_git(path: Path) -> bool:
    return any(part == ".git" for part in path.parts)


def is_nature_plugin_mirror(path: Path) -> bool:
    parts = [part.casefold() for part in path.relative_to(ROOT).parts]
    return len(parts) >= 4 and parts[:3] == ["nature-skills", "plugins", "nature-skills"]


def is_imported_root(path: Path) -> bool:
    return top_level(path) in IMPORTED_ROOTS


def iter_skill_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("SKILL.md")
        if not is_hidden_or_git(path) and not is_nature_plugin_mirror(path)
    )


def top_level(path: Path) -> str:
    return path.relative_to(ROOT).parts[0]


def first_party_plugin_roots() -> list[Path]:
    return [pack for pack in pack_dirs(ROOT) if pack.name not in IMPORTED_ROOTS]


def load_json(path: Path, errors: list[str]) -> dict | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001 - report any parse/read issue.
        errors.append(f"{rel(path)}: invalid JSON: {exc}")
        return None


def check_counts(errors: list[str]) -> None:
    skill_count = len(iter_skill_files())
    if skill_count != EXPECTED_SKILL_COUNT:
        errors.append(f"expected {EXPECTED_SKILL_COUNT} canonical SKILL.md files, found {skill_count}")

    pack_roots = set(first_party_plugin_roots())
    if len(pack_roots) != EXPECTED_PACK_COUNT:
        names = ", ".join(sorted(rel(path) for path in pack_roots))
        errors.append(f"expected {EXPECTED_PACK_COUNT} curated pack roots, found {len(pack_roots)}: {names}")


def check_external_import_policy(errors: list[str]) -> None:
    gitmodules = ROOT / ".gitmodules"
    if gitmodules.exists():
        errors.append(f"{rel(gitmodules)} must not exist; third-party packs are external links")

    submodule_workflow = ROOT / ".github" / "workflows" / "sync-submodules.yml"
    if submodule_workflow.exists():
        errors.append(
            f"{rel(submodule_workflow)} must not exist; this index no longer vendors submodules"
        )

    for name in sorted(IMPORTED_ROOTS):
        path = ROOT / name
        if path.exists():
            errors.append(f"{name}/ must stay external-only, not vendored into this repository")


# Everything a visitor sees before the README. The list is closed on purpose: the root once
# held 513 folders and the README started 24 screens down the page.
ROOT_DIRS = {".claude-plugin", ".github", ".maintenance", "assets", "journals",
             "Research-Toolkit-Skills", "shared-resources", "showcase", "tools"}


def misplaced_packs(rows: list[dict]) -> list[str]:
    """Depth packs whose ``journals/<section>/`` is not the one their venue maps to."""
    return [f"{row['pack_dir']}: belongs in journals/{section_of(row)}/"
            for row in rows
            if row["coverage"] == "depth" and row["pack_dir"].split("/")[1:2] != [section_of(row)]]


def root_folders() -> set[str]:
    """Top-level folders git holds or would add; ignored and empty ones are the owner's business."""
    listed = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                            cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8")
    return {path.split("/", 1)[0] for path in listed.split("\0") if "/" in path}


def check_layout(errors: list[str]) -> None:
    for name in sorted(root_folders() - ROOT_DIRS):
        errors.append(f"{name}/: unexpected folder at the repository root; packs go in "
                      "journals/<section>/, artwork in assets/")
    folders = {p.name for p in (ROOT / "journals").iterdir() if p.is_dir()}
    if folders != set(SECTIONS):
        errors.append(f"journals/ folders differ from tools/sections.py: {sorted(folders ^ set(SECTIONS))}")
    with VENUE_INDEX.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    errors.extend(misplaced_packs(rows))
    for name, section in BUNDLE_SECTION.items():
        if pack_path(name) != ROOT / "journals" / section / name:
            errors.append(f"{name}: belongs in journals/{section}/")


def check_readme_badges(errors: list[str]) -> None:
    live = live_documented_counts(errors)
    for path in README_FILES:
        text = path.read_text(encoding="utf-8")
        for key in ("venues", "depth_venues", "breadth_venues"):
            if key in live and not re.search(rf"(?<!\d){live[key]}(?!\d)", text):
                errors.append(f"{rel(path)} does not state the {key.replace('_', ' ')} count, {live[key]}")

    # The banner states counts, so they must come from catalog.json at render time.
    hero = ROOT / "assets/banner-src/hero.html"
    text = hero.read_text(encoding="utf-8")
    required = {"{{VENUE_COUNT}}", "{{JOURNAL_COUNT}}", "{{CONFERENCE_COUNT}}", "{{CHINA_COUNT}}"}
    missing = sorted(required - set(re.findall(r"{{[A-Z_]+}}", text)))
    if missing:
        errors.append(f"{rel(hero)} missing generated count token(s): {missing}")


# The two READMEs differ only in prose language; the catalogue they present must be
# the same one. These are the language-specific assets, exempt by construction.
README_LOCALE_ASSETS = {"assets/banner-zh.png", "assets/banner-en.png",
                        "assets/partners-zh.png", "assets/partners-en.png"}
WEBSITE = "https://brycewang-stanford.github.io/Awesome-Journal-Skills/"
PACK_LINK_RE = re.compile(r'href="([^"]+-Skills/[^"]*)"|\]\(([^)]*-Skills/[^)]*)\)')
README_ASSET_RE = re.compile(r'src="(assets/[^"]+)"')


def check_readme_parity(errors: list[str]) -> None:
    """The English README must offer the same catalogue as the Chinese one.

    The discipline table is generated for both, but the text around it is written by
    hand, and a link added to one file and not the other is invisible in review.
    """
    zh = (ROOT / "README.md").read_text(encoding="utf-8")
    en = (ROOT / "README.en.md").read_text(encoding="utf-8")

    def pack_links(text: str) -> set[str]:
        # The website's address ends like a pack folder; each README links its own language.
        return {a or b for a, b in PACK_LINK_RE.findall(text) if not (a or b).startswith(WEBSITE)}

    def assets(text: str) -> set[str]:
        return set(README_ASSET_RE.findall(text)) - README_LOCALE_ASSETS

    for label, zh_set, en_set in (
        ("pack link", pack_links(zh), pack_links(en)),
        ("asset", assets(zh), assets(en)),
    ):
        for missing_in, extra in (("README.en.md", zh_set - en_set),
                                  ("README.md", en_set - zh_set)):
            if extra:
                shown = ", ".join(sorted(extra)[:5])
                more = f" (+{len(extra) - 5} more)" if len(extra) > 5 else ""
                errors.append(
                    f"{missing_in} is missing {len(extra)} {label}(s) the other README "
                    f"has: {shown}{more}")


def check_root_marketplace(errors: list[str]) -> None:
    marketplace_path = ROOT / ".claude-plugin" / "marketplace.json"
    marketplace = load_json(marketplace_path, errors)
    if not marketplace:
        return

    entries = marketplace.get("plugins")
    if not isinstance(entries, list):
        errors.append(f"{rel(marketplace_path)} plugins must be a list")
        return

    root_version = marketplace.get("version")
    entry_versions = {entry.get("version") for entry in entries if isinstance(entry, dict)}
    if len(entry_versions) == 1 and root_version not in entry_versions:
        errors.append(
            f"{rel(marketplace_path)} top-level version {root_version!r} "
            f"!= pack release version {next(iter(entry_versions))!r}"
        )

    expected_roots = {rel(path) for path in first_party_plugin_roots()}
    seen_roots: set[str] = set()
    seen_names: set[str] = set()

    if len(entries) != len(expected_roots):
        errors.append(
            f"{rel(marketplace_path)} expected {len(expected_roots)} plugin entries, "
            f"found {len(entries)}"
        )

    for index, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            errors.append(f"{rel(marketplace_path)} plugins[{index}] must be an object")
            continue

        name = str(entry.get("name") or "").strip()
        source = str(entry.get("source") or "").strip()
        if not name:
            errors.append(f"{rel(marketplace_path)} plugins[{index}] missing name")
        elif name in seen_names:
            errors.append(f"{rel(marketplace_path)} duplicate plugin name {name!r}")
        else:
            seen_names.add(name)

        if not source.startswith("./"):
            errors.append(f"{rel(marketplace_path)} plugin {name or index!r} source must start with './'")
            continue

        source_root = source[2:].rstrip("/")
        source_path = ROOT / source_root
        if source_root in IMPORTED_ROOTS:
            errors.append(f"{rel(marketplace_path)} plugin {name!r} points to external import {source_root!r}")
            continue
        if source_root in seen_roots:
            errors.append(f"{rel(marketplace_path)} duplicate plugin source {source!r}")
        else:
            seen_roots.add(source_root)
        if not source_path.is_dir():
            errors.append(f"{rel(marketplace_path)} plugin {name!r} source {source!r} does not exist")
            continue

        plugin_path = source_path / ".claude-plugin" / "plugin.json"
        plugin = load_json(plugin_path, errors)
        if not plugin:
            continue
        if name and name != plugin.get("name"):
            errors.append(
                f"{rel(marketplace_path)} plugin {source!r} name {name!r} "
                f"!= {rel(plugin_path)} {plugin.get('name')!r}"
            )
        version = entry.get("version")
        if version != plugin.get("version"):
            errors.append(
                f"{rel(marketplace_path)} plugin {name!r} version {version!r} "
                f"!= {rel(plugin_path)} {plugin.get('version')!r}"
            )

    missing = sorted(expected_roots - seen_roots)
    extra = sorted(seen_roots - expected_roots)
    if missing or extra:
        errors.append(
            f"{rel(marketplace_path)} source coverage drift: "
            f"missing={missing or []}, extra={extra or []}"
        )


def check_plugin_metadata(errors: list[str]) -> None:
    for pack_root in first_party_plugin_roots():
        plugin_path = pack_root / ".claude-plugin" / "plugin.json"
        plugin = load_json(plugin_path, errors)
        marketplace_path = plugin_path.parent / "marketplace.json"
        if not marketplace_path.exists():
            errors.append(f"{rel(marketplace_path)} is missing")
            continue
        marketplace = load_json(marketplace_path, errors)
        if not plugin or not marketplace:
            continue

        plugin_version = plugin.get("version")
        if not plugin_version:
            errors.append(f"{rel(plugin_path)} missing version")

        if plugin.get("name") != marketplace.get("name"):
            errors.append(
                f"{rel(marketplace_path)} name {marketplace.get('name')!r} "
                f"!= plugin.json {plugin.get('name')!r}"
            )

        market_version = marketplace.get("version")
        if market_version is not None and market_version != plugin_version:
            errors.append(
                f"{rel(marketplace_path)} version {market_version!r} != plugin.json {plugin_version!r}"
            )

        entries = marketplace.get("plugins") or []
        if len(entries) != 1:
            errors.append(f"{rel(marketplace_path)} should contain exactly one plugin entry")
            continue

        entry = entries[0]
        if entry.get("name") != plugin.get("name"):
            errors.append(
                f"{rel(marketplace_path)} plugin entry name {entry.get('name')!r} "
                f"!= plugin.json {plugin.get('name')!r}"
            )
        if entry.get("version") != plugin_version:
            errors.append(
                f"{rel(marketplace_path)} plugin entry version {entry.get('version')!r} "
                f"!= plugin.json {plugin_version!r}"
            )
        if entry.get("license") != plugin.get("license"):
            errors.append(
                f"{rel(marketplace_path)} plugin entry license {entry.get('license')!r} "
                f"!= plugin.json {plugin.get('license')!r}"
            )

        # Claude Code's validator rejects a skill path without the leading "./".
        actual = sorted(
            f"./skills/{path.parent.name}"
            for path in (pack_root / "skills").glob("*/SKILL.md")
        )
        declared = sorted(entry.get("skills") or [])
        if actual and not declared:
            errors.append(f"{rel(marketplace_path)} plugin entry has no declared skills")
        elif declared and actual and actual != declared:
            missing = sorted(set(actual) - set(declared))
            extra = sorted(set(declared) - set(actual))
            errors.append(
                f"{rel(marketplace_path)} skills list drift: "
                f"missing={missing or []}, extra={extra or []}"
            )


def check_pack_documentation(errors: list[str]) -> None:
    for pack_root in first_party_plugin_roots():
        plugin_path = pack_root / ".claude-plugin" / "plugin.json"

        for name in ("README.md", "README.zh-CN.md", "LICENSE"):
            if not (pack_root / name).exists():
                errors.append(f"{rel(pack_root)} missing {name}")


def check_source_maps(errors: list[str]) -> None:
    for pack_name in sorted(CHINESE_DEPTH_PACKS_REQUIRING_SOURCE_MAPS):
        source_map = pack_path(pack_name) / "resources" / "official-source-map.md"
        if not source_map.exists():
            errors.append(f"{rel(source_map)} is missing")
            continue

        text = source_map.read_text(encoding="utf-8", errors="replace")
        if len(text.strip()) < 400:
            errors.append(f"{rel(source_map)} is too short to be a useful source map")
        if not re.search(r"https?://", text):
            errors.append(f"{rel(source_map)} has no source URL")
        if not re.search(r"\b20\d{2}-\d{2}(?:-\d{2})?\b", text):
            errors.append(f"{rel(source_map)} has no visible access/check date")


def unsafe_yaml_scalar(value: str) -> str:
    """Why a one-line frontmatter value is not the string it looks like, or ''.

    An unquoted "...process: per-review rebuttal" is a YAML error, and " #" starts a
    comment. Lenient readers cope; a strict one drops the whole skill, silently. Until
    December 2026 that was true of 139 skills here. Stdlib only, so this tests the few
    ways a one-line value can go wrong instead of parsing YAML.
    """
    value = value.strip()
    if value[:1] == '"':
        return "" if re.fullmatch(r'"(?:[^"\\]|\\.)*"', value) else "unbalanced double quotes"
    if value[:1] == "'":
        return "" if re.fullmatch(r"'(?:[^']|'')*'", value) else "unbalanced single quotes"
    if value[:1] and (value[0] in "[]{}>|*&!%#`@," or re.match(r"[-?:](?:\s|$)", value)):
        return f"starts with {value[0]!r}"
    if re.search(r":(?:\s|$)", value):
        return "contains ': '"
    if re.search(r"\s#", value):
        return "contains ' #'"
    return ""


def check_skill_frontmatter(errors: list[str]) -> None:
    first_party_names: dict[str, list[Path]] = {}

    for path in iter_skill_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        if not text.startswith("---\n"):
            errors.append(f"{rel(path)}: missing YAML frontmatter")
            continue
        end = text.find("\n---", 4)
        if end == -1:
            errors.append(f"{rel(path)}: unterminated YAML frontmatter")
            continue
        frontmatter = text[4:end]
        name_match = FRONTMATTER_NAME_RE.search(frontmatter)
        if not name_match:
            errors.append(f"{rel(path)}: frontmatter missing name")
        if not FRONTMATTER_DESCRIPTION_RE.search(frontmatter):
            errors.append(f"{rel(path)}: frontmatter missing description")

        if is_imported_root(path):
            continue

        # A description wrapped onto an unindented second line is not YAML either.
        stray = next((ln for ln in frontmatter.splitlines() if ln.strip() and not re.match(r"[\w-]+:|\s", ln)), None)
        if stray:
            errors.append(f"{rel(path)}: frontmatter line belongs to no key: {stray[:50]!r}; keep the value on one line")
        for key, value in re.findall(r"^(name|description):[ \t]*(.*)$", frontmatter, re.MULTILINE):
            why = unsafe_yaml_scalar(value)
            if why:
                errors.append(f"{rel(path)}: {key} is not valid YAML ({why}); put it in double quotes")

        keys = FRONTMATTER_KEY_RE.findall(frontmatter)
        extra_keys = sorted(set(keys) - {"name", "description"})
        if extra_keys:
            errors.append(f"{rel(path)}: first-party frontmatter has extra keys {extra_keys}")

        if name_match:
            name = name_match.group(1).strip()
            first_party_names.setdefault(name, []).append(path)
            if len(name) > MAX_SKILL_NAME:
                errors.append(f"{rel(path)}: name has {len(name)} characters; some agents drop a skill "
                              f"over {MAX_SKILL_NAME}. Shorten it and keep the venue's id in venue_lib.VENUE_IDS")
            if name != path.parent.name:
                errors.append(
                    f"{rel(path)}: frontmatter name {name!r} != folder {path.parent.name!r}"
                )

    for name, paths in sorted(first_party_names.items()):
        if len(paths) > 1:
            locations = ", ".join(rel(path) for path in paths)
            errors.append(f"duplicate first-party skill name {name!r}: {locations}")


def unrouted_profiles(router_text: str, slugs: list[str]) -> list[str]:
    """Profile slugs the router never names (as a whole slug, not inside a longer one)."""
    return [s for s in slugs
            if not re.search(rf"(?<![\w-]){re.escape(s)}(?![\w-])", router_text)]


# A mainland serial number, "CN 11-2560/TP". Every Chinese-language journal has one.
_CN_SERIAL = re.compile(r"\bCN\s?\d{2}-\d{4}")


def unlabelled_china_packs(pack_text: dict[str, str]) -> list[str]:
    """Depth packs that state a CN serial number but are not in ``venue_lib.CHINA``."""
    return sorted(name for name, text in pack_text.items()
                  if name not in CHINA and name not in BUNDLES and _CN_SERIAL.search(text))


def check_china_packs(errors: list[str]) -> None:
    """A pack missing from CHINA is indexed as international, and `--region china` skips it.

    Thirteen journals were, among them 《计算机学报》 and 《中国管理科学》.
    """
    texts = {}
    for pack in pack_dirs():
        source_map = pack / "resources" / "official-source-map.md"
        if not source_map.exists():
            continue
        readme = pack / "README.md"
        texts[pack.name] = source_map.read_text(encoding="utf-8", errors="replace") + (
            readme.read_text(encoding="utf-8", errors="replace") if readme.exists() else "")
    for name in unlabelled_china_packs(texts):
        errors.append(f"{name}: states a CN serial number but is not in venue_lib.CHINA")


def check_bundle_routers(errors: list[str]) -> None:
    """A bundle's router must name every profile, or it can never recommend it.

    Four bundles had grown past their routers: 256 profiles were installed but unreachable.
    """
    for router in (r for name in sorted(BUNDLES) for r in pack_path(name).glob("skills/*-workflow/SKILL.md")):
        slugs = [d.name for d in sorted(router.parents[1].iterdir())
                 if (d / "SKILL.md").exists() and not d.name.endswith("-workflow")]
        missing = unrouted_profiles(router.read_text(encoding="utf-8"), slugs)
        if missing:
            errors.append(f"{rel(router)}: does not name {len(missing)} profile(s) of the "
                          f"bundle: {', '.join(missing[:8])}")


def check_showcase(errors: list[str]) -> None:
    showcase = ROOT / "showcase"
    index = showcase / "README.md"
    if not index.exists():
        errors.append("showcase/README.md is missing")
        return
    index_text = index.read_text(encoding="utf-8", errors="replace")
    case_dirs = sorted(p for p in showcase.iterdir() if p.is_dir())
    if len(case_dirs) != EXPECTED_SHOWCASE_CASES:
        errors.append(
            f"expected {EXPECTED_SHOWCASE_CASES} showcase case directories, "
            f"found {len(case_dirs)}"
        )
    for case in case_dirs:
        readme = case / "README.md"
        if not readme.exists():
            errors.append(f"{rel(case)} has no README.md")
            continue
        if f"{case.name}/README.md" not in index_text:
            errors.append(f"showcase/README.md does not link {case.name}/README.md")
        case_text = readme.read_text(encoding="utf-8", errors="replace")
        if "运行日期" not in case_text:
            errors.append(f"{rel(readme)} lacks the 运行日期 (run date) evidence marker")
        if "运行备注" not in case_text:
            errors.append(f"{rel(readme)} lacks the 运行备注 (honest run notes) section")


def markdown_files_to_check() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if not is_hidden_or_git(path) and not is_imported_root(path)
    )


def iter_markdown_link_lines(text: str) -> list[tuple[int, str]]:
    lines: list[tuple[int, str]] = []
    in_fence = False

    for lineno, line in enumerate(text.splitlines(), 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        lines.append((lineno, INLINE_CODE_RE.sub("", line)))

    return lines


def is_external_target(target: str) -> bool:
    lowered = target.lower()
    return lowered.startswith(("http://", "https://", "mailto:", "data:")) or target.startswith("#")


def check_markdown_links(errors: list[str]) -> None:
    for path in markdown_files_to_check():
        text = path.read_text(encoding="utf-8", errors="replace")
        for lineno, line in iter_markdown_link_lines(text):
            for match in LINK_RE.finditer(line):
                target = next(group for group in match.groups() if group)
                target = target.strip()
                if not target or is_external_target(target):
                    continue
                if "<" in target or ">" in target:
                    continue
                target = target.split("#", 1)[0].split("?", 1)[0]
                if not target:
                    continue
                target = urllib.parse.unquote(target)
                resolved = (path.parent / target).resolve()
                try:
                    resolved.relative_to(ROOT)
                except ValueError:
                    continue
                if not resolved.exists():
                    errors.append(f"{rel(path)}:{lineno}: broken local link {target!r}")


def heading_anchors(text: str) -> set[str]:
    """The anchors GitHub gives a file's headings, and the ids written in its HTML."""
    anchors = set(re.findall(r"\b(?:id|name)=[\"']([^\"']+)[\"']", text))
    seen: dict[str, int] = {}
    in_fence = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
        heading = None if in_fence else re.match(r"#{1,6}\s+(.*?)\s*#*$", line)
        if heading:
            words = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading[1]).lower()
            words = re.sub(r"(?<!\w)(_+)(\S(?:.*?\S)?)\1(?!\w)", r"\2", words)       # _emphasis_
            slug = re.sub(r"[^\w\- ]", "", words).replace(" ", "-")
            anchors.add(f"{slug}-{seen[slug]}" if slug in seen else slug)
            seen[slug] = seen.get(slug, 0) + 1
    return anchors


def stale_references(text: str) -> list[tuple[int, str]]:
    """(line, problem) for what a move or a renamed heading leaves behind and no link check reads:
    a folder in an install command, the address of a page of this repository, an in-page anchor."""
    found = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for folder in LOCAL_PLUGIN_RE.findall(line):
            if not (ROOT / folder).is_dir():
                found.append((lineno, f"install command names ./{folder}, which is not in the repository"))
        for page in OWN_PAGE_RE.findall(line):
            if not (ROOT / urllib.parse.unquote(page)).exists():
                found.append((lineno, f"links to {page} on GitHub, which is not in the repository"))
    anchors = heading_anchors(text)
    for lineno, line in iter_markdown_link_lines(text):
        for match in LINK_RE.finditer(line):
            target = next(group for group in match.groups() if group)
            if target.startswith("#") and urllib.parse.unquote(target[1:]) not in anchors:
                found.append((lineno, f"no heading for the link {target}"))
    return found


def check_stale_references(errors: list[str]) -> None:
    for path in markdown_files_to_check():
        if path.name == "CHANGELOG.md":           # history keeps the paths of its day
            continue
        for lineno, problem in stale_references(path.read_text(encoding="utf-8", errors="replace")):
            errors.append(f"{rel(path)}:{lineno}: {problem}")


def check_own_repo_urls(errors: list[str]) -> None:
    for path in sorted(ROOT.rglob("*")):
        if path.suffix not in (".md", ".json") or is_hidden_or_git(path) or not path.is_file():
            continue
        if is_imported_root(path):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if OWN_ACCOUNT not in text:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for match in OWN_REPO_RE.finditer(line):
                if match.group(1).casefold() not in KNOWN_OWN_REPOS:
                    errors.append(
                        f"{rel(path)}:{lineno}: {OWN_ACCOUNT}/{match.group(1)} is not a real "
                        "repository; point at the awesome-journal-skills monorepo instead")


# Hero artwork: the images at the top of the two READMEs, plus the logos and codes
# beside them. Each entry is (path, width, height, minimum bytes).
#
# Why a byte floor and not just the dimensions: `assets/banner-en.png` was once
# overwritten by a screenshot of a bot-check interstitial captured at exactly the
# banner's size. Every dimension still agreed; only the file size gave it away, because
# a mostly-white error page compresses to a tenth of what the real artwork does. The
# floors below sit at roughly half of each asset's committed size, which is loose
# enough for an honest re-export and tight enough to catch a substitution.
HERO_ASSETS = [
    ("assets/banner-zh.png", 2400, 1040, 250_000),
    ("assets/banner-en.png", 2400, 1040, 250_000),
    ("assets/partners-zh.png", 2400, 500, 20_000),
    ("assets/partners-en.png", 2400, 500, 20_000),
    ("assets/brand/statspai-wordmark.png", 1483, 287, 8_000),
    ("assets/statspai-logo.png", 2400, 677, 35_000),
    ("assets/statspai-logo-dark.png", 2400, 677, 35_000),
    ("assets/stanford-reap-logo.png", 812, 178, 15_000),
]

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_size(data: bytes) -> tuple[int, int] | None:
    """(width, height) from the IHDR chunk, or None if this is not a PNG."""
    if not data.startswith(PNG_MAGIC) or len(data) < 24:
        return None
    return struct.unpack(">II", data[16:24])


def check_hero_assets(errors: list[str]) -> None:
    for name, width, height, min_bytes in HERO_ASSETS:
        path = ROOT / name
        if not path.exists():
            errors.append(f"{name}: hero asset is missing")
            continue
        data = path.read_bytes()
        size = png_size(data)
        if size is None:
            errors.append(f"{name}: not a PNG (the file was replaced by something else)")
            continue
        if size != (width, height):
            errors.append(
                f"{name}: is {size[0]}x{size[1]}, expected {width}x{height} — update "
                "HERO_ASSETS in the same commit if the artwork was redesigned")
        if len(data) < min_bytes:
            errors.append(
                f"{name}: {len(data):,} bytes is below the {min_bytes:,}-byte floor. "
                "A blank or error-page capture compresses this small; the artwork does "
                "not")


# --- documented counts -------------------------------------------------------------
# Numbers written into prose drift silently. `journal-match.md` and the journal-selection
# README described a 743-venue index, 289 depth packs, a retrieval vocabulary "300 terms
# deep" and "1,725 adjacency edges" long after those artefacts held 744, 290, 900 and
# 1,511 — every one of them a generated file sitting in the same directory as the
# sentence describing it. `check_readme_badges` reconciles the two root READMEs, which is
# where a *reader* meets a count; nothing reconciled the capability docs, which is where
# an *agent* meets one. An agent told the index is 300 terms deep will explain a tool
# that has not existed since the depth was measured and raised.
#
# Each entry pins one prose number to the artefact it is about: every occurrence of the
# pattern in that file must equal the value computed from the file it describes. Thousands
# separators are tolerated on the way in, so both "1511" and "1,511" satisfy the check.

VENUE_INDEX = ROOT / "shared-resources/journal-selection/venue-index.tsv"
SCOPE_POSTINGS = ROOT / "shared-resources/journal-selection/scope-postings.tsv"
TOPIC_POSTINGS = ROOT / "shared-resources/journal-selection/topic-postings.tsv"
LADDER = ROOT / "shared-resources/journal-selection/ladder.tsv"
GOLD_SET = ROOT / "shared-resources/journal-selection/eval/gold-set.tsv"

NUM = r"([\d,]+)"
DOCUMENTED_COUNTS: list[tuple[str, str, str]] = [
    # (file, pattern capturing the number, live-value key)
    ("shared-resources/journal-selection/journal-match.md",
     rf"\*\*{NUM} venues\*\* are in", "venues"),
    ("shared-resources/journal-selection/journal-match.md",
     rf"venue-index\.tsv\) \({NUM} venues\)", "venues"),
    ("shared-resources/journal-selection/journal-match.md",
     rf"own depth pack \({NUM}\)", "depth_venues"),
    ("shared-resources/journal-selection/journal-match.md",
     rf"breadth bundle \({NUM}\)", "breadth_venues"),
    ("shared-resources/journal-selection/journal-match.md",
     rf"full {NUM}-term scope vocabulary", "postings_depth"),
    ("shared-resources/journal-selection/journal-match.md",
     rf"ladder\.tsv\) \({NUM} adjacency edges\)", "ladder_edges"),
    ("shared-resources/journal-selection/README.md",
     rf"index of \*\*{NUM} venues\*\*", "venues"),
    ("shared-resources/journal-selection/README.md",
     rf"vocabulary, {NUM} terms deep", "postings_depth"),
    ("shared-resources/journal-selection/README.md",
     rf"\*\*{NUM} adjacency edges\*\*", "ladder_edges"),
    ("shared-resources/journal-selection/README.md",
     rf"full {NUM}-term vocabulary", "postings_depth"),
    ("shared-resources/journal-selection/README.md",
     rf"A {NUM}-paper gold set", "gold_papers"),
    ("tools/README.md", rf"stable index of all {NUM} venues", "venues"),
    ("tools/README.md", rf"\({NUM} depth packs", "depth_venues"),
    ("tools/README.md", rf"depth packs \+ {NUM} breadth-bundle profiles", "breadth_venues"),
    ("tools/README.md", rf"the {NUM}-term-deep inverted index", "postings_depth"),
    ("tools/README.md", rf"rank the {NUM} indexed venues", "venues"),
    ("shared-resources/journal-selection/README.md",
     rf"reaches {NUM} of the", "topic_venues"),
]


def _tsv_rows(path: Path) -> int:
    """Data rows in a TSV — the header line does not count."""
    with path.open(encoding="utf-8") as handle:
        return max(sum(1 for line in handle if line.strip()) - 1, 0)


def _postings_depth(path: Path) -> int | None:
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if not line.startswith("#"):
                break
            key, _, value = line[1:].rstrip("\n").partition("\t")
            if key == "depth" and value.isdigit():
                return int(value)
    return None


def live_documented_counts(errors: list[str]) -> dict[str, int]:
    """The generated artefacts' own numbers, read from the artefacts."""
    values: dict[str, int] = {}
    if VENUE_INDEX.exists():
        depth = breadth = 0
        with VENUE_INDEX.open(encoding="utf-8") as handle:
            header = handle.readline().rstrip("\n").split("\t")
            try:
                column = header.index("coverage")
            except ValueError:
                column = None
            rows = 0
            for line in handle:
                if not line.strip():
                    continue
                rows += 1
                if column is not None:
                    field = line.rstrip("\n").split("\t")[column]
                    if field == "depth":
                        depth += 1
                    elif field == "breadth":
                        breadth += 1
        values["venues"] = rows
        values["depth_venues"] = depth
        values["breadth_venues"] = breadth
    if LADDER.exists():
        values["ladder_edges"] = _tsv_rows(LADDER)
    if GOLD_SET.exists():
        values["gold_papers"] = _tsv_rows(GOLD_SET)
    if TOPIC_POSTINGS.exists():
        # How many venues the subject vocabulary actually reached. Stated in prose next
        # to a claim about what it is worth, so it is guarded like every other count —
        # the harvest is re-run as packs are added and the number moves with it.
        with TOPIC_POSTINGS.open(encoding="utf-8") as handle:
            for line in handle:
                if not line.startswith("#"):
                    break
                key, _, value = line[1:].rstrip("\n").partition("\t")
                if key == "covered" and value.isdigit():
                    values["topic_venues"] = int(value)
                    break
    if SCOPE_POSTINGS.exists():
        depth_header = _postings_depth(SCOPE_POSTINGS)
        if depth_header is None:
            errors.append(
                "shared-resources/journal-selection/scope-postings.tsv has no #depth "
                "header — regenerate with tools/gen_venue_index.py")
        else:
            values["postings_depth"] = depth_header
    return values


def check_documented_counts(errors: list[str]) -> None:
    live = live_documented_counts(errors)
    if live.get("venues") is not None and live["venues"] != EXPECTED_VENUE_COUNT:
        errors.append(
            f"venue-index.tsv holds {live['venues']} venues but EXPECTED_VENUE_COUNT is "
            f"{EXPECTED_VENUE_COUNT} — regenerate the index or update the tripwire")
    for name, pattern, key in DOCUMENTED_COUNTS:
        path = ROOT / name
        if not path.exists():
            errors.append(f"{name}: documented-count target is missing")
            continue
        expected = live.get(key)
        if expected is None:
            continue                      # the artefact itself is absent; reported above
        text = path.read_text(encoding="utf-8")
        found = re.findall(pattern, text)
        if not found:
            errors.append(
                f"{name}: no longer states its {key.replace('_', ' ')} in the expected "
                f"wording (pattern {pattern!r}) — the sentence was rewritten, so either "
                "restore a stated count or drop this entry from DOCUMENTED_COUNTS")
            continue
        for raw in found:
            if int(raw.replace(",", "")) != expected:
                errors.append(
                    f"{name}: states {raw} for {key.replace('_', ' ')}, but the generated "
                    f"artefact holds {expected:,}")


def print_live_counts() -> int:
    skill_count = len(iter_skill_files())
    pack_roots = set(first_party_plugin_roots())
    print("Live repository inventory (copy into the EXPECTED_* tripwires + README badges):")
    print(f"  EXPECTED_SKILL_COUNT          = {skill_count}")
    print(f"  EXPECTED_PACK_COUNT           = {len(pack_roots)}")
    return 0


def main() -> int:
    if "--counts" in sys.argv[1:]:
        return print_live_counts()
    errors: list[str] = []
    check_counts(errors)
    check_documented_counts(errors)
    check_external_import_policy(errors)
    check_layout(errors)
    check_readme_badges(errors)
    check_readme_parity(errors)
    check_root_marketplace(errors)
    check_plugin_metadata(errors)
    check_pack_documentation(errors)
    check_source_maps(errors)
    check_skill_frontmatter(errors)
    check_china_packs(errors)
    check_bundle_routers(errors)
    check_showcase(errors)
    check_hero_assets(errors)
    check_markdown_links(errors)
    check_stale_references(errors)
    check_own_repo_urls(errors)

    if errors:
        print("Repository audit failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        "Repository audit passed: "
        f"{EXPECTED_SKILL_COUNT} canonical skills, "
        f"{EXPECTED_PACK_COUNT} curated packs, "
        f"{EXPECTED_VENUE_COUNT} venues in {len(SECTIONS)} sections, "
        f"{EXPECTED_SHOWCASE_CASES} executed showcase cases."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
