<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to the pain001 suite's `0.0.x` versioning: each
release moves by `0.0.1`, in lockstep with the suite. The first release
is 0.0.88, the first published to Maven Central.

## [0.0.98] - 2026-12-11

Release 0.0.98 in lockstep with the pain001 suite.

### Highlights

- **In lockstep with pain001 0.0.98**: updates all SDK version carriers
  and `Pain001Client.VERSION` to `0.0.98` and moves CI conformance
  validation to the published `pain001[api]==0.0.97` server.
- **README and documentation alignment**: upgrades `README.md` and
  `scripts/check_docs.py` to project-scoped `cloudcdn.pro` logo and
  `demo-0.0.98.gif` assets, the full 14-component pain001 ecosystem
  inventory, live manual links, and copyright attribution.
- **Same API as 0.0.97**: only `Pain001Client.VERSION`, and with it the
  `User-Agent`, changed in the Java sources, verified by `javap` and
  `japicmp` against Maven Central.

### Changed

- CI's conformance server moves to `pain001[api]==0.0.97` in
  `ci/server-requirements.in` and hash-pinned `ci/server-requirements.txt`.
- `README.md` uses `https://cloudcdn.pro/pain001-sdk-java/v1/logos/pain001-sdk-java.svg`
  and `demo-0.0.98.gif` (re-rendered in `.github/demo.gif`), lists all 14
  pain001 ecosystem repositories, links the live manual on
  `sebastienrousseau.com`, and closes `## Security` and `## License`
  per the portfolio template.

## [0.0.97] - 2026-12-11

Release 0.0.97 in lockstep with the pain001 suite, raising repository
compliance and verification gates to L3 against `standards` v0.0.19.

### Highlights

- **In lockstep with pain001 0.0.97**: updates all SDK version carriers
  and `Pain001Client.VERSION` to `0.0.97` while validating against the
  latest published `pain001` `0.0.96` server in CI.
- **L3 verification and supply-chain gates**: adds reproducible release
  verification (`make reproducible`), ClusterFuzzLite pull-request
  fuzzing, `javap` tag-to-tag API signature checking, README and
  install-snippet compilation gates, and committed complexity and
  dependency baselines.
- **Fixed Maven Wrapper reliability in CI**: `./mvnw` now prefers `curl`
  with retry-all-errors backoff before falling back to `wget`, resolving
  transient Maven distribution fetch failures on Ubuntu 26.04 runners.

### Added

- `.compliance.yml` declaring Tier `L3` (`criticality: standard`),
  canonical `.github/pull_request_template.md`, `GNUmakefile` Unix
  `PREFIX`/`DESTDIR` staging contract, `pkg/README.md`, and
  `docs/MIGRATION.md`.
- Top-level `fuzz/` Jazzer harness and seed corpus replay
  (`make fuzz-replay`), `.clusterfuzzlite/` container build pinned by
  SHA-256 digest, and `.github/workflows/cflite-pr.yml` in
  `code-change` mode.
- `scripts/check_complexity.py` + `complexity-baseline.json` (10/15/30/
  60/500 ceilings including Halstead difficulty),
  `scripts/check_dependencies.py` + `dependency-baseline.json`,
  `scripts/check_docs.py` (README template, zero em dashes, CDN images,
  and built manual author link check), `scripts/readme_snippets.py`,
  `scripts/reproducible.sh`, `scripts/api-check.sh`, and a
  `.devcontainer/` `docker build` smoke job in CI.

### Changed

- `README.md` serves the demo GIF from `cloudcdn.pro`, adds the minimum
  toolchain policy matrix, links the suite implementation plan and
  migration guide, and states native binary, container, Repology,
  completions and manpage non-applicability.
- `mkdocs.yml` and `pom.xml` emit the literal `© 2026` author link on
  every built manual and Javadoc HTML page, checked by
  `scripts/check_docs.py --site site`.

### Fixed

- `./mvnw` prefers `curl --retry 5 --retry-all-errors` when fetching the
  SHA-256-verified Maven distribution zip, fixing `Docs` and `CI`
  failures on Ubuntu 26.04 runners when `wget` exited on transient
  upstream errors without retrying.

## [0.0.96] - 2026-12-08

