- **Blip:** [Exhaustive browser based testing](https://www.thoughtworks.com/radar/techniques/exhaustive-browser-based-testing)
- **Time:** ~30 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan. It builds on [[Test at the appropriate level]], which covers the test pyramid and why most tests shouldn't run through the browser.

---

## Current state (late 2026)

The earlier blip [[Test at the appropriate level]] made the general point. This one names the habit to stop: testing everything through the browser with tools like Selenium, which made test suites slow and fragile. The advice stuck, and the test pyramid became standard. Since then, two things changed the balance a little. Tools like Cypress and Playwright made browser tests faster and much less flaky, and the "testing trophy" popular among frontend developers puts more weight on integration tests, through a fake DOM rather than a real browser. Coding agents now drive real browsers to check their own work, which makes browser tests cheaper to write, but not cheaper to run or maintain. The principle stands: test each behavior at the lowest level that can catch its bugs.

## Level 1 — Where browser tests belong (~30 min)

How much to test through the browser, and the debate about it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/exhaustive-browser-based-testing) (~1 min) — the May 2013 version.
- [ ] **~10 min** · Read: [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) (Ham Vocke, martinfowler.com, Feb 2018, ~3 min for the part) — read only the "UI Tests" and "End-to-End Tests" sections. Note what Vocke suggests testing through the browser, and what he doesn't.
- [ ] **~15 min** · Read: [Write tests. Not too many. Mostly integration.](https://kentcdodds.com/blog/write-tests) (Kent C. Dodds, Dec 2016, ~6 min) — a different shape from the pyramid, popular in frontend development. Note where it agrees with the blip and where it doesn't.

## Wrap-up

This plan covers it. Browser automation tools have their own blips, such as [[Playwright]].

## Review the blip

- [ ] **~5 min** · Re-read [Exhaustive browser based testing](https://www.thoughtworks.com/radar/techniques/exhaustive-browser-based-testing) now that you know the topic.

## Related blips

- **[[Test at the appropriate level]]**: the earlier blip that the May 2013 version refers to.
- **[[Acceptance test of journeys]]**: what browser tests are good for, a few end-to-end journeys.
- **[[Playwright]]**: a later browser automation tool that made browser tests faster and more reliable.
