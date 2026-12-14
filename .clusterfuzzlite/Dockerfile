# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite build image for JVM / Jazzer (AGENTS.md section 6.1),
# pinned by SHA-256 digest for OpenSSF Scorecard Pinned-Dependencies.
FROM gcr.io/oss-fuzz-base/base-builder-jvm:v1@sha256:a98724acb6cbbccc808a7b41e9b6175d998d3431f6cd180324b274b3e601dca3

COPY . $SRC/pain001-sdk-java
WORKDIR $SRC/pain001-sdk-java
COPY .clusterfuzzlite/build.sh $SRC/build.sh
