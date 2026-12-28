#!/usr/bin/env python3
"""Smoke-check an econometrics simulation or replication package layout."""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

README_SUFFIXES = {"", ".md", ".txt", ".rst", ".pdf"}
ENV_NAMES = {
    "requirements.txt",
    "environment.yml",
    "environment.yaml",
    "pyproject.toml",
    "renv.lock",
    "DESCRIPTION",
    "Project.toml",
    "stata.trk",
}
# Matched at the start of a word, so "main" does not match "domain.R".
MASTER_SCRIPT = re.compile(r"(?:^|[^a-z])(?:master|run[_-]?all|run$|main|sims?(?![a-z])|simul|monte|replicat|make)")
SETUP_SCRIPT = re.compile(r"(?:^|[^a-z])(?:setup|install)")
SCRIPT_SUFFIXES = {".py", ".r", ".do", ".m", ".jl", ".sh", ".mk", ""}
DATA_DIRS = {"data", "input", "raw", "processed"}
OUTPUT_DIRS = {"output", "outputs", "results", "tables", "figures"}
SKIP_DIRS = {"__pycache__", "node_modules", "renv", "site-packages", "venv"}
ACCESS_NOTE = re.compile(r"data (?:and code )?availability|data access|access to (?:the )?data")
# "rng(1)" is MATLAB's seed call; "default_rng(1)" is NumPy's. rng("shuffle") seeds from the clock.
SEED_NOTE = re.compile(r"seed|random_state|\brng\s*\((?!\s*['\"]shuffle)\s*[\w'\"]|default_rng\(\s*\w")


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


def has_dir(root: Path, names: set[str]) -> bool:
    return any(c.is_dir() and c.name.lower() in names for c in root.iterdir())


def has_script(root: Path, pattern: re.Pattern[str]) -> bool:
    return any(
        c.suffix.lower() in SCRIPT_SUFFIXES and pattern.search(c.stem.lower())
        for c in files_in(root)
    )


def has_software_file(root: Path) -> bool:
    """A lock/manifest file at the root, a setup script, or Stata's package log."""
    return (
        any((root / name).exists() for name in ENV_NAMES)
        or has_script(root, SETUP_SCRIPT)
        or any(c.name == "stata.trk" for c in files_in(root))
    )


def has_text(files, suffixes: set[str], pattern: re.Pattern[str]) -> bool:
    for child in files:
        if child.suffix.lower() not in suffixes or not child.is_file():
            continue
        if child.stat().st_size > 250_000:
            continue
        if pattern.search(child.read_text(encoding="utf-8", errors="ignore").lower()):
            return True
    return False


def has_access_note(root: Path) -> bool:
    readmes = [c for c in root.iterdir() if c.stem.lower() == "readme"]
    return has_text(readmes, {"", ".md", ".txt", ".rst"}, ACCESS_NOTE)


def has_seed_note(root: Path) -> bool:
    return has_text(files_in(root), {".md", ".txt", ".py", ".r", ".do", ".jl", ".m"}, SEED_NOTE)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="Path to the package root")
    args = parser.parse_args()

    root = args.package.resolve()
    if not root.exists() or not root.is_dir():
        print(f"ERROR: {root} is not a directory")
        return 2

    checks = [
        ("README present", has_readme(root)),
        ("environment/software file present", has_software_file(root)),
        ("master simulation or replication script present", has_script(root, MASTER_SCRIPT)),
        ("data/input directory or access note present", has_dir(root, DATA_DIRS) or has_access_note(root)),
        ("output/results directory present", has_dir(root, OUTPUT_DIRS)),
        ("seed or random-state note present", has_seed_note(root)),
    ]

    failures = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(f"{'PASS' if ok else 'WARN'}: {name}")

    if failures:
        print("\nWarnings are reviewer-risk items, not proof that the package is unusable:")
        for item in failures:
            print(f"- {item}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
