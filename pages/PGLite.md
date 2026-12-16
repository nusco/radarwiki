- **Blip:** [PGLite](https://www.thoughtworks.com/radar/platforms/pglite)
- **Time:** ~45 minutes
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know SQL and PostgreSQL, and that you can write a little JavaScript.

---

## Current state (late 2026)

PGlite is PostgreSQL compiled to WebAssembly, so it runs inside a browser tab, Node.js, Bun or Deno, as a library of a few megabytes, without a server or a virtual machine. Data can live in memory or persist to the browser's storage. It's built by ElectricSQL, whose sync engine, Electric, keeps a local PGlite database in sync with a server-side Postgres, the basis for "local-first" apps that work offline and feel instant. It has found many other uses too: fast, disposable Postgres databases for tests, in-browser SQL playgrounds and demos, and sandboxes for AI agents. It supports Postgres extensions, including [[pgvector]]. It's single-user and single-connection, so it's not a replacement for a real Postgres server.

## Level 1 — What it is (~15 min)

Know what PGlite is, and where it's useful.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/pglite) (~1 min) — Postgres in WASM, in-memory or persisted, and local-first apps with Electric.
- [ ] **~10 min** · Read: [Getting started with PGlite](https://pglite.dev/docs/) (PGlite docs, ~3 min) — installation, the ways to persist data, and the basic API.

## Level 2 — Use it (~25 min)

Run Postgres in the browser and in a test.

- [ ] **~5 min** · **Do:** Open the [PGlite REPL](https://pglite.dev/repl/) and run some SQL in your browser, with nothing installed. Reload the page and check what's persisted.
- [ ] **~20 min** · **Do:** In a Node.js project with tests that need a database, replace the database with an in-memory PGlite created for each test, following the getting-started guide. Done when the tests pass, and you can compare their speed with your usual setup.

## Wrap-up

This plan covers it. The bigger idea behind it is the [[Local-first application]].

## Review the blip

- [ ] **~5 min** · Re-read [PGLite](https://www.thoughtworks.com/radar/platforms/pglite) now that you know the topic.

## Related blips

- **[[WebAssembly]]**: the technology that lets PGlite run PostgreSQL in the browser.
- **[[IndexedDB]]**: the browser storage where PGlite can persist its data.
- **[[Local-first application]]**: the kind of application that PGlite and Electric make possible on PostgreSQL.
- **[[Electric]]**: the sync engine that keeps a local PGlite in sync with a server.
