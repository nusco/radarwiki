- **Blip:** [Semantic monitoring](https://www.thoughtworks.com/radar/techniques/semantic-monitoring)
- **Time:** ~35 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know what automated tests and monitoring are.

---

## Current state (late 2026)

Semantic monitoring runs a subset of your automated tests against production, continuously, and alerts when they fail, so you learn that a feature is broken, not just that a server is slow. The same idea became widely known as "synthetic monitoring", and it's now a standard feature of monitoring services like Datadog and Grafana, which run scripted user journeys from many locations. In microservice systems, it's one of the few ways to check that the services still work together. The main costs are the ones the blip hinted at: tests must be safe to run against real systems, and their fake orders or users must not pollute real data.

## Level 1 — Tests that keep running in production (~35 min)

How to turn tests into monitors.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/semantic-monitoring) (~1 min) — the May 2013 version.
- [ ] **~15 min** · Read: [Synthetic Monitoring](https://martinfowler.com/bliki/SyntheticMonitoring.html) (Flávia Falé and Serge Gebhardt, martinfowler.com, Jan 2017, ~4 min) — how Thoughtworkers ran tests in production for an online car marketplace with close to a hundred services, and the practical problems they solved, such as cleaning up test data.
- [ ] **~15 min** · **Do:** Pick the most important user journey in a system you know, such as signing up or paying. Sketch a synthetic test for it: what it does, how often it runs, and how it avoids leaving fake data behind. Done when you know who would be alerted when it fails, and what they'd do.

## Wrap-up

This plan covers it. Testing how services work together before release is in [[Consumer-driven contract testing]].

## Review the blip

- [ ] **~5 min** · Re-read [Semantic monitoring](https://www.thoughtworks.com/radar/techniques/semantic-monitoring) now that you know the topic.

## Related blips

- **[[Microservices]]**: the blip says that runtime checks of service interactions matter more with microservices.
- **[[Consumer-driven contract testing]]**: the blip suggests validating consumer-driven contracts as part of monitoring.
- **[[Health check pages]]**: a simpler kind of production check, which tells you whether an instance is up, not whether features work.
