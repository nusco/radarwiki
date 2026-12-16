- **Blip:** [Testcontainers](https://www.thoughtworks.com/radar/languages-and-frameworks/testcontainers)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** November 2019, March 2022 and October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you write integration tests, and that you know Docker. The exercise needs Docker.

---

## Current state (late 2026)

Testcontainers is a library, available for Java, Go, .NET, Node.js, Python and other languages, that starts real dependencies in throwaway Docker containers from your test code: a real PostgreSQL, Kafka or Redis for each test run, instead of in-memory fakes or a shared test environment. Tests become more faithful and still self-contained, so they run the same on a laptop and in CI. It started in the Java world in 2015 and became the default way to write integration tests in many ecosystems. AtomicJar, the company behind it, was acquired by Docker in December 2023, which also offers Testcontainers Cloud for running the containers remotely, and the free desktop app that the blip mentions.

## Level 1 — What it is (~20 min)

Know what Testcontainers replaces, and how it works.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/testcontainers) (~2 min) — a sensible default for reliable test environments, with real dependencies in containers.
- [ ] **~15 min** · Read: [Getting Started](https://testcontainers.com/getting-started/) (Testcontainers docs, ~5 min) — the problem with mocks and shared environments, and how a test starts and cleans up its own containers.

## Level 2 — Test against a real database (~50 min)

Write an integration test that runs against a real database in a container.

- [ ] **~50 min** · **Do:** Pick a guide for your language from [Getting Started Guides](https://testcontainers.com/guides/) (Testcontainers docs), such as testing a repository against PostgreSQL. Then apply it to a project of yours: replace an in-memory database or a mock in one integration test with a real one in a container. Run the test twice, and from a clean machine or CI if you can. Done when the test passes reliably, and you can say how long the container adds to the test run.

## Wrap-up

This plan covers it. Why shared test environments are worth avoiding is covered in [[Enterprise-wide integration test environments]].

## Review the blip

- [ ] **~5 min** · Re-read [Testcontainers](https://www.thoughtworks.com/radar/languages-and-frameworks/testcontainers) now that you know the topic.

## Related blips

- **[[Out-of-container functional testing]]**: an earlier approach to testing against real dependencies.
- **[[Docker]]**: the container platform that Testcontainers runs dependencies on.
