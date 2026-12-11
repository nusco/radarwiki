- **Blip:** [Zucchini](https://www.thoughtworks.com/radar/tools/zucchini)
- **Time:** ~15 minutes
- **Radar edition:** October 2012
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

Zucchini was abandoned long ago, so this is a quick, historical plan.

---

## Current state (late 2026)

Zucchini (2012) brought Cucumber-style tests to iOS apps: you described a screen and its steps in plain language, with CoffeeScript for the details, and Zucchini drove the app through Apple's UIAutomation tool, taking a screenshot at each step to compare with approved reference images. It stopped being developed soon after, and Apple replaced UIAutomation with XCUITest in 2015. Its two ideas survived separately: behavior-driven tests for mobile apps, in tools like Appium, and screenshot comparison, now common as visual regression testing.

## Level 1 — Tests that compare screenshots (~15 min)

How Zucchini tested an iOS app.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/zucchini) (~1 min).
- [ ] **~10 min** · Read: [Usage](https://github.com/playup/zucchini/wiki/Usage) (Zucchini wiki, PlayUp, 2012, ~3 min) — how a Zucchini project is laid out: the feature file, the screen definitions, and the reference screenshots that each run is compared with.

## Wrap-up

This plan covers it. Comparing screenshots is now done by [[Visual regression testing tools]].

## Review the blip

- [ ] **~5 min** · Re-read [Zucchini](https://www.thoughtworks.com/radar/tools/zucchini) now that you know the topic.

## Related blips

- **[[Frank]]**: another tool of the time for Cucumber-style testing of iOS apps.
- **[[Visual regression testing tools]]**: the later family of tools that compare screenshots, as Zucchini did.
