#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Public API binary/source signature check against the previous v0.0.* tag
# using javap -public. Fails if any public type or member signature present
# in the previous release tag was removed or incompatibly altered (excluding
# compile-time String constant values such as Pain001Client.VERSION).
set -euo pipefail

cd "$(dirname "$0")/.."

current_ver=$(awk '/<artifactId>pain001-sdk<\/artifactId>/ {f=1; next}
  f && /<version>/ {gsub(/.*<version>|<\/version>.*/, ""); print; exit}' pom.xml)
prev_tag=$(git tag --list 'v0.0.*' --sort=-version:refname | grep -vx "v$current_ver" | head -n 1 || true)

if [ -z "$prev_tag" ]; then
  echo "api-check: no previous v0.0.* git tag found; nothing to diff"
  exit 0
fi

if [ ! -f target/classpath.txt ] || [ ! -d target/classes ]; then
  ./mvnw -B -q -DskipTests compile dependency:build-classpath \
    -Dmdep.outputFile=target/classpath.txt -Dmdep.includeScope=runtime
fi

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

git archive "$prev_tag" src/main/java | tar -xf - -C "$work"
mkdir -p "$work/old-classes"
javac --release 17 -cp "$(cat target/classpath.txt)" \
  -d "$work/old-classes" $(find "$work/src/main/java" -name '*.java' | LC_ALL=C sort)

dump_sigs() {
  local dir=$1
  local classes
  classes=$(cd "$dir" && find com -name '*.class' | sed 's/\.class$//; s:/:.:g' | LC_ALL=C sort)
  javap -public -cp "$dir:$(cat target/classpath.txt)" $classes \
    | grep -v '^Compiled from '
}

dump_sigs "$work/old-classes" > "$work/old.javap"
dump_sigs "target/classes" > "$work/new.javap"

python3 - "$work/old.javap" "$work/new.javap" "$prev_tag" << 'PY'
import sys
from pathlib import Path

old_lines = [ln.strip() for ln in Path(sys.argv[1]).read_text().splitlines() if ln.strip() and ln.strip() != "}"]
new_set = {ln.strip() for ln in Path(sys.argv[2]).read_text().splitlines() if ln.strip() and ln.strip() != "}"}
missing = [ln for ln in old_lines if ln not in new_set]
if missing:
    print(f"api-check: breaking public API changes since {sys.argv[3]}:", file=sys.stderr)
    for ln in missing:
        print(f"  missing: {ln}", file=sys.stderr)
    sys.exit(1)
print(f"api-check: public API compatible with {sys.argv[3]} ({len(old_lines)} public declarations verified)")
PY
