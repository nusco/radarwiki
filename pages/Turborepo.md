- **Blip:** [Turborepo](https://www.thoughtworks.com/radar/tools/turborepo)
- **Time:** ~1 hour
- **Radar edition:** April 2023 and April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've worked on a JavaScript or TypeScript project with npm, pnpm or Yarn workspaces.

---

## Current state (late 2026)

Turborepo is a build system for JavaScript and TypeScript monorepos. Jared Palmer created it, and Vercel acquired it in 2021 and later rewrote it from Go to Rust. It doesn't replace your package manager or your build scripts: it runs them across the monorepo's packages in the right order, in parallel, and caches their results, locally or in a shared remote cache, so that nothing is built twice. Its main competitor is [[Nx]], which does more but asks for more buy-in. Turborepo has stayed simpler, and its docs now present it as "the build system for coding agents", since agents also benefit from fast, cached builds and tests.

## Level 1 — What it is (~15 min)

Know what Turborepo does for a monorepo, and how it differs from Nx.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/turborepo) (~2 min) — read both versions. The 2025 one explains the choice of one package.json per project, and when that helps.
- [ ] **~10 min** · Read: [Caching](https://turborepo.dev/docs/crafting-your-repository/caching) (Turborepo docs, ~5 min for the first sections) — how Turborepo fingerprints a task's inputs to skip work it has already done.

## Level 2 — Use it (~45 min)

Set up a monorepo with Turborepo, and watch the cache work.

- [ ] **~45 min** · **Do:** Following [Installation](https://turborepo.dev/docs/getting-started/installation) (Turborepo docs), create the starter monorepo with `create-turbo`. Run `turbo build` twice and compare the times. Then change a file in one shared package, run the build again, and check which packages were rebuilt. Look at `turbo.json` to see how tasks depend on each other. Done when you can predict which packages a change will rebuild, and explain why.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Turborepo](https://www.thoughtworks.com/radar/tools/turborepo) now that you know the topic.

## Related blips

- **[[ONNX]]**: the Radar lists it as related, but neither blip mentions the other, and they have nothing in common. It's probably a mistake on the Radar's site.