Release 0.0.96 in lockstep with the pain001 suite. Nothing changed in
this SDK's sources beyond the version.

### Highlights

- **In lockstep with pain001 0.0.96**: CI runs the client against a
  live pain001 0.0.96 server, and the vendored conformance kit,
  unchanged since 0.0.90, matches core's kit byte for byte.
- **Suite Consistency**: a daily workflow runs the core's ecosystem
  check and fails when any family publication is missing or disagrees
  with the suite version.
- **Same API as 0.0.95**: only `Pain001Client.VERSION`, and with it the
  `User-Agent`, changed in the sources, so code written against 0.0.95
  builds unchanged.

### Added

- Suite Consistency (`.github/workflows/suite-consistency.yml`), the
  workflow every other pain001 family repository already carries. It
  runs the core's ecosystem check, pinned at `54a865e` (the pain001
  0.0.96 release), daily and on dispatch, and fails when a family
  publication (signed release, checksums, registry package, image or
  website) is missing or disagrees with the suite version. Rendered by
  pain001's `scripts/render_ecosystem_workflows.py`, not edited here.

### Changed

- `KEYS.asc` trusts the maintainer's second Secretive key on
  rousseau-mbp-m1 (SHA256:E8VFg7zU...), as pain001.com's
  `.github/allowed_signers` does. Without it, a tag signed with that
  key fails the release workflow's tag check ("No principal
  matched"), as pain001-sdk-go's v0.0.96 release did.
