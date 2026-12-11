# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite build image for JVM / Jazzer (AGENTS.md section 6.1),
# pinned by SHA-256 digest for OpenSSF Scorecard Pinned-Dependencies.
FROM gcr.io/oss-fuzz-base/base-builder-jvm:v1@sha256:81dacd79715e0ca963dbb57e387ee416635425ca7c8618f563cbed39a4a417ec

COPY . $SRC/pain001-sdk-java
WORKDIR $SRC/pain001-sdk-java
COPY .clusterfuzzlite/build.sh $SRC/build.sh
