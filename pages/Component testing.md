- **Blip:** [Component testing](https://www.thoughtworks.com/radar/techniques/component-testing)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** October 2024
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you build front ends with a component framework, such as React or Vue, and that you've written unit tests for them.

---

## Current state (late 2026)

Front-end teams often end up with tests at the two extremes: tiny unit tests that poke at a component's internals, and slow, flaky end-to-end tests that drive a whole app in a browser. Component testing is the middle layer: render one component, interact with it as a user would, and check what appears, fast enough to run on every change. Kent C. Dodds' "testing trophy" popularized putting most of the effort here, and Testing Library made it the norm. In October 2024 the Radar recommended running these tests in memory with jsdom, a simulated DOM. In April 2026 it changed its mind on that detail: real browsers have become fast and stable enough, so it now recommends running component tests in a browser, as [[Browser-based component testing]] explains. The core advice, test components and not their internals, still stands.

## Level 1 — Why component tests (~25 min)

Know where component tests sit among the other kinds of front-end tests.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/component-testing) (~1 min) — the problem with too many unit tests and too many browser tests.
- [ ] **~20 min** · Read: [Static vs Unit vs Integration vs E2E Testing for Frontend Apps](https://kentcdodds.com/blog/static-vs-unit-vs-integration-vs-e2e-tests) (Kent C. Dodds, ~10 min) — the "testing trophy" that the blip links, and the cost and confidence of each kind of test.

## Level 2 — Write them (~45 min)

Write component tests that check behavior, not implementation.

- [ ] **~5 min** · Read: [Guiding Principles](https://testing-library.com/docs/guiding-principles) (Testing Library docs, ~1 min) — the rule behind good component tests: the more they resemble the way the software is used, the more confidence they give.
- [ ] **~40 min** · **Do:** Pick a component with some interaction from a project of yours, such as a form or a filterable list. Following the [Example](https://testing-library.com/docs/react-testing-library/example-intro) (Testing Library docs) for your framework, write three tests that find elements by their role or label, type and click, and check what the user sees. Then refactor the component's internals without changing its behavior, and check that the tests still pass. Done when the tests survive the refactoring, and you can say which of your existing unit or end-to-end tests they could replace.

## Wrap-up

This plan covers it. Where to run component tests today, in a real browser rather than jsdom, is covered in [[Browser-based component testing]].

## Review the blip

- [ ] **~5 min** · Re-read [Component testing](https://www.thoughtworks.com/radar/techniques/component-testing) now that you know the topic.

## Related blips

- **[[Playwright]]**: still has a place in end-to-end tests, but the blip advises against using it for component tests.
