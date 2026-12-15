- **Blip:** [GoFr](https://www.thoughtworks.com/radar/languages-and-frameworks/gofr)
- **Time:** ~55 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you can write basic Go, and that you've built a microservice in some language. The exercise needs Go and Docker.

---

## Current state (late 2026)

GoFr is an open-source, opinionated framework for building microservices in Go. Go's culture usually favors the standard library plus small libraries, but GoFr bundles what most services need: routing, configuration, structured logging, metrics and tracing with OpenTelemetry, health checks, database access and migrations, pub/sub with brokers like Kafka and NATS, cron jobs, and Swagger docs. It started in 2023, and it's grown fast, with frequent releases. It's an alternative to assembling a service from a router like Gin or Echo plus a dozen libraries.

## Level 1 — What it is (~10 min)

Know what GoFr gives you out of the box.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/gofr) (~1 min) — the microservice concerns GoFr takes care of.
- [ ] **~5 min** · Skim: [GoFr Documentation](https://gofr.dev/docs) (GoFr docs) — the list of features and the guides.

## Level 2 — Build a service (~45 min)

Build a small service, and see what you get without writing it.

- [ ] **~45 min** · **Do:** Follow [Quick Start](https://gofr.dev/docs/quick-start/introduction) (GoFr docs) to create a REST service, then add a database connection and a migration from the next guides. Run it, call it, and look at what you didn't write: the structured logs, the metrics endpoint, the health check and the traces. Done when you can list which parts of your usual Go service setup GoFr replaced, and which choices it made for you.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [GoFr](https://www.thoughtworks.com/radar/languages-and-frameworks/gofr) now that you know the topic.

## Related blips

- **[[Go language]]**: the language GoFr is a microservice framework for.
