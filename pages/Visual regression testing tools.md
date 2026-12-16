- **Blip:** [Visual regression testing tools](https://www.thoughtworks.com/radar/tools/visual-regression-testing-tools)
- **Time:** ~1 hour
- **Radar edition:** January 2014, July 2014, May 2020 and October 2024
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've written end-to-end tests for a web application. The exercise uses [[Playwright]].

---

## Current state (late 2026)

Visual regression tests take screenshots of pages or components and compare them with approved ones, to catch changes in how things look that functional tests miss: a broken layout, an overlapping button, a wrong font. The Radar has followed these tools since 2014. Early ones compared pixels, and failed on every tiny rendering difference, so they only paid off once a UI had stabilized. The 2024 blip moved the category to Adopt because comparison got smarter: commercial services such as Applitools and Percy use machine learning to ignore noise and spot meaningful changes. Visual comparison is now also built into mainstream test tools, such as Playwright's screenshot assertions, and into component workflows like Storybook's Chromatic. They complement functional tests, and don't replace them.

## Level 1 — What it is (~20 min)

Know how visual regression tests work, and why they used to be flaky.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/visual-regression-testing-tools) (~3 min for all versions) — read from the oldest: from pixel comparison and its false positives, to machine learning and Adopt.
- [ ] **~10 min** · Read: [Visual comparisons](https://playwright.dev/docs/test-snapshots) (Playwright docs, ~4 min) — how screenshot assertions work in a mainstream test tool: baselines, updating them, and the thresholds and masks that reduce noise.

## Level 2 — Catch a visual bug (~40 min)

Add visual tests to an app, and see what they catch and what they flag by mistake.

- [ ] **~40 min** · **Do:** In a web app of yours with Playwright tests, add screenshot assertions for two pages or components and create their baselines. Then change a CSS rule slightly, such as a margin, and run the tests. Add something dynamic to a page, like a timestamp, and see the test fail, then fix it with a mask. Done when your tests catch the CSS change and ignore the timestamp, and you can say how much maintenance they'd add to your test suite.

## Wrap-up

This plan covers it for a generalist. If false positives become a burden, the AI-based services that the blip mentions, Applitools Eyes and Percy, are the next step to evaluate.

## Review the blip

- [ ] **~5 min** · Re-read [Visual regression testing tools](https://www.thoughtworks.com/radar/tools/visual-regression-testing-tools) now that you know the topic.

## Related blips

- **[[BackstopJS]]**: a visual regression tool that configures selectors and viewports to target specific elements.
