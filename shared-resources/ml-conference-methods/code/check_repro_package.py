#!/usr/bin/env python3
"""Smoke-check an ML reproduction package for common missing files.

This is intentionally lightweight and dependency-free. It does not validate
scientific correctness; it only catches packaging gaps an agent should flag
before review or public release. The identity check finds .git directories, and
home-directory paths and e-mail addresses in text files up to 2 MB. It does not
read other hidden folders, PDF or image metadata, or names; a PASS does not prove
that the package is anonymous. Use --public to skip it after acceptance or for a
venue whose reviewers see author names.
"""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

README_SUFFIXES = {"", ".md", ".txt", ".rst", ".pdf"}
ENV_NAMES = {
    "environment.yml",
    "environment.yaml",
    "requirements.txt",
    "pyproject.toml",
    "Pipfile",
    "poetry.lock",
    "conda.yml",
    "uv.lock",
    "renv.lock",
    "Project.toml",
    "Dockerfile",
}
# Matched at the start of a word, so "train" does not match "constraints.py".
SCRIPT = re.compile(r"(?:^|[^a-z])(?:run|rerun|train|pretrain|retrain|eval|reproduc|main|make)")
CONFIG_NAMES = {"configs", "config", "conf", "experiments"}
SKIP_DIRS = {"__pycache__", "node_modules", "renv", "site-packages", "venv"}
TEXT_SUFFIXES = {
    "", ".md", ".txt", ".rst", ".py", ".r", ".jl", ".sh", ".ipynb", ".yml", ".yaml",
    ".toml", ".json", ".cfg", ".ini", ".log", ".tex", ".bib", ".html", ".mk", ".cmake",
    ".c", ".h", ".cc", ".cpp", ".hpp", ".cu", ".java", ".go", ".rs", ".js", ".ts", ".m",
    ".lean", ".v", ".ml", ".hs",
}
MAX_BYTES = 2_000_000  # notebooks with saved outputs are often larger than 250 kB
SEED_NOTE = re.compile(r"seed|random_state|default_rng\(\s*\w|PRNGKey\(\s*\w|random\.key\(\s*\w", re.IGNORECASE)
# Home paths are case-sensitive, so a web route such as "/users/list" does not match.
IDENTITY = re.compile(
    r"(?:/Users/|/home/|[A-Za-z]:\\{1,2}[Uu]sers\\{1,2})(?!(?:user|username|ubuntu|runner|anonymous|shared)\b)\w"
    r"|\b[\w.+-]{1,64}@(?!example\.|anonymous\.)[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b"
)


def files_in(root: Path):
    """Yield package files, skipping hidden, virtual-environment and cache directories."""
    for folder, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d.lower() not in SKIP_DIRS]
        for name in names:
            yield Path(folder) / name


def has_readme(root: Path) -> bool:
    return any(
        c.is_file() and c.stem.lower() == "readme" and c.suffix.lower() in README_SUFFIXES
        for c in root.iterdir()
    )


def has_named(path: Path, names: set[str]) -> bool:
    return any((path / name).exists() for name in names)


def has_script(path: Path) -> bool:
    return any(
        c.suffix.lower() in {"", ".py", ".sh", ".r", ".jl", ".ipynb", ".mk"}
        and SCRIPT.search(c.stem.lower())
        for c in files_in(path)
    )


def files_matching(root: Path, pattern: re.Pattern[str]) -> list[str]:
    found = []
    for child in files_in(root):
        if child.suffix.lower() not in TEXT_SUFFIXES or not child.is_file():
            continue
        if child.stat().st_size > MAX_BYTES:
            continue
        if pattern.search(child.read_text(encoding="utf-8", errors="ignore")):
            found.append(str(child.relative_to(root)))
    return sorted(found)


def git_dirs(root: Path) -> list[str]:
    """Commit history names the authors; look below the root too (e.g. code/.git)."""
    found = []
    for folder, dirs, names in os.walk(root):
        if ".git" in dirs or ".git" in names:
            found.append(str((Path(folder) / ".git").relative_to(root)))
        dirs[:] = [d for d in dirs if not d.startswith(".") and d.lower() not in SKIP_DIRS]
    return sorted(found)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="Path to the reproduction package root")
    parser.add_argument(
        "--public",
        action="store_true",
        help="Public release or named-author review: skip the identity-leak check",
    )
    args = parser.parse_args()

    root = args.package.resolve()
    if not root.exists() or not root.is_dir():
        print(f"ERROR: {root} is not a directory")
        return 2

    checks = [
        ("README present", has_readme(root)),
        ("environment/dependency file present", has_named(root, ENV_NAMES)),
        ("run/eval/reproduce script present", has_script(root)),
        ("config directory or file present", any(c.stem.lower() in CONFIG_NAMES for c in root.iterdir())),
        ("seed or random-state note present", bool(files_matching(root, SEED_NOTE))),
    ]
    leaks = []
    if not args.public:
        leaks = git_dirs(root) + files_matching(root, IDENTITY)
        checks.append(("no obvious identity leak (anonymous review)", not leaks))

    failures = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(f"{'PASS' if ok else 'WARN'}: {name}")

    if failures:
        print("\nWarnings do not prove the package is unusable, but they are reviewer-risk items:")
        for item in failures:
            print(f"- {item}")
        if leaks:
            print("Look for author identity in: " + ", ".join(leaks[:20]))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
