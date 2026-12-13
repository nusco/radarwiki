- **Blip:** [OpenFeature](https://www.thoughtworks.com/radar/platforms/openfeature)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know what feature flags are, and have used them in code.

---

## Current state (late 2026)

Feature flags start simple, often as an `if` on an environment variable, but as they multiply, teams adopt flag management platforms, and their code ends up tied to one vendor's SDK. OpenFeature, a Cloud Native Computing Foundation incubating project, defines a vendor-neutral API for evaluating flags: the application calls the OpenFeature SDK, and a "provider" plugs in the actual backend, from an in-memory configuration to platforms like LaunchDarkly, ConfigCat or flagd, its own reference flag service. The November 2025 Radar put it in Assess, with a caution that a standard API doesn't remove the need for discipline: different categories of flags have to be managed separately, or they proliferate. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Explain how OpenFeature decouples code from the flag backend.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/openfeature) (~1 min) — a standard API for flags, switching providers, and the caution about flag categories.
- [ ] **~10 min** · Read: [Introduction](https://openfeature.dev/docs/reference/intro/) (OpenFeature docs, ~3 min) — the API, providers, and the evaluation context that targets flags to users.

## Level 2 — Use it, with discipline (~50 min)

Flag a feature through OpenFeature, and decide how to manage different kinds of flags.

- [ ] **~20 min** · Read: [Categories of toggles](https://martinfowler.com/articles/feature-toggles.html#CategoriesOfToggles) (Pete Hodgson, martinfowler.com, ~7 min for this section) — release, experiment, ops and permission toggles, and why each needs a different lifetime and management.
- [ ] **~30 min** · **Do:** Follow one of the [getting-started tutorials](https://openfeature.dev/docs/tutorials/getting-started/node/) (OpenFeature docs, here for Node.js and Express) to evaluate a flag through OpenFeature with a simple in-memory provider. Then swap in a different provider without changing the evaluation code. Finally, label each flag you'd create for one upcoming feature with its category from Hodgson's article, and its expected removal date. Done when the provider swap works and every flag has a category and an end date.

## Wrap-up

This plan covers it for a generalist. Starting with the simplest flag that works is covered in [[Simplest possible feature toggle]].

## Review the blip

- [ ] **~5 min** · Re-read [OpenFeature](https://www.thoughtworks.com/radar/platforms/openfeature) now that you know the topic.

## Related blips

- **[[Simplest possible feature toggle]]**: the starting point that OpenFeature goes beyond, once flag management grows complex.
- **[[ConfigCat]]**: a flag management platform that can sit behind OpenFeature as a provider.
