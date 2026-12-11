<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migrating to `pain001-sdk-java`

This guide covers moving to `pain001-sdk-java` from raw
`java.net.http.HttpClient` calls or from an OpenAPI Generator Java
client, and notes compatibility across `0.0.x` releases.

## From raw `java.net.http.HttpClient`

Hand-rolled HTTP code has to assemble JSON payloads, encode path
segments, distinguish HTTP 422 generation refusals from transport or
schema errors, and avoid logging payment bodies on failure.

Before (raw `HttpClient`):

```java
HttpClient http = HttpClient.newHttpClient();
String payload = "{\"content\":...,\"filename\":\"payments.csv\",\"message_type\":\"pain.001.001.09\"}";
HttpRequest req = HttpRequest.newBuilder(URI.create("http://127.0.0.1:8000/api/v1/ui/generate"))
    .header("Content-Type", "application/json")
    .header("Authorization", "Bearer " + apiKey)
    .POST(HttpRequest.BodyPublishers.ofString(payload))
    .build();
HttpResponse<String> resp = http.send(req, HttpResponse.BodyHandlers.ofString());
```

After (`pain001-sdk-java`):

```java
Pain001Client client = Pain001Client.builder()
    .baseUrl("http://127.0.0.1:8000")
    .apiKey(apiKey)
    .timeout(Duration.ofSeconds(30))
    .build();

try {
  GenerateResponse result = client.generate(csv, "payments.csv", MessageType.PAIN_001_001_09);
  String xml = result.xml();
} catch (GenerationRefusedException refused) {
  refused.response().validationErrors().forEach(
      err -> System.err.println(err.field() + ": " + err.message()));
}
```

Key differences:

- Redirects are disabled (`HttpClient.Redirect.NEVER`) so bearer tokens
  cannot leak to another host.
- HTTP 422 generation refusals raise `GenerationRefusedException` with
  decoded `RowError` and scheme violation lists, while other non-2xx
  responses raise `Pain001ApiException` whose message never echoes
  request or response bodies.
- Opt-in `RetryPolicy` retries `GET` calls (`health`, `faces`, raw `GET`)
  and never resends `POST` payment payloads.

## From an OpenAPI Generator Java client

Clients generated from `conformance/openapi.json` compile against the
schema, but they bring a wider runtime dependency tree (OkHttp, Gson or
Jackson wrappers, Apache Commons, annotation libraries), expose nullable
mutable POJOs instead of immutable Java 17 records, and treat HTTP 422
generation refusals as untyped exception bodies.

| Concern | Generated OpenAPI client | `pain001-sdk-java` |
| :--- | :--- | :--- |
| Runtime dependencies | Multiple HTTP and model libraries | Jackson databind only (`java.net.http.HttpClient`) |
| Response types | Mutable bean classes | Immutable Java 17 `record` types |
| Refused generation (HTTP 422) | Raw string body on `ApiException` | `GenerationRefusedException.response()` with typed `RowError` items |
| Live conformance kit | Not run against `conformance/cases.json` | Every case in `conformance/cases.json` verified in CI |
| Arbitrary endpoint fallback | Requires regenerating client | `client.request(method, path, body)` |

To migrate:

1. Replace the generated client dependency in `pom.xml` or
   `build.gradle.kts` with `com.pain001:pain001-sdk:0.0.97`.
2. Replace `ApiClient` configuration with `Pain001Client.builder()`.
3. Replace generated API method calls with `health()`, `validate(...)`,
   `generate(...)`, `check(...)`, `faces()`, `projectFace(...)`, or
   `request(...)`.
4. Catch `GenerationRefusedException` before `Pain001ApiException`.

## Upgrading between `0.0.x` releases

`pain001-sdk-java` versions move in `0.0.1` steps in lockstep with the
`pain001` suite. CI runs both a `javap` public signature check against
the previous git tag (`scripts/api-check.sh`) and `japicmp` against the
latest Maven Central release. No breaking change has been made to
`com.pain001.sdk` between `0.0.88` and `0.0.97`.
