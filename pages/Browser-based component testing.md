- **Blip:** [Browser-based component testing](https://www.thoughtworks.com/radar/techniques/browser-based-component-testing)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you write frontend components, and that you've tested them with a runner like Jest or Vitest in jsdom.

---

## Current state (late 2026)

For years, frontend teams tested components in jsdom, a fake DOM running in Node, because real browsers were slow and flaky. In April 2026 the Radar reversed its earlier advice: tools like Playwright made real browsers fast and stable enough that the accuracy is now worth the small cost. The main options are Vitest's Browser Mode, which runs your existing Vitest tests in a browser driven by Playwright, and Playwright's own component testing. The technique isn't in the November 2026 Radar. jsdom is still fine for logic that doesn't touch the browser.

## Level 1 — Why a real browser (~10 min)

Say what jsdom gets wrong, and why a real browser now costs little.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/browser-based-component-testing) (~1 min) — the reversal of the Radar's earlier advice, and why.
- [ ] **~5 min** · Read: [Why Browser Mode](https://vitest.dev/guide/browser/why) (Vitest docs, ~2 min) — a short page on the gap between simulated and real DOMs, and the trade-offs of running tests in a browser.

## Level 2 — Try it (~1 hour 5 min)

Run your component tests in a real browser.

- [ ] **~25 min** · Read: [Reliable Component Testing with Vitest's Browser Mode and Playwright](https://dev.to/mayashavin/reliable-component-testing-with-vitests-browser-mode-and-playwright-k9m) (Maya Shavin, DEV, ~8 min) — a walkthrough that sets up Browser Mode with Playwright as the provider and writes a component test, with a comparison to Playwright's own component testing. Check the setup against the [component testing guide](https://main.vitest.dev/guide/browser/component-testing) in the Vitest docs, because the configuration has changed across versions.
- [ ] **~40 min** · **Do:** In a frontend project of yours, pick a component test that runs in jsdom, ideally one that touches layout, focus or a browser API. Run it in Vitest's Browser Mode instead. Compare the run time, and note anything that behaves differently. Done when you can say whether you'd move the whole suite, part of it, or none of it.

## Wrap-up

This plan covers it. Testing components in isolation, whatever the environment, is the older [[Component testing]] technique.

## Review the blip

- [ ] **~5 min** · Re-read [Browser-based component testing](https://www.thoughtworks.com/radar/techniques/browser-based-component-testing) now that you know the topic.

## Related blips

- **[[Component testing]]**: the broader technique, where the Radar used to advise against browser-based tools.
