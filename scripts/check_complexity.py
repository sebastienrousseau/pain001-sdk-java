#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Enforce AGENTS.md section 0.4 complexity ceilings on Java sources.

Ceilings per method / constructor:
  - Cyclomatic complexity (McCabe): <= 10
  - Cognitive complexity (SonarSource): <= 15
  - Halstead difficulty: <= 30
  - Lines of code per method: <= 60
Ceiling per file:
  - Lines of code per file: <= 500

Offenders recorded in complexity-baseline.json may not worsen, and no new
offender may appear; once an offender drops within every ceiling it must be
removed from the baseline.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE_PATH = ROOT / "complexity-baseline.json"
CEILINGS = {
    "cyclomatic": 10,
    "cognitive": 15,
    "halstead": 30.0,
    "method_lines": 60,
    "file_lines": 500,
}

TOKEN_RE = re.compile(
    r"""
    //[^\n]*                                  | # line comment
    /\*[\s\S]*?\*/                            | # block comment
    "(?:\\.|[^"\\])*"                         | # string literal
    '(?:\\.|[^'\\])*'                         | # char literal
    \d+(?:\.\d+)?(?:[eE][+-]?\d+)?[fFdDlL]?   | # number
    [A-Za-z_$][A-Za-z0-9_$]*                  | # identifier / keyword
    &&|\|\||==|!=|<=|>=|->|::|\+\+|--         | # multi-char operators
    [@+\-*/%&|^!~<>?:=;,.\[\](){}]              # single-char punctuation/op
    """,
    re.VERBOSE,
)

JAVA_KEYWORDS = {
    "abstract", "assert", "boolean", "break", "byte", "case", "catch", "char",
    "class", "const", "continue", "default", "do", "double", "else", "enum",
    "extends", "final", "finally", "float", "for", "goto", "if", "implements",
    "import", "instanceof", "int", "interface", "long", "native", "new",
    "package", "private", "protected", "public", "record", "return", "short",
    "static", "strictfp", "super", "switch", "synchronized", "this", "throw",
    "throws", "transient", "try", "void", "volatile", "while", "yield",
}
LITERAL_WORDS = {"true", "false", "null", "this", "super"}
TYPE_WORDS = {"class", "interface", "enum", "record"}
CONTROL_PARENS = {"if", "for", "while", "switch", "catch", "try", "synchronized"}


@dataclass
class Token:
    kind: str  # "kw", "id", "lit", "op", "punc"
    text: str
    line: int


def tokenize(source: str) -> list[Token]:
    tokens: list[Token] = []
    for match in TOKEN_RE.finditer(source):
        raw = match.group(0)
        if raw.startswith("//") or raw.startswith("/*"):
            continue
        line = source.count("\n", 0, match.start()) + 1
        if raw[0] in ('"', "'") or raw[0].isdigit() or raw in LITERAL_WORDS:
            kind = "lit"
        elif raw in JAVA_KEYWORDS:
            kind = "kw"
        elif raw[0].isalpha() or raw[0] in ("_", "$"):
            kind = "id"
        elif raw in "{}()[];,.":
            kind = "punc"
        else:
            kind = "op"
        tokens.append(Token(kind, raw, line))
    return tokens


def halstead_difficulty(body: list[Token]) -> float:
    operators: list[str] = []
    operands: list[str] = []
    for tok in body:
        if tok.kind in ("id", "lit"):
            operands.append(tok.text)
        elif tok.text not in (")", "]", "}"):
            operators.append(tok.text)
    distinct_operands = len(set(operands))
    if not distinct_operands:
        return 0.0
    return round((len(set(operators)) / 2.0) * (len(operands) / distinct_operands), 2)


def cyclomatic_and_cognitive(body: list[Token]) -> tuple[int, int]:
    cyc = 1
    cog = 0
    nesting = 0
    brace_stack: list[bool] = []
    pending_nesting = False
    prev_text = ""
    for tok in body:
        txt = tok.text
        if txt in ("if", "for", "while", "catch"):
            cyc += 1
            if txt == "if" and prev_text == "else":
                cog += 1
            else:
                cog += 1 + nesting
            pending_nesting = True
        elif txt == "case":
            cyc += 1
        elif txt == "switch":
            cog += 1 + nesting
            pending_nesting = True
        elif txt == "else" and prev_text != "}":
            pass
        elif txt in ("&&", "||", "?"):
            cyc += 1
            cog += 1
        elif txt == "{":
            brace_stack.append(pending_nesting)
            if pending_nesting:
                nesting += 1
                pending_nesting = False
        elif txt == "}":
            if brace_stack and brace_stack.pop():
                nesting = max(0, nesting - 1)
            pending_nesting = False
        elif txt == ";":
            pending_nesting = False
        prev_text = txt
    return cyc, cog


