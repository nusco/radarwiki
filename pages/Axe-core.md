- **Blip:** [Axe-core](https://www.thoughtworks.com/radar/tools/axe-core)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** April 2021 and April 2026
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you build web applications, and that you know what web accessibility is.

---

## Current state (late 2026)

Axe-core is the open-source accessibility engine from Deque Systems, around since 2015, and it's inside many other tools, from browser extensions to Lighthouse and test frameworks like Playwright. The Radar first put it in Trial in 2021, and moved it to Adopt in April 2026: accessibility is becoming mandatory, for example under the European Accessibility Act, which applies from June 2025, and AI-generated frontend code needs automated checks as much as any other. Axe-core finds only part of the problems, about half by Deque's own estimate, so it complements manual testing rather than replacing it. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what axe-core checks, and what it can't.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/axe-core) (~2 min) — read both versions. 2021 explains the shift toward early feedback, and 2026 the regulatory push and the role in agentic coding.
- [ ] **~15 min** · Skim: [axe-core](https://github.com/dequelabs/axe-core) (README) — what the engine checks (WCAG levels A to AAA, plus best practices), the claim that it finds 57% of WCAG issues on average, and the principle of no false positives. Then run the free axe DevTools browser extension, or the accessibility audit in your browser's developer tools, on a site you know.

## Level 2 — Put it in your tests (~50 min)

Run accessibility checks automatically, so regressions fail the build.

- [ ] **~15 min** · Read: [Accessibility testing](https://playwright.dev/docs/accessibility-testing) (Playwright docs, ~8 min) — how to run axe-core from end-to-end tests with `@axe-core/playwright`, scan a whole page or part of it, and handle known issues without disabling the check.
- [ ] **~35 min** · **Do:** In a web project of yours, add an accessibility test that runs axe-core on two or three key pages, using your test framework's integration (like the Playwright one above). Run it, fix one real issue it reports, and record the others as known issues. Done when the test runs in your CI, and a new violation would fail the build.

## Wrap-up

This plan covers the tool. Automated checks catch only part of the accessibility problems, so they don't replace testing with assistive technology and with people who use it.

## Review the blip

- [ ] **~5 min** · Re-read [Axe-core](https://www.thoughtworks.com/radar/tools/axe-core) now that you know the topic.

## Related blips

- **[[Pa11y]]**: another open-source tool for automated accessibility checks, often run in CI.
- **[[Intelligent guided accessibility tests]]**: guided manual testing for the problems that automated engines like axe-core can't find.
