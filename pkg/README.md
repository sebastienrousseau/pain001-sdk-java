<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Distribution Packaging (`pkg/`)

`pain001-sdk-java` is a pure Java 17 library published to Maven Central
as `com.pain001:pain001-sdk`. Because it ships no command-line binary or
daemon, standalone OS binary formats (`deb`, `rpm`, Homebrew formulae,
Nix CLI derivations, `musl` static executables and container images) do
not apply; see [`docs/packaging.md`](../docs/packaging.md).

System packagers who bundle JVM libraries into `/usr/share/java` can
stage a deterministic filesystem tree from a signed tag using
[`GNUmakefile`](../GNUmakefile):

```sh
make DESTDIR=/tmp/stage PREFIX=/usr install
```

Staged paths under `$(DESTDIR)$(PREFIX)`:

- `share/java/pain001-sdk-<version>.jar` and `share/java/pain001-sdk.jar`
- `share/java/pain001-sdk-<version>.pom`
- `share/doc/pain001-sdk-java/{README.md,CHANGELOG.md,packaging.md}`
- `share/licenses/pain001-sdk-java/{LICENSE,LICENSE-APACHE,LICENSE-MIT}`

Reproducibility is verified on every CI run with `make reproducible`
(`scripts/reproducible.sh`).
