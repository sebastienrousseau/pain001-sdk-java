#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Validate README template compliance, PR template, prose hygiene and built manual author link."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PROJECT = "pain001-sdk-java"
AUTHOR_COPY = '© 2026 <a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>'
EXPECTED_HEADINGS = [
    "Contents",
    "Install",
    "Requirements",
    "Quick Start",
    f"The {PROJECT} ecosystem",
    "Capabilities at a glance",
    "Ecosystem comparison",
    "Benchmarks",
    "Features",
    "Configuration",
    "Examples",
    f"When not to use {PROJECT}",
    "Development",
    "Security",
    "Documentation",
    "Stability guarantees",
    "License",
]
FENCED_RE = re.compile(r"(?ms)^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$")
INLINE_RE = re.compile(r"`[^`\n]*`")
TOKEN_RE = re.compile(r"\{\{\s*[A-Z][A-Z0-9_]*\s*\}\}")
HEADING_RE = re.compile(r"(?m)^## ([^\n]+)$")


def strip_code(text: str) -> str:
    return INLINE_RE.sub("", FENCED_RE.sub("", text))


def check_readme() -> list[str]:
    errors: list[str] = []
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    actual = HEADING_RE.findall(readme)
    if actual != EXPECTED_HEADINGS:
        errors.append(f"README.md headings {actual} != expected {EXPECTED_HEADINGS}")
    for tok in sorted(set(TOKEN_RE.findall(strip_code(readme)))):
        errors.append(f"README.md: unresolved template token {tok}")
    for marker in (
        "<!-- SPDX-" + "License-Identifier:",
        '<p align="center">',
        f'<h1 align="center">{PROJECT}</h1>',
        "ossf-scorecard",
        f"https://cloudcdn.pro/{PROJECT}/v1/logos/{PROJECT}.svg",
        f"https://cloudcdn.pro/{PROJECT}/v1/images/demo-",
        "https://github.com/sebastienrousseau/pain001/blob/main/docs/IMPLEMENTATION-PLAN.md",
    ):
        if marker not in readme:
            errors.append(f"README.md: missing required signal {marker!r}")
    urls = re.findall(r'https?://[^\s"\'<>)]+', readme)
    if any(urlparse(u).hostname == "raw.githubusercontent.com" for u in urls):
        errors.append("README.md: raw.githubusercontent.com image URL prohibited (use cloudcdn.pro)")
    if not (any(t in readme.lower() for t in ("minimum toolchain", "toolchain policy")) and "|" in readme):
        errors.append("README.md: missing minimum-toolchain policy table")
    return errors


def check_pr_template() -> list[str]:
    errors: list[str] = []
    pr_path = ROOT / ".github" / "pull_request_template.md"
    if not pr_path.is_file():
        return [".github/pull_request_template.md is missing"]
    text = pr_path.read_text(encoding="utf-8")
    for section in ("This PR ", "## Highlights ⭐️", "## What's Changed", "## Validation", "## Checksums", "**Full Changelog**"):
        if section not in text:
            errors.append(f".github/pull_request_template.md: missing {section!r}")
    return errors


def check_em_dashes() -> list[str]:
    errors: list[str] = []
    targets = [
        ROOT / "README.md",
        ROOT / "CHANGELOG.md",
        ROOT / ".github" / "pull_request_template.md",
        ROOT / "docs" / "MIGRATION.md",
        ROOT / "docs" / "packaging.md",
        ROOT / "pkg" / "README.md",
        ROOT / "fuzz" / "README.md",
        *sorted((ROOT / "releases").glob("*.md")),
    ]
    for path in targets:
        if path.is_file() and "\u2014" in path.read_text(encoding="utf-8"):
            errors.append(f"{path.relative_to(ROOT)}: contains prohibited em dash (U+2014)")
    return errors


def check_site(site: Path) -> list[str]:
    pages = sorted(site.rglob("*.html"))
    if not pages:
        return [f"{site}: no HTML pages found"]
    return [
        f"{p.relative_to(site)}: missing author copyright link"
        for p in pages
        if AUTHOR_COPY not in p.read_text(encoding="utf-8", errors="replace")
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, help="verify author link on built HTML site")
    args = parser.parse_args()

    if args.site:
        errors = check_site(args.site)
    else:
        errors = check_readme() + check_pr_template() + check_em_dashes()

    for err in errors:
        print(f"check_docs: {err}", file=sys.stderr)
    if errors:
        return 1
    print("check_docs: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
