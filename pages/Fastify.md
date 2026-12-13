- **Blip:** [Fastify](https://www.thoughtworks.com/radar/languages-and-frameworks/fastify)
- **Time:** ~1 hour
- **Radar edition:** October 2020 and November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know [[Node.js]], and have built a web API with a framework like Express.

---

## Current state (late 2026)

Express has been the default Node.js web framework for over a decade, but it changed little for years and has no built-in validation or schemas. Fastify, an OpenJS Foundation project, is a minimal, fast alternative: routes declare JSON schemas that validate requests and speed up serializing responses, everything else comes from a plugin system with clear encapsulation, and TypeScript is well supported. The Radar put it in Trial in 2020 and moved it to Adopt in November 2025, noting no significant downsides compared with Express, plus measurable performance gains. Newer TypeScript-first frameworks like Hono and Elysia compete for the same space. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what Fastify offers over Express.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/fastify) (~2 min for both versions) — parsing, validation, serialization and plugins, and the comparison with Express.
- [ ] **~10 min** · Skim: [Fastify](https://fastify.dev/) (project site) — the core features, and the benchmark against other Node.js frameworks.

## Level 2 — Build an API (~45 min)

Write a small API with schemas and plugins.

- [ ] **~45 min** · **Do:** Follow [Getting Started](https://fastify.dev/docs/latest/Guides/Getting-Started/) (Fastify docs) to build a small API. Add a JSON schema to one route, send it invalid input and look at the error, then move a group of routes into a [plugin](https://fastify.dev/docs/latest/Reference/Plugins/). If you have an Express API, port one endpoint to compare. Done when you can say what you'd gain, and lose, by switching.

## Wrap-up

This plan covers it. Adding end-to-end type safety on top of Fastify is covered in [[oRPC]].

## Review the blip

- [ ] **~5 min** · Re-read [Fastify](https://www.thoughtworks.com/radar/languages-and-frameworks/fastify) now that you know the topic.

## Related blips

- **[[Node.js]]**: the runtime that Fastify is a web framework for.
