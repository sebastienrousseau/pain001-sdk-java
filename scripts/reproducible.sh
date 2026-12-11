#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Reproducible build verification: builds the release JARs (main, sources,
# Javadoc) and CycloneDX SBOM twice in independent directories with
# SOURCE_DATE_EPOCH and checks that every SHA-256 digest matches byte for byte.
set -euo pipefail

cd "$(dirname "$0")/.."
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-$(git log -1 --format=%ct)}"
timestamp=$(python3 -c 'import os, time; print(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(int(os.environ["SOURCE_DATE_EPOCH"]))))')

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

for slot in a b; do
  mkdir -p "$work/$slot"
  git ls-files -z --cached --others --exclude-standard | tar --null -T - -cf - | tar -xf - -C "$work/$slot"
done

build_one() {
  local dir=$1
  (
    cd "$dir"
    ./mvnw -B -q -Prelease -DskipTests -Dgpg.skip=true \
      -Dproject.build.outputTimestamp="$timestamp" package
    ./mvnw -B -q cyclonedx:makeBom -DoutputFormat=json
    python3 - target/bom.json "$SOURCE_DATE_EPOCH" << 'PY'
import hashlib, json, sys, time, uuid
from pathlib import Path
p = Path(sys.argv[1])
epoch = int(sys.argv[2])
bom = json.loads(p.read_text(encoding="utf-8"))
bom.pop("serialNumber", None)
bom.setdefault("metadata", {})["timestamp"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(epoch))
digest = hashlib.sha256(json.dumps(bom, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
bom["serialNumber"] = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, 'sha256:' + digest)}"
p.write_text(json.dumps(bom, indent=2, sort_keys=True) + "\n", encoding="utf-8")
PY
    cd target
    (sha256sum pain001-sdk-*.jar bom.json 2>/dev/null || shasum -a 256 pain001-sdk-*.jar bom.json) | awk '{print $1 "  " $2}'
  )
}

echo "reproducible: build A (SOURCE_DATE_EPOCH=$SOURCE_DATE_EPOCH, outputTimestamp=$timestamp)"
sums_a=$(build_one "$work/a")
echo "reproducible: build B"
sums_b=$(build_one "$work/b")
echo "$sums_a"

if [ "$sums_a" != "$sums_b" ]; then
  echo "reproducible: mismatch between build A and build B" >&2
  printf -- '--- A ---\n%s\n--- B ---\n%s\n' "$sums_a" "$sums_b" >&2
  exit 1
fi
echo "reproducible: build A and build B match byte for byte"
