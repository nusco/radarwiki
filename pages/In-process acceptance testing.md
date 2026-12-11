- **Blip:** [In-process acceptance testing](https://www.thoughtworks.com/radar/techniques/in-process-acceptance-testing)
- **Time:** ~25 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan. It builds on [[Out-of-container functional testing]], which covers the same idea, starting the whole application inside the test process, from the point of view of functional tests.

---

## Current state (late 2026)

Acceptance tests check that the system does what users need, so teams used to run them against a fully deployed application, through a browser, over the network. This blip argues that you can get most of the same confidence by starting the application, with an embedded server, inside the test process, and talking to it over HTTP. Setup gets simpler, tests run faster, and the test can inspect the application's final state directly. The technique became normal practice, with names like "component tests", and most web frameworks now include helpers that start the application in a test. The remaining debate is about where to draw the line: how much of an acceptance suite can run in-process, and how many tests still need the real deployment.

## Level 1 — Acceptance tests without a deployment (~25 min)

How much of an acceptance test can run in-process.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/in-process-acceptance-testing) (~1 min) — the May 2013 version.
- [ ] **~5 min** · Read: [Subcutaneous Test](https://martinfowler.com/bliki/SubcutaneousTest.html) (Martin Fowler, Feb 2011, ~1 min) — a related idea from the same years: tests that run just under the user interface.
- [ ] **~15 min** · **Do:** Take an acceptance scenario for a web application you know, such as "a user places an order". Decide which parts of it an in-process test could check, and which need the real deployment, such as the browser, the network or a real payment provider. Done when you've split the scenario into an in-process test and, if needed, a much smaller deployed test.

## Wrap-up

This plan covers it. Testing whole user journeys through the real system is in [[Acceptance test of journeys]].

## Review the blip

- [ ] **~5 min** · Re-read [In-process acceptance testing](https://www.thoughtworks.com/radar/techniques/in-process-acceptance-testing) now that you know the topic.

## Related blips

- **[[Out-of-container functional testing]]**: the same idea, applied to functional tests.
- **[[Embedded servlet containers]]**: the blip relies on an embedded container to start the application in the test.
- **[[Acceptance test of journeys]]**: a few end-to-end journeys through the deployed system, which in-process tests don't replace.
