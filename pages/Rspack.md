- **Blip:** [Rspack](https://www.thoughtworks.com/radar/tools/rspack)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've worked on a front end built with webpack. The exercise needs a project that uses webpack.

---

## Current state (late 2026)

Rspack is a JavaScript bundler written in Rust by ByteDance's web infrastructure team, designed as a drop-in replacement for webpack: it supports most of webpack's configuration, plugins and loaders, but builds many times faster. That makes it the easiest speed-up for large, complex webpack setups, where moving to [[Vite]] would mean rewriting the build. Version 1.0 came out in August 2024, and [Rspack 2.0](https://rspack.rs/blog/announcing-2-0) in April 2026. Around it, the same team builds a family of tools: Rsbuild, a higher-level build tool, and [[Modern.js]], a framework, and Rspack is one of the main bundlers for [[Module Federation]]. Its main competitor for new projects is Vite, which since version 8 also has a Rust bundler, Rolldown.

## Level 1 — What it is (~15 min)

Know what Rspack offers to webpack users.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/rspack) (~1 min) — a drop-in webpack replacement, and why speed matters for developer flow.
- [ ] **~10 min** · Read: [Introduction](https://rspack.rs/guide/start/introduction) (Rspack docs, ~3 min) — why it was built, and how it compares with webpack, Vite and other bundlers.

## Level 2 — Migrate a build (~45 min)

Move a webpack build to Rspack, and measure the difference.

- [ ] **~45 min** · **Do:** Take a project built with webpack, and time a production build and a dev-server start. Then migrate it following [Migrate from webpack](https://rspack.rs/guide/migration/webpack) (Rspack docs), replacing loaders and plugins only where needed. Time the same two operations, and check that the app still works. Done when you have the before-and-after times, and a list of what you had to change.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Rspack](https://www.thoughtworks.com/radar/tools/rspack) now that you know the topic.

## Related blips

- **[[Webpack]]**: the bundler that Rspack replaces, staying compatible with its plugins and loaders.
- **[[Vite]]**: the other modern build tool that teams are migrating to from webpack.
