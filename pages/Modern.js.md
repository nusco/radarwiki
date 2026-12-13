- **Blip:** [Modern.js](https://www.thoughtworks.com/radar/languages-and-frameworks/modern-js)
- **Time:** ~50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know [[React JS]] and the idea of [[Micro frontends]]. A short plan: Modern.js matters mostly to teams that build micro frontends with Module Federation.

---

## Current state (late 2026)

Module Federation, introduced with webpack 5 in 2020, lets separately built and deployed JavaScript applications share code at runtime, which made it a popular way to build micro frontends. Many teams used it with Next.js through a community plugin, but Next.js never supported it officially, and the plugin is now in maintenance mode. Modern.js, a React meta-framework from ByteDance, is what the Module Federation team now recommends instead. The April 2026 Radar put it in Trial for exactly that case: teams with micro frontends built on Module Federation. Outside ByteDance its ecosystem is still thin, so expect sparser documentation. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Explain what Module Federation does, and why Modern.js is now its home.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/modern-js) (~2 min) — the end of the Next.js plugin, and the limitations of combining streaming SSR with the Bridge APIs.
- [ ] **~10 min** · Read: [Introduction](https://module-federation.io/guide/start/index.html) (Module Federation docs, ~3 min) — what Module Federation is: runtime sharing of code between independently deployed applications.
- [ ] **~10 min** · Read: [Introduction](https://modernjs.dev/guides/get-started/introduction) (Modern.js docs, ~3 min) — what Modern.js offers as a React meta-framework: routing, server-side rendering and a backend-for-frontend layer.

## Level 2 — Plan a migration (~25 min)

Decide what moving off the Next.js plugin would take.

- [ ] **~25 min** · **Do:** Read the maintenance notice at the top of the [nextjs-mf package](https://github.com/module-federation/core/tree/main/packages/nextjs-mf) (Module Federation, GitHub). Then, for a micro-frontend application you know, or a hypothetical one with a host and two remotes, list what it uses from Next.js (routing, SSR, data fetching) and what Modern.js would replace it with. Note the risks, like SSR with the Bridge APIs. Done when you can say whether you'd migrate now, or keep the current setup and wait.

## Wrap-up

This plan covers it. If you don't use Module Federation, there's little reason to choose Modern.js over better-known frameworks like [[Next.js]].

## Review the blip

- [ ] **~5 min** · Re-read [Modern.js](https://www.thoughtworks.com/radar/languages-and-frameworks/modern-js) now that you know the topic.

## Related blips

- **[[Micro frontends]]**: the architecture that Module Federation, and Modern.js, are used for.
- **[[Next.js]]**: the React framework whose Module Federation plugin is being phased out.
