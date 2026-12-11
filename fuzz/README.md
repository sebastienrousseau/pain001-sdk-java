<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Fuzzing (`fuzz/`)

`pain001-sdk-java` treats every HTTP response from a server or proxy as
untrusted bytes:

1. **ClusterFuzzLite / Jazzer standalone harness**
   (`fuzz/com/pain001/sdk/ResponseDecodingFuzzer.java`): implements
   `fuzzerTestOneInput(byte[] data)` for ClusterFuzzLite
   (`.clusterfuzzlite/`, `.github/workflows/cflite-pr.yml`) and a
   zero-dependency `main(String[] args)` corpus replay entry point run
   by `make fuzz-replay` (part of `make check`) over every seed in
   `fuzz/corpus/`.
2. **JUnit + Jazzer targets** (`src/fuzz/java/com/pain001/sdk/`):
   `ResponseDecodingFuzzTest` and `ClientResponseFuzzTest` replay their
   seed corpora under `src/fuzz/resources/` during `./mvnw verify` and
   fuzz for 60 seconds per target in `.github/workflows/fuzz.yml`.
