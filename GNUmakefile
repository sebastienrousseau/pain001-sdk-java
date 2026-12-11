# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Unix staging contract for pain001-sdk-java. GNU Make reads GNUmakefile
# first and includes Makefile for all developer tasks.
#
# This project is a JVM library JAR consumed from Maven Central; there is
# no CLI executable, so shell completions and manpage generation are
# documented no-ops. `install` and `uninstall` stage the built JAR, POM,
# documentation and licences under DESTDIR and PREFIX for distribution
# packagers.

include Makefile

PREFIX    ?= /usr/local
JAVADIR   ?= $(PREFIX)/share/java
DOCDIR    ?= $(PREFIX)/share/doc/pain001-sdk-java
LICDIR    ?= $(PREFIX)/share/licenses/pain001-sdk-java
INSTALL   ?= install
SDK_VER   := $(shell awk '/<artifactId>pain001-sdk<\/artifactId>/ {f=1; next} f && /<version>/ {gsub(/.*<version>|<\/version>.*/, ""); print; exit}' pom.xml)

.PHONY: all install uninstall completions manpage

all: package-jar ## Build the library JAR without running live server tests

package-jar:
	$(MVN) -B -q -DskipTests package

completions: ## Not applicable: library JAR with no CLI executable
	@echo "completions: not applicable (pain001-sdk-java is a Java library with no CLI binary)"

manpage: ## Not applicable: library JAR with no CLI executable
	@echo "manpage: not applicable (pain001-sdk-java is a Java library with no CLI binary)"

install: package-jar ## Stage JAR, POM, docs and licences under DESTDIR/PREFIX
	$(INSTALL) -d $(DESTDIR)$(JAVADIR) $(DESTDIR)$(DOCDIR) $(DESTDIR)$(LICDIR)
	$(INSTALL) -m 644 target/pain001-sdk-$(SDK_VER).jar $(DESTDIR)$(JAVADIR)/pain001-sdk-$(SDK_VER).jar
	ln -sf pain001-sdk-$(SDK_VER).jar $(DESTDIR)$(JAVADIR)/pain001-sdk.jar
	$(INSTALL) -m 644 pom.xml $(DESTDIR)$(JAVADIR)/pain001-sdk-$(SDK_VER).pom
	$(INSTALL) -m 644 README.md CHANGELOG.md docs/packaging.md $(DESTDIR)$(DOCDIR)/
	$(INSTALL) -m 644 LICENSE LICENSE-APACHE LICENSE-MIT $(DESTDIR)$(LICDIR)/

uninstall: ## Remove files staged by install under DESTDIR/PREFIX
	rm -f $(DESTDIR)$(JAVADIR)/pain001-sdk-$(SDK_VER).jar \
	  $(DESTDIR)$(JAVADIR)/pain001-sdk.jar \
	  $(DESTDIR)$(JAVADIR)/pain001-sdk-$(SDK_VER).pom \
	  $(DESTDIR)$(DOCDIR)/README.md \
	  $(DESTDIR)$(DOCDIR)/CHANGELOG.md \
	  $(DESTDIR)$(DOCDIR)/packaging.md \
	  $(DESTDIR)$(LICDIR)/LICENSE \
	  $(DESTDIR)$(LICDIR)/LICENSE-APACHE \
	  $(DESTDIR)$(LICDIR)/LICENSE-MIT
