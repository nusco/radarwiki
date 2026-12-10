- **Blip:** [Test at the appropriate level](https://www.thoughtworks.com/radar/techniques/test-at-the-appropriate-level)
- **Time:** ~50 minutes
- **Radar edition:** March 2012
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you've written automated tests.

---

## Current state (late 2026)

Around 2010, tools like Cucumber and Selenium made it easy to test everything through the browser, and many teams did, with suites that took hours and broke at every change. The blip pushed back: test each behavior as close to the code as possible, and keep browser tests as "the icing on the cake". The test pyramid, which Mike Cohn described and Martin Fowler popularized in 2012, became the standard picture of that idea: many fast unit tests, fewer service tests, and few UI tests. It has been challenged since. Some argue for more integration tests (the "testing trophy"), and microservices added contract tests between services. The principle behind the shapes still holds: a test belongs at the lowest level where it can catch the bug.

## Level 1 — The test pyramid (~15 min)

The idea, in its most famous picture.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/test-at-the-appropriate-level) (~1 min) — note why it says browser-level testing became the default.
- [ ] **~10 min** · Read: [Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html) (Martin Fowler, May 2012, ~4 min) — why you want many fast low-level tests and only a few broad tests through the user interface.

## Level 2 — The cost of testing too high (~35 min)

What happens when most tests run end to end, and how to rebalance.

- [ ] **~20 min** · Read: [Just Say No to More End-to-End Tests](https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html) (Mike Wacker, Google Testing Blog, Apr 2015, ~6 min) — a story about a team that relied on end-to-end tests, and why they failed to give fast, reliable feedback. Skip the comments.
- [ ] **~15 min** · **Do:** Pick a bug you fixed recently, or one you remember well. Write down the lowest level at which a test could have caught it: a unit test, a test of one service, or only a test through the UI. Done when you've decided whether your test suite has a test at that level, and if not, what it would take to add one.

## Wrap-up

This plan covers it. The few tests worth running through the browser are covered in [[Acceptance test of journeys]].

## Review the blip

- [ ] **~5 min** · Re-read [Test at the appropriate level](https://www.thoughtworks.com/radar/techniques/test-at-the-appropriate-level) now that you know the topic.

## Related blips

- **[[Acceptance test of journeys]]**: the browser-level tests that are worth keeping, focused on whole user journeys.
- **[[Out-of-container functional testing]]**: a technique from the same edition that tests at the boundary of the system, without the browser.
- **[[Test recorders]]**: recorded browser tests, which the same edition put on Hold.
