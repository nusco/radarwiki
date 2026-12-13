- **Blip:** [Valibot](https://www.thoughtworks.com/radar/languages-and-frameworks/valibot)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know TypeScript, and have validated data with a schema library like Zod.

---

## Current state (late 2026)

TypeScript types vanish at run time, so data from users, APIs or LLMs needs a schema library to validate it, ideally one that also produces the static types. Zod is the most popular, but its method-chaining API pulls the whole library into the bundle. Valibot, created by Fabian Hiller, uses small standalone functions instead, so bundlers keep only what you use, cutting bundle size by up to 95% in the best cases. The November 2025 Radar put it in Assess for client-side code and serverless functions, where size matters. Zod 4, released in 2025, answered with "Zod Mini", a function-based variant with the same goal, so the gap has narrowed. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know how Valibot's design differs from Zod's, and why it matters for bundle size.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/valibot) (~1 min) — type inference, modular design and tree shaking.
- [ ] **~10 min** · Read: [Comparison with Zod and others](https://valibot.dev/guides/comparison/) (Valibot docs, ~4 min) — the API design and bundle sizes compared. It's written by Valibot's team, so read it for the design differences.

## Level 2 — Use it (~30 min)

Validate data with Valibot, and measure the bundle.

- [ ] **~30 min** · **Do:** Following the [Quick start](https://valibot.dev/guides/quick-start/) (Valibot docs), write a schema for a form or an API payload you know, infer its TypeScript type, and validate good and bad inputs. Bundle a tiny script that uses it, and the same schema written with Zod, and compare the bundle sizes. Done when you can say whether the difference matters for your project.

## Wrap-up

This plan covers it for a generalist.

## Review the blip

- [ ] **~5 min** · Re-read [Valibot](https://www.thoughtworks.com/radar/languages-and-frameworks/valibot) now that you know the topic.

## Related blips

- **[[Ajv]]**: another validation library in JavaScript, based on JSON Schema.
