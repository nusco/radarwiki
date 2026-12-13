- **Blip:** [Svelte](https://www.thoughtworks.com/radar/languages-and-frameworks/svelte)
- **Time:** ~2 hours 20 minutes
- **Radar edition:** October 2020, October 2022 and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know JavaScript, and ideally one component framework, like [[React JS]].

---

## Current state (late 2026)

Rich Harris created Svelte in 2016 with an unusual idea: do the framework's work at build time. A compiler turns components into small, plain JavaScript that updates the page directly, with no virtual DOM and little runtime. SvelteKit, its full-stack framework, reached 1.0 in 2022, and Svelte 5 (October 2024) replaced its implicit reactivity with explicit *runes*. The Radar followed it from Assess (2020) to Adopt (April 2026), calling it a credible alternative to React or Vue rather than a niche choice. Its smaller ecosystem and hiring pool are still the main reasons to hesitate. It isn't in the November 2026 Radar.

## Level 1 — The idea (~1 hour 20 min)

Explain why a compiler can replace most of a framework's runtime.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/svelte) (~3 min for all versions) — read the April 2026 version, then the older ones to see why the Radar first noticed it.
- [ ] **~1 hour 15 min** · Watch: [Rethinking reactivity](https://www.youtube.com/watch?v=AdNJ3fydeao) (Rich Harris, You Gotta Love Frontend, 2019, 37 min) — Svelte's creator on why the virtual DOM is overhead, and how a compiler makes reactivity part of the language. The syntax has changed since Svelte 5, but the reasoning hasn't.

## Level 2 — Write Svelte 5 (~1 hour)

Build components with runes, and know what Svelte 5 changed.

- [ ] **~15 min** · Read: [Svelte 5 is alive](https://svelte.dev/blog/svelte-5-is-alive) (Svelte team, Oct 2024, ~6 min) — the release post: runes, snippets, and why explicit reactivity replaced the old magic.
- [ ] **~45 min** · **Do:** Work through the first chapters of the [interactive Svelte tutorial](https://svelte.dev/tutorial/svelte/welcome-to-svelte) (Svelte docs), up to and including the ones on reactivity and props. Then build a small component of your own, like a filterable list, and compare it with how you'd write it in the framework you know. Done when you can say where Svelte needs less code, and where it doesn't.

## Wrap-up

This plan covers Svelte itself. For full applications, the next step is SvelteKit, which adds routing and server-side rendering.

## Review the blip

- [ ] **~5 min** · Re-read [Svelte](https://www.thoughtworks.com/radar/languages-and-frameworks/svelte) now that you know the topic.

## Related blips

- **[[React JS]]**: the default UI framework that Svelte is now presented as an alternative to.
- **[[SolidJS]]**: another framework with fine-grained reactivity and no virtual DOM.
