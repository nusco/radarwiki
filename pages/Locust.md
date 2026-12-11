- **Blip:** [Locust](https://www.thoughtworks.com/radar/tools/locust)
- **Time:** ~45 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know some Python. It builds on [[Performance testing as a first-class citizen]].

---

## Current state (late 2026)

Locust (2011) lets you write load tests as plain Python code: each simulated user is a class with tasks, such as "browse the catalog" or "check out", and Locust runs thousands of them, spread across many machines, with a web dashboard to watch the results. In 2012, the main open-source alternative was JMeter, configured through a GUI and XML files, so tests as code were a real step forward. Locust is still actively maintained and widely used. Its main competitors today are k6, which uses JavaScript, and Gatling, and all three share Locust's idea that load tests are code, versioned and reviewed like any other code.

## Level 1 — Load tests as code (~45 min)

Write a load test and watch it run.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/locust) (~1 min) — the May 2013 version. Note what it says about simulating users instead of generating hits.
- [ ] **~40 min** · **Do:** Follow [Your first test](https://docs.locust.io/en/stable/quickstart.html) (Locust docs, ~3 min) and write a locustfile for a web application you can run locally, with two tasks that a real user would do. Run it from the web UI, and raise the number of users until response times start to climb. Done when you can say at roughly how many users your application starts to slow down.

## Wrap-up

This plan covers it. Running load tests from hosted services is in [[SaaS performance testing tools]].

## Review the blip

- [ ] **~5 min** · Re-read [Locust](https://www.thoughtworks.com/radar/tools/locust) now that you know the topic.

## Related blips

- **[[Performance testing as a first-class citizen]]**: the technique that the blip calls "in-line automated performance testing".
- **[[SaaS performance testing tools]]**: a blip from the same edition on running load tests as a service.
- **[[k6]]**: a later load testing tool built on the same idea of tests as code.
