- **Blip:** [Acceptance test of journeys](https://www.thoughtworks.com/radar/techniques/acceptance-test-of-journeys)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** January 2011 to March 2012 (three editions)
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you've written automated tests, and know what user stories are.

---

## Current state (late 2026)

In 2011, agile teams often wrote an automated acceptance test for every user story, and ended up with large suites of slow, brittle tests that checked pieces of features in isolation. The blip proposed testing whole user journeys instead, such as "find a product, add it to the cart and pay", growing each test as the stories along the journey get done. This became the standard advice for end-to-end tests: keep them few, and spend them on the journeys that matter most to users and the business. The test pyramid, which Thoughtworks helped popularize, puts them at the top, over many fast unit tests. Browser automation improved a lot, from Selenium to Cypress and Playwright, but end-to-end tests are still the slowest and flakiest kind. Coding agents can now drive browsers too, which makes journey tests both cheaper to write and more useful as a check on agents' work.

## Level 1 — Journeys, not stories (~20 min)

What a journey test is, and where it fits among other tests.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/acceptance-test-of-journeys) (~1 min) — the March 2012 version. Note how a journey test grows as stories are completed.
- [ ] **~5 min** · Read: [User Journey Test](https://martinfowler.com/bliki/UserJourneyTest.html) (Martin Fowler, Apr 2013, ~1 min) — the short definition, and why such tests make good regression tests.
- [ ] **~10 min** · Read: [Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html) (Martin Fowler, May 2012, ~4 min) — why you want many fast low-level tests and only a few broad tests through the user interface.

## Level 2 — Choosing the journeys (~45 min)

Decide which journeys deserve an end-to-end test.

- [ ] **~25 min** · Read: [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) (Ham Vocke, martinfowler.com, Feb 2018, ~8 min for these sections) — read "End-to-End Tests", skimming its code, and "Acceptance Tests — Do Your Features Work Correctly?". Note the advice to turn only the most valuable user journeys into end-to-end tests.
- [ ] **~20 min** · **Do:** Pick an application you work on, or one you use often. List its three most valuable user journeys, and break the most important one into steps. Done when you've decided which steps a single journey test should cover, and which checks are better left to faster, lower-level tests.

## Wrap-up

This plan covers it. Tools that automate journeys in the browser have their own blips, such as [[Playwright]] and [[Cypress]].

## Review the blip

- [ ] **~5 min** · Re-read [Acceptance test of journeys](https://www.thoughtworks.com/radar/techniques/acceptance-test-of-journeys) now that you know the topic.

## Related blips

- **[[Automation of technical tests]]**: another kind of automated test that the same editions recommended, for performance and failover.
- **[[Next-generation test tools]]**: the testing tools of the same era, which made tests like these easier to write.
- **[[Playwright]]**: a modern tool for browser automation, often used for journey tests.
