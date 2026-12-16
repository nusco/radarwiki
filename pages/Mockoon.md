- **Blip:** [Mockoon](https://www.thoughtworks.com/radar/tools/mockoon)
- **Time:** ~45 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've built or tested code that calls an HTTP API.

---

## Current state (late 2026)

Mockoon is an open-source tool for creating mock APIs: you define routes and responses in a desktop app, with templating for dynamic data, and serve them locally, so you can develop and test against an API that doesn't exist yet, or that you can't call freely. It can import OpenAPI specs, run headless in CI through its CLI or Docker image, and act as a proxy that fakes only some routes and forwards the rest to the real server. Its makers also sell a cloud version for teams. It competes with WireMock, the long-standing standard for HTTP mocking, which is more code-oriented, while Mockoon is quicker to start with thanks to its UI. The blip's caution is about the proxy mode: partial mocks can make it unclear what's real and what isn't.

## Level 1 — What it is (~10 min)

Know what Mockoon offers, and the risk of partial mocks.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/mockoon) (~1 min) — dynamic responses, OpenAPI compatibility, and the warning about partial mocks.
- [ ] **~5 min** · Read: [Partial API mocking with proxy mode](https://mockoon.com/docs/latest/server-configuration/proxy-mode/) (Mockoon docs, ~2 min) — how a mock can fake some routes and forward the others.

## Level 2 — Mock an API (~30 min)

Build a mock of an API your code depends on.

- [ ] **~30 min** · **Do:** Follow [Create your first mock API with Mockoon](https://mockoon.com/tutorials/getting-started/) (Mockoon docs), then mock two endpoints of an API that a project of yours calls, or import its OpenAPI spec. Make one response dynamic with templating, and add a route that returns an error. Point your code at the mock and run it. Done when your code works against the mock, and you've seen how it handles the error.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Mockoon](https://www.thoughtworks.com/radar/tools/mockoon) now that you know the topic.

## Related blips

- **[[WireMock]]**: the long-standing tool for mocking HTTP APIs, more code-oriented than Mockoon.
