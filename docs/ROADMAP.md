<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Roadmap

The SDK follows the pain001 suite: each suite release is a release of
this client, at the same version. What comes next is driven by what the
server adds and what the conformance kit pins.

## 0.0.98 (released 2026-12-11)

- In lockstep with pain001 0.0.98; CI validates against the published pain001 0.0.97 server, and the README upgrades to full portfolio template parity.

## 0.0.97 (released 2026-12-11)

- In lockstep with pain001 0.0.97; L3 compliance gates (reproducible builds, ClusterFuzzLite, complexity and dependency baselines, README and snippet CI, migration guide).

## 0.0.96 (released 2026-12-08)

- In lockstep with pain001 0.0.96; CI tests against that server.
- Suite Consistency runs the core's ecosystem check daily.

## 0.0.95 (released 2026-12-06)

- In lockstep with pain001 0.0.95; CI tests against that server.

## 0.0.94 (released 2026-12-05)

- In lockstep with pain001 0.0.94; CI tests against that server.

## 0.0.93 (released 2026-12-04)

- In lockstep with pain001 0.0.93; CI tests against that server.
- `KEYS.asc` trusts the key that signed the v0.0.92 tag.

## 0.0.92 (released 2026-12-03)

- In lockstep with pain001 0.0.92; CI tests against that server.
- CodeQL runs with `github/codeql-action` 4.39.5.

## 0.0.91 (released 2026-11-25)

- In lockstep with pain001 0.0.91; CI tests against that server.
- The manual builds with mkdocs-material 9.8.2 (GHSA-wxw8-4jgj-q85j).

## 0.0.90 (released 2026-11-16)

- In lockstep with pain001 0.0.90; CI tests against that server, which
  no longer answers its first parallel requests with HTTP 500.

## 0.0.89 (released 2026-11-16)

- In lockstep with pain001 0.0.89; CI tests against that server.
- `make api-check` compares every pull request with the release on
  Maven Central again.
- The release notes' Checksums block lists `SHA256SUMS` itself.

## 0.0.88

- First publication to Maven Central as `com.pain001:pain001-sdk`,
  signed, with a CycloneDX SBOM, SHA256SUMS and build provenance.
- Opt-in `RetryPolicy` for `GET` calls; `NoDocumentException` for a 2xx
  `generate` without XML; a `User-Agent` naming the SDK version.
- 100 % line and branch coverage enforced, JMH benchmarks for every
  method, one example per method, a rendered manual.

## Next

- **Typed async jobs.** `/api/v1/generate/async`, `/api/v1/status/{id}`
  and `/api/v1/download/{id}` are reachable only through `request`. They
  become typed methods once the kit has cases for them.
- **Java floor.** The floor stays at Java 17 while it is a supported LTS
  for the major distributions; a raise is announced one release ahead in
  the changelog ([policy](POLICIES.md)).

## Not planned

- Payment logic in Java (schemas, rulebooks, XML generation): that is
  the server's job ([ADR 0001](adr/0001-thin-client-over-the-server.md)).
- Retrying `POST` calls automatically ([ADR 0004](adr/0004-opt-in-retries.md)).
