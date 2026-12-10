- **Blip:** [Frank](https://www.thoughtworks.com/radar/tools/frank)
- **Time:** ~15 minutes
- **Radar edition:** March 2012 to May 2013 (three editions)
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

The tool is abandoned, so this is a quick historical plan.

---

## Current state (late 2026)

Frank was an open-source tool for automated acceptance tests of iPhone and iPad apps, built in 2010 by Pete Hodgson and colleagues at Thoughtworks. A small server compiled into the app received commands from tests written in Cucumber. In 2012, Apple's own tools for UI testing were weak, and Frank filled the gap. Its last release came out in 2015. Apple's XCUITest (2015), and cross-platform tools like Appium and later Maestro, took over the job. Frank's architecture, a small agent inside the app driven from the outside, lives on in several of them.

## Level 1 — Driving an iPhone app from Cucumber (~15 min)

How Frank worked, from its author.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/frank) (~1 min) — the May 2013 version. Note the niche it says Frank filled.
- [ ] **~10 min** · Read: [Frank: Automated Acceptance Tests for iPhone and iPad](https://blog.thepete.net/blog/2010/07/23/frank-automated-acceptance-tests-for/) (Pete Hodgson, Jul 2010, ~2 min) — the announcement, with a short explanation of its two parts: the server inside the app, and the driver in the test framework.

## Wrap-up

This plan covers it. The tool that took over mobile UI testing across platforms is covered in [[Appium]].

## Review the blip

- [ ] **~5 min** · Re-read [Frank](https://www.thoughtworks.com/radar/tools/frank) now that you know the topic.

## Related blips

- **[[Appium]]**: the cross-platform tool that took over UI testing of mobile apps.
- **[[Calabash]]**: a similar tool of the same years, which also ran Cucumber tests on mobile apps.
- **[[Acceptance test of journeys]]**: the kind of acceptance tests that Frank made possible on iOS.
