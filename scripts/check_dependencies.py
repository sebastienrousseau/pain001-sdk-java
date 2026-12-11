#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Enforce AGENTS.md section 11.4 dependency baseline and pinning invariants."""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE_PATH = ROOT / "dependency-baseline.json"
USES_RE = re.compile(r"^\s*-?\s*uses:\s*([^\s#@]+)@([^\s#]+)", re.MULTILINE)
SHA40_RE = re.compile(r"^[0-9a-f]{40}$")
FROM_RE = re.compile(r"^\s*FROM\s+([^\s@]+)(?:@sha256:([0-9a-f]{64}))?", re.MULTILINE)
REQ_PKG_RE = re.compile(r"^([A-Za-z0-9_.-]+)==", re.MULTILINE)


def collect() -> tuple[dict[str, object], list[str]]:
    errors: list[str] = []
    ns = {"m": "http://maven.apache.org/POM/4.0.0"}
    pom = ET.parse(ROOT / "pom.xml").getroot()
    maven_deps = sorted(
        {
            f"{d.findtext('m:groupId', default='', namespaces=ns)}:{d.findtext('m:artifactId', default='', namespaces=ns)}"
            for d in pom.findall(".//m:dependencies/m:dependency", ns)
        }
    )

    checksum_lines = 0
    for summary in sorted((ROOT / ".mvn" / "checksums").glob("*.sha256")):
        checksum_lines += sum(1 for line in summary.read_text(encoding="utf-8").splitlines() if line.strip())

    actions: set[str] = set()
    for wf in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        text = wf.read_text(encoding="utf-8")
        for action, ref in USES_RE.findall(text):
            if action.startswith("./"):
                continue
            actions.add(action)
            if not SHA40_RE.match(ref):
                errors.append(f"{wf.relative_to(ROOT)}: unpinned action {action}@{ref} (expected 40-char commit SHA)")

    images: set[str] = set()
    devc = json.loads(
        "\n".join(
            line for line in (ROOT / ".devcontainer" / "devcontainer.json").read_text(encoding="utf-8").splitlines()
            if not line.lstrip().startswith("//")
        )
    )
    img = devc.get("image", "")
    if "@sha256:" not in img:
        errors.append(f".devcontainer/devcontainer.json: image not digest-pinned: {img}")
    images.add(img.split("@", 1)[0].split(":", 1)[0])

    cflite_df = ROOT / ".clusterfuzzlite" / "Dockerfile"
    if cflite_df.is_file():
        for name, digest in FROM_RE.findall(cflite_df.read_text(encoding="utf-8")):
            if not digest:
                errors.append(f".clusterfuzzlite/Dockerfile: FROM {name} is not pinned by @sha256 digest")
            images.add(name.split(":", 1)[0])

    docs_pkgs = len(REQ_PKG_RE.findall((ROOT / "docs" / "requirements.txt").read_text(encoding="utf-8")))
    srv_pkgs = len(REQ_PKG_RE.findall((ROOT / "ci" / "server-requirements.txt").read_text(encoding="utf-8")))

    current = {
        "actions": sorted(actions),
        "images": sorted(images),
        "maven": maven_deps,
        "maven_checksums_max": checksum_lines,
        "python_docs_max": docs_pkgs,
        "python_server_max": srv_pkgs,
    }
    return current, errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-baseline", action="store_true")
    args = parser.parse_args()

    current, errors = collect()
    if errors:
        for err in errors:
            print(f"dependencies: {err}", file=sys.stderr)
        return 1

    if args.write_baseline:
        BASELINE_PATH.write_text(json.dumps(current, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"dependencies: wrote {BASELINE_PATH.name}")
        return 0

    if not BASELINE_PATH.is_file():
        print("dependencies: missing dependency-baseline.json", file=sys.stderr)
        return 1

    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    for list_key in ("maven", "actions", "images"):
        added = sorted(set(current[list_key]) - set(baseline.get(list_key, [])))
        if added:
            errors.append(f"unapproved new {list_key} entries: {added}")

    for count_key in ("maven_checksums_max", "python_docs_max", "python_server_max"):
        cur_val = int(current[count_key])
        max_val = int(baseline.get(count_key, -1))
        if cur_val > max_val:
            errors.append(f"{count_key} grew from {max_val} to {cur_val}")

    for err in errors:
        print(f"dependencies: {err}", file=sys.stderr)
    if errors:
        return 1
    print("dependencies: all manifests, checksums, actions and images match or shrink baseline")
    return 0


if __name__ == "__main__":
    sys.exit(main())
