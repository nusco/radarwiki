- **Blip:** [Test recorders](https://www.thoughtworks.com/radar/techniques/test-recorders)
- **Time:** ~25 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

Test recorders capture a person's clicks and keystrokes in an application, and replay them as an automated test. The Radar put them on Hold (currently Caution): the tests they produce are brittle, full of duplication, and they let testers avoid talking to developers about making the UI easier to test. Research later confirmed the brittleness: most recorded tests break because of the way they locate elements on the page. Recorders never went away. Selenium IDE was rebuilt, and Playwright's codegen records tests too, but their makers now present them as a starting point, to be edited into maintainable code. AI agents that drive the browser from a description in plain language are the latest take on the same promise, and face similar questions about reliability.

## Level 1 — Why recorded tests break (~25 min)

What the evidence says about recorded tests.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/test-recorders) (~1 min) — the October 2012 version. Note that its most important objection is about communication between teams, not about code.
- [ ] **~15 min** · Read: [Why do record/replay tests of web applications break?](https://blog.acolyer.org/2016/05/30/why-do-recordreplay-tests-of-web-applications-break/) (Adrian Colyer, the morning paper, May 2016, ~4 min) — a summary of a study that followed recorded tests through 300 versions of five open-source web applications, and sorted the causes of their failures.
- [ ] **~5 min** · **Do:** Look at a UI test in a project you know, recorded or written by hand, and find how it locates the elements it clicks. Done when you've decided whether a small change to the page, such as a new wrapper element, would break it.

## Wrap-up

This plan covers it. Where browser tests fit among other tests is covered in [[Test at the appropriate level]].

## Review the blip

- [ ] **~5 min** · Re-read [Test recorders](https://www.thoughtworks.com/radar/techniques/test-recorders) now that you know the topic.

## Related blips

- **[[Test at the appropriate level]]**: a blip from the same edition that keeps browser tests to a minimum.
- **[[Acceptance test of journeys]]**: the browser tests that are worth automating, written as code.
