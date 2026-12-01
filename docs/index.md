---
title: "Java and Spring Boot libraries"
description: "Build JSON:API 1.1 APIs with Java 21+, Jackson 3 and Spring Boot. Explore the Core library, Spring MVC integration and runnable examples."
hide:
  - navigation
  - toc
---

# JSON:API for Java

Read and write [JSON:API 1.1](https://jsonapi.org/format/1.1/) documents with Java 21+ and Jackson 3, or build JSON:API endpoints with Spring MVC and Spring Boot.

The libraries handle document mapping and validation while your application owns persistence, authorization and business logic.

<div class="grid cards" markdown>

-   **Core library**

    ---

    Framework-neutral DTO mapping, document validation, presence-aware PATCH and query parameter parsing.

    [Get started](core/{core}/getting-started.md){ .md-button .md-button--primary }

    **Latest:** [{core}](core/{core}/index.md) · [Browse versions](core/index.md) · [GitHub](https://github.com/kazforge/jsonapi-java)

-   **Spring integration**

    ---

    JSON:API endpoints with Spring WebMVC 7, a Spring Boot 4 starter, media negotiation and request binding.

    [Get started](spring/{spring}/getting-started.md){ .md-button .md-button--primary }

    **Latest:** [{spring}](spring/{spring}/index.md) · [Browse versions](spring/index.md) · [GitHub](https://github.com/kazforge/jsonapi-java-spring)

</div>

## Reference application

Explore a runnable [Spring Boot reference application](https://github.com/kazforge/jsonapi-java-demo/tree/main/examples/spring-boot) backed by PostgreSQL, with example requests for resources, relationships, queries and PATCH.

The [example repository](https://github.com/kazforge/jsonapi-java-demo) also includes standalone Spring WebMVC and Core / Jackson 3 examples.

Both libraries are open source under Apache 2.0 and available on [Maven Central](https://central.sonatype.com/namespace/com.kazforge).
