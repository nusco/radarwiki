- **Blip:** [pnpm](https://www.thoughtworks.com/radar/tools/pnpm)
- **Time:** ~50 minutes
- **Radar edition:** October 2020 and November 2025
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you've used npm or Yarn on a Node.js project.

---

## Current state (late 2026)

npm copies every dependency into each project's `node_modules`, and flattens the tree, so code can accidentally use packages it never declared. pnpm, around since 2016, stores each package version once on disk, links it into projects, and keeps `node_modules` strict, so only declared dependencies are reachable. That makes installs much faster and catches "phantom" dependencies. The Radar put it in Assess in 2020, and in November 2025 moved it straight to Adopt as Thoughtworks' default Node.js package manager. It also has built-in support for monorepos (workspaces), and recent versions added settings that help against supply chain attacks, like delaying brand-new package versions. It isn't in the 2026 Radars.

## Level 1 — Why it's different (~15 min)

Explain how pnpm's store and strict `node_modules` differ from npm's.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/pnpm) (~2 min for both versions) — speed, disk space, and why it became the default.
- [ ] **~10 min** · Read: [Motivation](https://pnpm.io/motivation) and [Flat node_modules is not the only way](https://pnpm.io/blog/2020/05/27/flat-node-modules-is-not-the-only-way) (pnpm docs and blog, ~4 min together) — the content-addressable store, and why a non-flat `node_modules` avoids phantom dependencies.

## Level 2 — Switch a project (~35 min)

Move a project to pnpm, and see what it reveals.

- [ ] **~35 min** · **Do:** In a Node.js project of yours, [install pnpm](https://pnpm.io/installation), run `pnpm import` to convert the existing lockfile, then delete `node_modules` and run `pnpm install`. Time a clean install with npm and with pnpm, and compare the disk usage. Run the build and the tests: if something breaks because it used a package it didn't declare, add the missing dependency. Done when the project builds with pnpm, and you know whether it had phantom dependencies.

## Wrap-up

This plan covers it. In a monorepo, the next step is pnpm's workspaces.

## Review the blip

- [ ] **~5 min** · Re-read [pnpm](https://www.thoughtworks.com/radar/tools/pnpm) now that you know the topic.

## Related blips

- **[[Node.js]]**: the runtime whose packages pnpm manages.
