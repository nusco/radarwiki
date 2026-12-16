- **Blip:** [Vite](https://www.thoughtworks.com/radar/tools/vite)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** October 2021, April 2023 and April 2025
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've built a frontend project with JavaScript or TypeScript, and used a bundler such as webpack.

---

## Current state (late 2026)

Evan You, the creator of Vue, released Vite in 2020. Its dev server serves the browser's native ES modules instead of bundling the whole app on every change, so it starts instantly and updates the page in milliseconds. It became the default build tool of most frontend frameworks: Vue, Svelte, and React after Create React App was deprecated in 2025. In 2024 Evan You founded VoidZero, a company that builds a Rust toolchain for JavaScript around Vite. Its first big result is [Vite 8](https://vite.dev/blog/announcing-vite8) (March 2026), which replaced Vite's two bundlers, esbuild and Rollup, with one Rust bundler, Rolldown. VoidZero is also working on Vite+, a single command-line tool for building, testing and linting.

## Level 1 — What it is (~20 min)

Know why Vite is fast, and what problem it solved.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/vite) (~3 min) — read all three versions, from "worth assessing" in 2021 to the default choice in 2025.
- [ ] **~15 min** · Read: [Why Vite](https://vite.dev/guide/why) (Vite docs, ~4 min) — a short, clear explanation of slow dev servers and slow updates in older bundlers, and how native ES modules fix them.

## Level 2 — Use it (~45 min)

Start a project with Vite, and see what it does in development and in production.

- [ ] **~45 min** · **Do:** Following [Getting Started](https://vite.dev/guide/) (Vite docs), scaffold a project with `npm create vite@latest`, using the framework you know best. Run the dev server, open the browser's network tab, and notice that it loads your source files as separate modules. Change a component and watch the update. Then run `vite build` and look at the output in `dist`. Done when you can explain the difference between what the dev server serves and what the build produces, and why that makes development fast.

## Wrap-up

This plan covers it. If you work with micro frontends, Vite also supports [[Module Federation]].

The 2021 and 2023 blips mention esbuild, which Vite used during development. I left it out, because Vite 8 replaced it with Rolldown.

## Review the blip

- [ ] **~5 min** · Re-read [Vite](https://www.thoughtworks.com/radar/tools/vite) now that you know the topic.

## Related blips

- **[[esbuild]]**: the fast bundler that Vite was built on until Vite 8.
- **[[React JS]]**: React deprecated Create React App in 2025, and recommends Vite among the build tools for new projects.
- **[[Module Federation]]**: shares code between micro frontends, and works with Vite since version 2.0.
- **[[Rspack]]**: another fast bundler that teams migrate to from webpack, compatible with webpack's plugins.