def extract_methods(tokens: list[Token]) -> list[tuple[str, int, int, list[Token]]]:
    methods: list[tuple[str, int, int, list[Token]]] = []
    i = 0
    n = len(tokens)
    while i < n:
        if tokens[i].text == "(" and i > 0 and tokens[i - 1].kind == "id":
            name = tokens[i - 1].text
            if name not in CONTROL_PARENS and (i < 2 or tokens[i - 2].text != "new" and tokens[i - 2].text not in TYPE_WORDS):
                depth = 1
                j = i + 1
                while j < n and depth > 0:
                    if tokens[j].text == "(":
                        depth += 1
                    elif tokens[j].text == ")":
                        depth -= 1
                    j += 1
                k = j
                while k < n and tokens[k].text not in ("{", ";"):
                    k += 1
                if k < n and tokens[k].text == "{":
                    between = {t.text for t in tokens[j:k]}
                    before = tokens[i - 2].text if i >= 2 else ";"
                    is_sig = not (between & (TYPE_WORDS | {"@", "(", "="}))
                    if is_sig and before not in ("@", ".", "->", "=", "return", "(", ",", "?"):
                        bdepth = 1
                        m = k + 1
                        while m < n and bdepth > 0:
                            if tokens[m].text == "{":
                                bdepth += 1
                            elif tokens[m].text == "}":
                                bdepth -= 1
                            m += 1
                        start_line = tokens[i - 1].line
                        end_line = tokens[m - 1].line
                        methods.append((name, start_line, end_line, tokens[k + 1 : m - 1]))
                        i = m
                        continue
        i += 1
    return methods


def java_files() -> list[Path]:
    found: list[Path] = []
    for folder in ("src", "examples", "fuzz"):
        base = ROOT / folder
        if base.is_dir():
            found.extend(sorted(base.rglob("*.java")))
    return found


def collect_offenders() -> dict[str, dict[str, float | int]]:
    offenders: dict[str, dict[str, float | int]] = {}
    for path in java_files():
        rel = path.relative_to(ROOT).as_posix()
        source = path.read_text(encoding="utf-8")
        file_lines = len(source.splitlines())
        if file_lines > CEILINGS["file_lines"]:
            offenders[f"{rel}:<file>"] = {"file_lines": file_lines}
        tokens = tokenize(source)
        for name, start, end, body in extract_methods(tokens):
            cyc, cog = cyclomatic_and_cognitive(body)
            hal = halstead_difficulty(body)
            mlines = end - start + 1
            over: dict[str, float | int] = {}
            if cyc > CEILINGS["cyclomatic"]:
                over["cyclomatic"] = cyc
            if cog > CEILINGS["cognitive"]:
                over["cognitive"] = cog
            if hal > CEILINGS["halstead"]:
                over["halstead"] = hal
            if mlines > CEILINGS["method_lines"]:
                over["method_lines"] = mlines
            if over:
                offenders[f"{rel}:{name}@{start}"] = over
    return offenders


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write-baseline", action="store_true")
    args = parser.parse_args()

    offenders = collect_offenders()
    if args.write_baseline:
        BASELINE_PATH.write_text(json.dumps(offenders, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"complexity: wrote {len(offenders)} baseline entries to {BASELINE_PATH.name}")
        return 0

    baseline: dict[str, dict[str, float | int]] = {}
    if BASELINE_PATH.is_file():
        baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))

    errors: list[str] = []
    for key, metrics in sorted(offenders.items()):
        if key not in baseline:
            errors.append(f"new complexity offender: {key} -> {metrics}")
            continue
        for metric, val in metrics.items():
            allowed = baseline[key].get(metric)
            if allowed is None or val > allowed:
                errors.append(f"worsened complexity offender: {key} {metric}={val} (baseline {allowed})")

    for key in sorted(baseline):
        if key not in offenders:
            errors.append(f"stale baseline entry {key} is now within ceilings; shrink complexity-baseline.json")

    for err in errors:
        print(f"complexity: {err}", file=sys.stderr)
    if errors:
        return 1
    print(f"complexity: all Java sources within 10/15/30/60/500 ceilings (baseline entries: {len(baseline)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
