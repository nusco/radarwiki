- **Blip:** [Automation of technical tests](https://www.thoughtworks.com/radar/techniques/automation-of-technical-tests)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2010 to January 2011 (three editions)
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-07
- **Status:** #undone

This plan assumes that you know what a deployment pipeline is. The exercise needs a terminal, and a way to install a command-line tool.

---

## Current state (late 2026)

"Technical tests" are the tests of how a system behaves, rather than what it does: performance, load, soak (running for hours under load), and failover. In 2010, teams usually ran them by hand, near the end of a project, in a dedicated environment, and found problems too late to fix them. The blip asked for them to be automated and run early and often. Tools caught up: open-source load testers like Gatling and k6 made tests scriptable code that runs in a pipeline, cloud services made production-like environments cheap to create, and chaos engineering, popularized by Netflix, automated failover testing, sometimes in production. Still, full load tests are slow and costly, so most teams run a small performance check on every build and the full suite less often.

## Level 1 — What it is (~5 min)

Tests of how a system behaves under stress, automated like any other test.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/automation-of-technical-tests) (~2 min) — read the January 2011 and April 2010 versions. Note the "dangerous fallacy" the 2011 version warns about.

## Level 2 — Performance tests in the pipeline (~1 hour)

Decide what to run on every build, and write a first automated load test.

- [ ] **~15 min** · Read: [Add performance testing to your Continuous Delivery pipeline](https://www.gocd.org/2016/06/08/add-performance-testing-to-your-continuous-delivery-pipeline/) (Ken Mugrage, GoCD blog, Jun 2016, ~5 min) — a Thoughtworker on the kinds of performance tests, such as load, spike and soak tests, and how to fit them into a pipeline.
- [ ] **~45 min** · **Do:** Install k6, and follow [Write your first test](https://grafana.com/docs/k6/latest/get-started/write-your-first-test/) (Grafana k6 docs, ~10 min). Then point the script at a local application of yours, or keep the demo site, and add a threshold that fails the test if the 95th percentile of response times goes over a limit you choose. Done when the test passes, you've made it fail by lowering the limit, and you've decided which pipeline stage you'd run it in.

## Wrap-up

This plan covers it. The Radar came back to the topic with [[Performance testing as a first-class citizen]], and failover testing grew into [[Chaos Engineering]].

## Review the blip

- [ ] **~5 min** · Re-read [Automation of technical tests](https://www.thoughtworks.com/radar/techniques/automation-of-technical-tests) now that you know the topic.

## Related blips

- **[[Performance testing as a first-class citizen]]**: a later blip with the same message, treating performance tests like any other automated test.
- **[[Build pipelines]]**: the pipelines where automated technical tests run, in Adopt on the same Radar.
- **[[k6]]**: a load testing tool, scriptable in JavaScript, that makes performance tests part of the pipeline.
