#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Verify README install snippets and compile the Java Quick Start block."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "target" / "readme-snippets"
BLOCK_RE = re.compile(r"^```(\w+)\n(.*?)^```$", re.MULTILINE | re.DOTALL)


def pom_coordinates() -> tuple[str, str, str]:
    ns = {"m": "http://maven.apache.org/POM/4.0.0"}
    root = ET.parse(ROOT / "pom.xml").getroot()
    return (
        root.findtext("m:groupId", default="", namespaces=ns),
        root.findtext("m:artifactId", default="", namespaces=ns),
        root.findtext("m:version", default="", namespaces=ns),
    )


def wrap_java(code: str, index: int) -> tuple[str, str]:
    lines = code.rstrip().splitlines()
    imports = [ln for ln in lines if ln.strip().startswith("import ")]
    body = [ln for ln in lines if not ln.strip().startswith("import ")]
    name = f"ReadmeQuickStart{index}"
    indented = "\n".join(("    " + ln) if ln else "" for ln in body)
    src = (
        "\n".join(imports)
        + f"\n\npublic final class {name} {{\n"
        + f"  private {name}() {{}}\n\n"
        + f"  public static void main(String[] args) throws Exception {{\n{indented}\n  }}\n}}\n"
    )
    return name, src


def main() -> int:
    gid, aid, ver = pom_coordinates()
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True, exist_ok=True)

    saw_xml = False
    saw_kotlin = False
    java_files: list[Path] = []

    for lang, code in BLOCK_RE.findall(readme):
        if lang == "xml":
            dep = ET.fromstring(code)
            got = (dep.findtext("groupId"), dep.findtext("artifactId"), dep.findtext("version"))
            if dep.tag != "dependency" or got != (gid, aid, ver):
                print(f"readme_snippets: XML dependency {got} != {(gid, aid, ver)}", file=sys.stderr)
                return 1
            saw_xml = True
        elif lang == "kotlin":
            want = f'implementation("{gid}:{aid}:{ver}")'
            if code.strip() != want:
                print(f"readme_snippets: Gradle snippet {code.strip()!r} != {want!r}", file=sys.stderr)
                return 1
            saw_kotlin = True
        elif lang == "java":
            name, src = wrap_java(code, len(java_files) + 1)
            dest = OUT / f"{name}.java"
            dest.write_text(src, encoding="utf-8")
            java_files.append(dest)

    if not (saw_xml and saw_kotlin and java_files):
        print("readme_snippets: missing xml, kotlin or java block in README.md", file=sys.stderr)
        return 1

    if "--manifest-only" in sys.argv:
        print("readme_snippets: install coordinates verified")
        return 0

    cp_file = ROOT / "target" / "classpath.txt"
    classes_dir = ROOT / "target" / "classes"
    if not cp_file.is_file() or not classes_dir.is_dir():
        print("readme_snippets: run `make classpath build` before compiling snippets", file=sys.stderr)
        return 1

    cp = str(classes_dir) + os.pathsep + cp_file.read_text(encoding="utf-8").strip()
    out_classes = OUT / "classes"
    out_classes.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["javac", "--release", "17", "-Xlint:all", "-Werror", "-d", str(out_classes), "-cp", cp, *[str(p) for p in java_files]],
        check=True,
    )
    print(f"readme_snippets: verified Maven/Gradle install snippets and compiled {len(java_files)} Quick Start block(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
