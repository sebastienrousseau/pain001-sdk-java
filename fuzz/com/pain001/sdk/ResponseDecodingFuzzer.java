// SPDX-License-Identifier: Apache-2.0 OR MIT
package com.pain001.sdk;

import com.fasterxml.jackson.databind.JsonNode;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.DirectoryStream;
import java.nio.file.Files;
import java.nio.file.Path;

/**
 * Standalone Jazzer / ClusterFuzzLite harness and corpus replay runner for untrusted server
 * response decoding.
 */
public final class ResponseDecodingFuzzer {

  private ResponseDecodingFuzzer() {}

  /**
   * Entry point invoked by Jazzer and ClusterFuzzLite for each mutated input.
   *
   * @param data arbitrary response bytes
   */
  public static void fuzzerTestOneInput(byte[] data) {
    String text = new String(data, StandardCharsets.UTF_8);
    JsonNode body = Json.parseLenient(text);
    requireNonNull(body, "parseLenient returned null");
    checkFallbackContract(text, body);
    decodeAll(body);
    for (JsonNode child : Json.elements(body)) {
      decodeAll(child);
    }
  }

  /**
   * Replays every file in each corpus directory passed on the command line.
   *
   * @param args one or more corpus directory paths
   * @throws IOException if reading a seed file fails
   */
  public static void main(String[] args) throws IOException {
    if (args.length == 0) {
      throw new IllegalArgumentException("usage: ResponseDecodingFuzzer <corpus-dir>...");
    }
    int count = 0;
    for (String dir : args) {
      try (DirectoryStream<Path> stream = Files.newDirectoryStream(Path.of(dir))) {
        for (Path entry : stream) {
          if (Files.isRegularFile(entry)) {
            fuzzerTestOneInput(Files.readAllBytes(entry));
            count++;
          }
        }
      }
    }
    if (count == 0) {
      throw new IllegalStateException("fuzz corpus contained zero files");
    }
    System.out.println("fuzz-replay: replayed " + count + " corpus inputs cleanly");
  }

  private static void checkFallbackContract(String text, JsonNode body) {
    if (text.isBlank() && !body.isNull()) {
      throw new AssertionError("blank body must decode to JSON null");
    }
    if (!text.isBlank() && body.isTextual() && !text.strip().startsWith("\"")) {
      if (!text.equals(body.asText())) {
        throw new AssertionError("non-JSON body must be preserved verbatim");
      }
    }
  }

  private static void decodeAll(JsonNode node) {
    GenerateResponse generate = GenerateResponse.from(node);
    requireNonNull(generate.validationErrors(), "generate.validationErrors");
    requireNonNull(generate.schemeViolations(), "generate.schemeViolations");
    ValidationResponse validation = ValidationResponse.from(node);
    requireNonNull(validation.errors(), "validation.errors");
    requireNonNull(validation.schemeViolations(), "validation.schemeViolations");
    CheckResponse check = CheckResponse.from(node);
    requireNonNull(check.rungs(), "check.rungs");
    requireNonNull(check.findings(), "check.findings");
    FaceResponse face = FaceResponse.from(node);
    requireNonNull(face.payload(), "face.payload");
    requireNonNull(face.lossReport().mappedPaths(), "face.lossReport.mappedPaths");
    requireNonNull(face.lossReport().unmappedPaths(), "face.lossReport.unmappedPaths");
    requireNonNull(FaceInfo.from(node).bindings(), "faceInfo.bindings");
    requireNonNull(HealthResponse.from(node), "health");
    requireNonNull(RowError.from(node).value(), "rowError.value");
    requireNonNull(CheckFinding.from(node), "checkFinding");
  }

  private static void requireNonNull(Object value, String label) {
    if (value == null) {
      throw new AssertionError("unexpected null: " + label);
    }
  }
}
