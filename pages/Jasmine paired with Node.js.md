- **Blip:** [Jasmine paired with Node.js](https://www.thoughtworks.com/radar/languages-and-frameworks/jasmine-paired-with-node-js)
- **Time:** ~45 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know some JavaScript, and builds on [[Node.js]].

---

## Current state (late 2026)

In 2012, most JavaScript tests ran inside a browser, which made them slow and awkward to automate. Jasmine (2010), from Pivotal Labs, offered a clean, behavior-driven style of tests, with `describe`, `it` and `expect`, and running it on Node.js meant tests for any JavaScript, in the browser or on the server, could run fast from the command line. That style won completely. Jest (2014), from Facebook, started as a wrapper around Jasmine and became the most popular test runner, and Vitest followed with the same syntax. Node.js now even includes its own test runner. Jasmine itself is still maintained, but most new projects pick Jest or Vitest.

## Level 1 — Specs in the terminal (~45 min)

Write and run JavaScript specs outside the browser.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/jasmine-paired-with-node-js) (~1 min) — the May 2013 version.
- [ ] **~15 min** · Skim: [Your first suite](https://jasmine.github.io/tutorials/your_first_suite) (Jasmine docs, ~5 min for the part) — read the parts on suites, specs and expectations, and skip the rest. You'll use them in the exercise below.
- [ ] **~25 min** · **Do:** Follow [Using Jasmine with Node](https://jasmine.github.io/setup/nodejs.html) (Jasmine docs) to set up a small project, then write a few specs for a function of your own, such as one that formats prices. Done when one spec fails for the right reason, and passes after you fix the function.

## Wrap-up

This plan covers it. The wider growth of JavaScript tools is in [[JavaScript tooling]].

## Review the blip

- [ ] **~5 min** · Re-read [Jasmine paired with Node.js](https://www.thoughtworks.com/radar/languages-and-frameworks/jasmine-paired-with-node-js) now that you know the topic.

## Related blips

- **[[Node.js]]**: the platform that let Jasmine run outside the browser.
- **[[JavaScript tooling]]**: the earlier blip that named Jasmine among the new tools for JavaScript.
- **[[Jest]]**: a later test runner that started from Jasmine and replaced it in most projects.
