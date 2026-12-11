#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
set -euo pipefail

./mvnw -B -q -DskipTests package dependency:copy-dependencies \
  -DincludeScope=runtime -DoutputDirectory="$OUT/deps"
cp target/pain001-sdk-*.jar "$OUT/pain001-sdk.jar"

RUNTIME_CP="$OUT/pain001-sdk.jar:$(printf '%s:' "$OUT"/deps/*.jar)"
javac --release 17 -cp "${RUNTIME_CP}${JAZZER_API_PATH}" \
  -d "$OUT/fuzz-classes" fuzz/com/pain001/sdk/ResponseDecodingFuzzer.java
jar --create --file "$OUT/pain001-sdk-fuzzer.jar" -C "$OUT/fuzz-classes" .
rm -rf "$OUT/fuzz-classes"

zip -qr "$OUT/ResponseDecodingFuzzer_seed_corpus.zip" fuzz/corpus

cat > "$OUT/ResponseDecodingFuzzer" << 'EOF'
#!/usr/bin/env bash
this_dir="$(cd "$(dirname "$0")" && pwd)"
LD_LIBRARY_PATH="${JVM_LD_LIBRARY_PATH:-}:." \
  "$this_dir/jazzer_driver" \
  --agent_path="$this_dir/jazzer_agent_deploy.jar" \
  --cp="$this_dir/pain001-sdk-fuzzer.jar:$this_dir/pain001-sdk.jar:$this_dir/deps/*" \
  --target_class=com.pain001.sdk.ResponseDecodingFuzzer \
  --jvm_args="-Xmx1024m" \
  "$@"
EOF
chmod +x "$OUT/ResponseDecodingFuzzer"
