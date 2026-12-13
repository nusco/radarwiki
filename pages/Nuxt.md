- **Blip:** [Nuxt](https://www.thoughtworks.com/radar/languages-and-frameworks/nuxt)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know [[Vue.js]].

---

## Current state (late 2026)

Single-page applications render in the browser, which hurts first load times and search engine indexing. Meta-frameworks add server-side rendering, pre-rendering and routing on top of a UI library: Next.js does it for React, and Nuxt, first released in 2016, does it for Vue.js. Nuxt is opinionated, with file-based routing, automatic imports and a large ecosystem of modules for things like images, sitemaps and Tailwind CSS. In 2025, Vercel, the company behind Next.js, acquired NuxtLabs, the company of Nuxt's core team, while Nuxt stays open source. The November 2025 Radar put it in Trial for SEO-friendly, performance-oriented sites on Vue. Nuxt 4 came out in 2025. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what Nuxt adds to Vue.js.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/nuxt) (~1 min) — server-side rendering, pre-rendering and modules, and the comparison with Next.js.
- [ ] **~10 min** · Read: [Introduction](https://nuxt.com/docs/getting-started/introduction) (Nuxt docs, ~4 min) — the features and conventions that Nuxt gives you over plain Vue.

## Level 2 — Rendering modes (~55 min)

Choose how each page gets rendered, and build a small site.

- [ ] **~20 min** · Read: [Rendering Modes](https://nuxt.com/docs/guide/concepts/rendering) (Nuxt docs, ~10 min) — client-side, universal and hybrid rendering, with the trade-offs of each.
- [ ] **~35 min** · **Do:** Create a Nuxt app following [Installation](https://nuxt.com/docs/getting-started/installation) (Nuxt docs), add a few pages with file-based routing, and fetch data on one of them. Set one page to be pre-rendered and another to render on the client, then look at the HTML the server sends for each. Done when you can say which rendering mode each page of a site you know should use.

## Wrap-up

This plan covers it for a generalist.

## Review the blip

- [ ] **~5 min** · Re-read [Nuxt](https://www.thoughtworks.com/radar/languages-and-frameworks/nuxt) now that you know the topic.

## Related blips

- **[[Vue.js]]**: the UI framework that Nuxt is built on.
- **[[Next.js]]**: the React meta-framework that Nuxt is often compared with, now backed by the same company.
