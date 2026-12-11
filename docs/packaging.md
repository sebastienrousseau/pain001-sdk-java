<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Packaging

For integrators and distribution maintainers repackaging the SDK.

## Registry

The SDK is published to Maven Central as `com.pain001:pain001-sdk`. The
`com.pain001` namespace is verified on the Central Portal. Each release
uploads the jar, a `-sources` jar, a `-javadoc` jar and the POM, each
with a detached GPG signature (`.asc`); Maven Central adds the MD5 and
SHA-1 files.

```xml
<dependency>
  <groupId>com.pain001</groupId>
  <artifactId>pain001-sdk</artifactId>
  <version>0.0.98</version>
</dependency>
```

Gradle: `implementation("com.pain001:pain001-sdk:0.0.98")`.

The release workflow (`.github/workflows/release.yml`) builds these
from the signed tag `v0.0.98`, attaches them to the GitHub release with
a CycloneDX SBOM (`pain001-sdk-0.0.98.cdx.json`), `SHA256SUMS` and a
SLSA build provenance attestation, then publishes to Maven Central.

## Verifying a download

```sh
sha256sum -c SHA256SUMS                       # from the GitHub release
gh attestation verify pain001-sdk-0.0.98.jar --repo sebastienrousseau/pain001-sdk-java
gpg --import MAVEN-SIGNING-KEY.asc            # or fetch it from keyserver.ubuntu.com
gpg --verify pain001-sdk-0.0.98.jar.asc pain001-sdk-0.0.98.jar
```

The Maven artifacts are signed by the RSA-4096 release key
`B3F5 CCDB 5A9C 2D04 EC95  2C03 5BA4 F8F9 F0F2 F59C`
(Sebastien Rousseau, pain001-sdk release signing), committed as
`MAVEN-SIGNING-KEY.asc` and published to `keyserver.ubuntu.com` and
`keys.openpgp.org`. It expires on 2028-11-13 and will be extended or
replaced, in a signed commit, before then.

The release tag is SSH-signed; `KEYS.asc` lists the signing keys and how
to verify a tag with `git verify-tag`.

## Reproducible builds

Release JARs fix `project.build.outputTimestamp` (honouring
`SOURCE_DATE_EPOCH` when set), and `make reproducible`
(`scripts/reproducible.sh`) builds the release JARs and CycloneDX SBOM
twice in separate directories and checks that every SHA-256 hash matches
byte for byte. CI runs `make reproducible` on every push and pull
request.

## Unix staging contract (`GNUmakefile` and `pkg/`)

For system packagers staging the library into a filesystem root,
`GNUmakefile` provides `install` and `uninstall` targets honouring
`PREFIX` (default `/usr/local`) and `DESTDIR`:

```sh
make DESTDIR=/tmp/stage PREFIX=/usr/local install
make DESTDIR=/tmp/stage PREFIX=/usr/local uninstall
```

See [`pkg/README.md`](../pkg/README.md) for the staged file layout.

## Licence

Apache-2.0 OR MIT, at the user's option (`LICENSE-APACHE`,
`LICENSE-MIT`). Every file carries an SPDX identifier, checked by REUSE
in CI. The one runtime dependency, Jackson databind, is Apache-2.0.

## Toolchain and dependencies

- Builds and runs on Java 17 or newer ([toolchain policy](POLICIES.md)).
- One runtime dependency, `com.fasterxml.jackson.core:jackson-databind`,
  pinned to an exact version in `pom.xml`.
- Every artifact Maven resolves is checked against `.mvn/checksums/`.
  An offline build works from a local repository filled by one online
  `./mvnw -B verify`; `-o` then builds without the network.

## Distribution packages, containers and native binaries

Not applicable:

- **Native `musl` / static binaries**: this project produces a
  platform-independent JVM bytecode JAR, not an ahead-of-time native
  executable.
- **Container images**: `pain001-sdk-java` is an in-process client
  library, not a standalone daemon; run the `pain001` server container
  when you need a containerised service.
- **Repology and OS distribution packages**: Java libraries are consumed
  from Maven Central rather than packaged per Linux distribution (deb,
  rpm, Homebrew, Nix), so Repology does not track `pain001-sdk-java`.
- **Shell completions and manpage**: there is no CLI binary, so shell
  completions and manpage generation do not apply.
