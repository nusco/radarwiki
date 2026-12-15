- **Blip:** [Effect](https://www.thoughtworks.com/radar/languages-and-frameworks/effect)
- **Time:** ~1 hour 40 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know TypeScript, including `async`/`await`.

---

## Current state (late 2026)

Effect is a TypeScript library for writing programs whose type signatures say more than their return value: what errors they can fail with, and what dependencies they need. On top of that, it provides retries, timeouts, concurrency, resource cleanup, dependency injection, schemas and observability, all built from one core type, `Effect`. It's inspired by functional programming libraries from Scala, like ZIO, and it absorbed fp-ts, the earlier functional library for TypeScript, whose author joined the project. It has a steep learning curve, but a devoted community and a company behind it, Effectful. In September 2026 it reached version 4.0, a rewrite with much smaller bundles and long-term support, according to [InfoQ](https://www.infoq.com/news/2026/11/effect-4-0-release/). Its docs now default to version 4.

## Level 1 — The idea (~40 min)

Know what Effect adds to TypeScript, and the mental model behind it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/effect) (~1 min) — boilerplate for asynchrony, concurrency and errors, and the comparison with fp-ts and async/await.
- [ ] **~35 min** · Read: [Next-level type safety with Effect: an intro](https://www.aleksandra.codes/effect-intro) (Aleksandra Sikora, ~12 min) — an introduction by a developer who came to Effect from fp-ts, expanded from her talk at the Effect Days conference. It builds the mental model: an effect as a description of a program, with its success type, error type and requirements.

## Level 2 — Write with it (~55 min)

Rewrite a small piece of real async code with Effect.

- [ ] **~55 min** · **Do:** Work through the [Getting Started](https://effect.website/docs/v4/getting-started) guide (Effect docs), from "Why Effect?" to "Using Generators". Then take an async function from a project of yours that calls an API and handles errors, and rewrite it with Effect: give its failures typed errors, and add a timeout and a retry. Done when the compiler tells you which errors the caller must handle, and you can say whether the result is clearer than your `try`/`catch` version.

## Wrap-up

This plan covers it for a generalist. Effect is large: if you adopt it, its docs cover schemas, services and streams, which this plan leaves out.

## Review the blip

- [ ] **~5 min** · Re-read [Effect](https://www.thoughtworks.com/radar/languages-and-frameworks/effect) now that you know the topic.

## Related blips

- **[[TypeScript]]**: the language whose type system Effect leverages to catch hard-to-detect issues at compile time.