- Build plugins: build-helper-maven-plugin 3.9.0 (Dependabot #31) and
  japicmp-maven-plugin 0.28.0 (Dependabot #30), with their SHA-256
  sums re-recorded in `.mvn/checksums/` by `make lock`. The docs-lint
  workflow takes actions/setup-node 7.2.0 (Dependabot #32).
- CI's conformance server moves to pain001[api]==0.0.96; its lock also
  moves uvicorn 0.54.0 to 0.56.0, since core 0.0.96's `api` extra
  requires `uvicorn >= 0.55.0`.

## [0.0.95] - 2026-12-06

Release 0.0.95 in lockstep with the pain001 suite. Nothing changed in
this SDK beyond the version.

### Highlights

- **In lockstep with pain001 0.0.95**: CI runs the client against a
  live pain001 0.0.95 server, and the vendored conformance kit,
  unchanged since 0.0.90, matches core's kit byte for byte.
- **Same API as 0.0.94**: only `Pain001Client.VERSION`, and with it the
  `User-Agent`, changed in the sources, so code written against 0.0.94
  builds unchanged.

## [0.0.94] - 2026-12-05

Release 0.0.94 in lockstep with the pain001 suite. Nothing changed in
this SDK beyond the version.

### Highlights

- **In lockstep with pain001 0.0.94**: CI runs the client against a
  live pain001 0.0.94 server, and the vendored conformance kit,
  unchanged since 0.0.90, matches core's kit byte for byte.
- **Same API as 0.0.93**: only `Pain001Client.VERSION`, and with it the
  `User-Agent`, changed in the sources, so code written against 0.0.93
  builds unchanged.

## [0.0.93] - 2026-12-04

Release 0.0.93 in lockstep with the pain001 suite.

### Highlights

- **In lockstep with pain001 0.0.93**: CI runs the client against a
  live pain001 0.0.93 server, and the vendored conformance kit,
  unchanged since 0.0.90, matches core's kit byte for byte.
- **v0.0.92 tag verifiable**: `KEYS.asc` now trusts the key that
  signed the v0.0.92 tag, so `git verify-tag v0.0.92` succeeds against
  this release's key list.
- **Same API as 0.0.92**: only `Pain001Client.VERSION`, and with it the
  `User-Agent`, changed in the sources, so code written against 0.0.92
  builds unchanged.

### Changed

- `KEYS.asc` trusts a third maintainer signing key,
  `SHA256:YW6A305mrqvkDIkp1SY4E3K3kUlgnQx3vm3pSoYfu/0`
  (ECDSA P-256, held in Secretive on rousseau-mb-neo). It signed the
  v0.0.92 tag but was not in the key list at that commit, so
  `git verify-tag v0.0.92` fails against the `KEYS.asc` the tag points
  at and succeeds against this one.

## [0.0.92] - 2026-12-03

Release 0.0.92 in lockstep with the pain001 suite.

### Highlights

- **In lockstep with pain001 0.0.92**: CI runs the client against a
  live pain001 0.0.92 server, and the vendored conformance kit,
  unchanged since 0.0.90, matches core's kit byte for byte.
- **Code scanning on CodeQL action 4.39.5**: `github/codeql-action`
  moves to 4.39.5 (CodeQL bundle 2.27.6), pinned by commit SHA.
- **Same API as 0.0.91**: only `Pain001Client.VERSION`, and with it the
  `User-Agent`, changed in the sources, so code written against 0.0.91
  builds unchanged.

### Changed

- CI actions: `github/codeql-action` 4.39.5, pinned by commit SHA.

## [0.0.91] - 2026-11-25

In lockstep with pain001 0.0.91.

### Highlights

- **In lockstep with pain001 0.0.91**: CI runs the client against a
  live pain001 0.0.91 server, and the vendored conformance kit,
  unchanged since 0.0.90, matches core's kit byte for byte.
- **Manual built with mkdocs-material 9.8.2**: it fixes
  GHSA-wxw8-4jgj-q85j, a path traversal in the theme's privacy plugin,
  and Dependabot now watches the manual's inputs.

### Security

- The manual builds with mkdocs-material 9.8.2 (was 9.8.0), which fixes
  GHSA-wxw8-4jgj-q85j, a path traversal in its privacy plugin that
  affects 9.5.12 to 9.8.1; pymdown-extensions moves to 13.1.2.
  Dependabot now watches `docs/`, which it did not, so this was never
  offered.

### Changed

- `./mvnw` runs Maven 3.10.2 (was 3.10.1), SHA-256 checked as before.
- CI uses `actions/setup-java` 6.3.0 (was 6.2.0),
  `ossf/scorecard-action` 2.6.0 (was 2.5.0) and `github/codeql-action`
  4.39.4 (was 4.39.3), pinned by commit SHA.
- CI's conformance server is pain001 0.0.91 (was 0.0.90), pinned in
  `ci/server-requirements.in`.

## [0.0.90] - 2026-11-16

In lockstep with pain001 0.0.90.

### Highlights

- **In lockstep with pain001 0.0.90**: CI runs the client against a
  live pain001 0.0.90 server, and the vendored conformance kit matches
  core's kit byte for byte.
- **Tested against a server without the first-request race**: core
  0.0.90 fixes a race in `lazy_module` that made a freshly started
  `pain001 serve` answer its first parallel requests with HTTP 500.

### Changed

- CI tests against pain001 0.0.90 (`ci/server-requirements.in`),
  which fixes a race in core's `lazy_module` that made a freshly
  started `pain001 serve` answer its first parallel requests with
  HTTP 500. The vendored conformance kit is unchanged: core's
  `conformance/` is identical between 0.0.88 and 0.0.90.

## [0.0.89] - 2026-11-16

In lockstep with pain001 0.0.89.

### Highlights

- **In lockstep with pain001 0.0.89**: CI runs the client against a
  live pain001 0.0.89 server, and the vendored conformance kit matches
  core's 0.0.89 kit byte for byte.
- **API breakage check restored**: `make api-check` compares every pull
  request with the release on Maven Central again; it had failed since
  0.0.88 was published.
- **Every release asset in the checksums**: the release notes'
  Checksums block now lists `SHA256SUMS` itself, which 0.0.88's notes
  left out.

### Changed

- CI tests against pain001 0.0.89, the release this SDK ships with
  (`ci/server-requirements.in`). The vendored conformance kit is
  unchanged: core's 0.0.89 kit is byte-identical to 0.0.88's.
- `./mvnw` runs Maven 3.10.1 (was 3.10.0), SHA-256 checked as before.

### Fixed

- The release notes' Checksums block lists `SHA256SUMS` itself, as
  it is an attached asset; the 0.0.88 notes left it out, and the
  family's ecosystem audit requires every asset to be listed.
- `make api-check` compares against the release on Maven Central
  again. japicmp also resolves the SDK's own jar for its classpath, and
  that jar, built in the same run, has no entry in `.mvn/checksums`, so
  the trusted-checksum check refused it and the job failed on every pull
  request once 0.0.88 was published. japicmp now skips that lookup
  (`ignoreMissingNewVersion`); it still reads both jars from their files
  and still fails on a breaking change.

## [0.0.88] - 2026-11-14

### Highlights

- **On Maven Central**: the first release, `com.pain001:pain001-sdk`
  0.0.88, signed, with a CycloneDX SBOM, `SHA256SUMS` and build
  provenance.
- **Opt-in retries**: `RetryPolicy` retries `GET` calls on connection
  failures, 429 and 503, honouring `Retry-After`; `POST` is never
  retried.
- **A returned `generate` always has the XML**: a 2xx without it now
  raises `NoDocumentException` instead of passing silently.
- **Proven, measured and documented**: 100 % line and branch coverage
  enforced, a runnable example and JMH benchmarks for every method, and
  a user manual with the Javadoc.

### Changed

- CI tests against pain001 0.0.88, the release this SDK ships with
  (`ci/server-requirements.in`).
- The Maven release-signing public key is committed as
  `MAVEN-SIGNING-KEY.asc` and documented in `docs/packaging.md`;
  `KEYS.asc` stays the SSH allowed-signers list for commits and tags.
- The version is 0.0.88 everywhere (`pom.xml`, now a release version,
  `CITATION.cff`, `SECURITY.md`, `SUPPORT.md`, the install snippets);
  `scripts/verify-release-versions` fails CI on any mismatch.
- The fuzz tests and their seeds moved from `src/test/` to `src/fuzz/`
  (added as test roots, so Maven runs them as before). OpenSSF
  Scorecard's Fuzzing check skips every path under `src/test/`, so it
  scored 0 although the Jazzer tests ran on every build.
- The CI conformance job runs `make regression`: the full gate, every
  kit case (none skipped), every example and the benchmark smoke run
  against a server on a free loopback port. Every workflow has a
  concurrency group.

- Tests run on JUnit 6.1.3 (was 5.14.4); it needs Java 17, the
  build's existing floor, and no test source changed. Jackson moves
  to 2.23.0 (was 2.22.4). `.mvn/checksums` re-recorded with
  `make lock`.

### Added

- `User-Agent: pain001-sdk-java/<version>` on every request, and the
  public constant `Pain001Client.VERSION`.
- JMH benchmarks (profile `bench`, `src/bench/`): request building and
  response decoding for every typed method, and a loopback round trip
  for every method; `make bench`, and a smoke run in CI.
  `docs/BENCHMARKS.md` has the method, environment and results.
- JaCoCo coverage gate at 100 % line and branch in `mvn verify`.
- The release pipeline (`.github/workflows/release.yml`): on tag
  `v0.0.N` it verifies the tag and versions, builds reproducible jars,
  sources and Javadoc jars, a CycloneDX SBOM and `SHA256SUMS`, attests
  provenance, publishes to Maven Central through the Central Portal
  plugin with GPG signatures, and writes the GitHub release; a
  `workflow_dispatch` dry run publishes nothing. `make release-dry-run`
  builds the same bundle locally.
- An API breakage check (japicmp, `make api-check`) against the last
  release on Maven Central, a no-op until the first one.
- A user manual (MkDocs Material, `make manual`) with the Javadoc
  (doclint all, warnings fail) under `/api/`, deployed to GitHub Pages
  from `main`; `docs/ARCHITECTURE.md`, `docs/COMPARISON.md`,
  `docs/BENCHMARKS.md`, `docs/ROADMAP.md`, `docs/packaging.md`, four
  ADRs, `DEVELOPMENT.md`, `GOVERNANCE.md` and `SUPPORT.md`.
- `make regression` (`scripts/regression.sh`): installs the pinned
  server when `PAIN001_SERVER` is unset, runs everything CI runs
  against it, and always stops it.
- REUSE compliance (`REUSE.toml`, `LICENSES/`), codespell and an
  offline lychee link check in the docs-lint workflow;
  `.editorconfig`, `.pre-commit-config.yaml` and a devcontainer.
- One runnable example per part of the API in `examples/`: `Health`,
  `Validate`, `Check`, `Faces`, `ProjectFace`, `RawRequest`,
  `ErrorHandling`, `Timeouts` and `ApiKey`, beside
  `GenerateCreditTransfer`. `make examples` runs them all against
  `PAIN001_BASE_URL`, and the CI conformance job does so on every push.
- `RetryPolicy`, an opt-in retry policy set with
  `Pain001Client.Builder.retryPolicy`. It retries `GET` calls only
  (`health`, `faces`, and `request` with `GET`) after a connection
  failure, a timeout, or HTTP 429 or 503, up to `maxAttempts` (default
  3), with exponential backoff and jitter (200 ms initial, 5 s maximum
  by default). A `Retry-After` header is honoured exactly, and when it
  asks for longer than `maxBackoff` the answer is returned rather than
  retried early. `POST` is never retried. Without a policy the client
  sends every request once, as before.
- A README demo, `.github/demo.gif`, rendered by `make demo` from
  `.github/demo.tape`: the example program against `pain001 serve` on
  loopback. `make demo` takes the server from `PAIN001_SERVER` or
  `PATH` (see `CONTRIBUTING.md`).
- `examples/GenerateCreditTransfer.java` now also calls `health` and
  `validate` before `generate`, printing one line per step.
- Fuzz tests with Jazzer 0.30.0 (`jazzer-junit`, test scope, running on
  JUnit 6.1.3): `ResponseDecodingFuzzTest` fuzzes the response-body
  parse and every record decoder, and `ClientResponseFuzzTest` fuzzes
  every typed call against a loopback server answering an arbitrary
  status and body, checking the documented exceptions, `detail` and
  message. Their seeds run in `make check`; `make fuzz` fuzzes, and a
  new `Fuzz` workflow fuzzes each target for 60 seconds on every pull
  request. `.mvn/checksums` re-recorded with `make lock`.
- `GenerationRefusedException`, a subclass of `Pain001ApiException`
  that `generate` raises when the server refuses the data (HTTP 422
  with `success: false`, from pain001 0.0.87). Its `response()` is the
  decoded `GenerateResponse`, so the caller gets the row errors and
  scheme violations; `detail()` is JSON null because that body has no
  `detail`. A 200 from `generate` now always carries the XML.
- Conformance kit 2 from pain001 0.0.87: 14 cases, adding
  `generate-refused-rows`, `generate-refused-scheme`,
  `validate-bad-lei` and `validate-chaps-purpose-required`, and the
  fixtures they read.

- `Pain001Client`, a typed client for the pain001 REST API built on
  `java.net.http.HttpClient`: `health`, `validate`, `generate`, `check`,
  `faces`, `projectFace`, and the raw `request` the conformance runner
  uses. Configured with a builder (base URL, optional API key sent as a
  bearer token, timeout). No retries, no logging of bodies.
- Response records (`HealthResponse`, `ValidationResponse`,
  `GenerateResponse`, `RowError`, `CheckResponse`, `CheckFinding`, `FaceInfo`,
  `FaceResponse`, `LossReport`, `ApiResponse`), `MessageType` constants
  for the 13 message types, and `Pain001ApiException` carrying the HTTP
  status and the parsed `detail`.
- `conformance/`, the SDK conformance kit vendored byte for byte from
  core, pinned by `conformance/SHA256SUMS`; a JUnit runner that executes
  every case through `request`, typed tests per method, and unit tests
  against a stub HTTP server.
- `examples/GenerateCreditTransfer.java`, which writes a pain.001.001.09
  file from the kit's credit-transfer fixture.
- CI on Java 17 and 21 with PMD complexity ceilings, a conformance job
  against `pain001 serve` 0.0.86 from hash-pinned requirements, DCO and
  Markdown lint, and the suite's community files.

### Fixed

- `generate` returned a `GenerateResponse` without the XML when a 2xx
  answer had `success` not true or no `xml`, which is what a server
  older than pain001 0.0.87 sends for a refused file; its Javadoc
  promised the XML. It now raises the new `NoDocumentException`, an
  `UncheckedIOException` (a broken reply, not a refusal), as the Go SDK
  returns `ErrNoDocument` and the C++ SDK throws `NoDocument`. A
  `ClientResponseFuzzTest` seed pins it.
