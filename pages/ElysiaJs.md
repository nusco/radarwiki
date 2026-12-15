- **Blip:** [ElysiaJs](https://www.thoughtworks.com/radar/languages-and-frameworks/elysiajs)
- **Time:** ~55 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know TypeScript, and that you've built an HTTP API with a framework like Express. The exercise needs [[Bun]].

---

## Current state (late 2026)

ElysiaJS is an open-source TypeScript web framework, started in 2022 and designed first for the Bun runtime, though it also runs on Node.js, Deno and others. Its selling points are speed and types. It's among the fastest JavaScript frameworks in benchmarks when it runs on Bun, and it infers types all the way through: a route's validation schema types its handler, and its Eden client gives the front end a typed client for the API with no code generation, much like tRPC, but with ordinary REST routes and OpenAPI documentation. It has a growing community, and it's on a stable 1.x line, with frequent releases. For type-safe APIs, it competes with [[oRPC]] and tRPC, which work with any framework.

## Level 1 — What it is (~20 min)

Know what Elysia's end-to-end type safety looks like.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/elysiajs) (~1 min) — type safety without imposing an API style, performance on Bun, and the fit for backends for frontends.
- [ ] **~15 min** · Read: [At glance](https://elysiajs.com/at-glance) (Elysia docs, ~6 min) — a quick tour: routes, schema validation that types the handlers, OpenAPI generation, and end-to-end type safety.

## Level 2 — Build a typed API (~35 min)

Build a small API, and call it from a typed client.

- [ ] **~35 min** · **Do:** Following [Quick Start](https://elysiajs.com/quick-start) (Elysia docs), create an Elysia app on Bun with two routes, one that validates a JSON body with a schema. Then call it from a separate TypeScript file with the [Eden](https://elysiajs.com/eden/overview) (Elysia docs) client, and change a field in the route's schema to see the client fail to compile. Done when you have a typed client with no generated code, and you can say how this compares with how your front end calls your back end today.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [ElysiaJs](https://www.thoughtworks.com/radar/languages-and-frameworks/elysiajs) now that you know the topic.

## Related blips

- **[[bUnit]]**: the Radar lists it as related, but neither blip mentions the other: bUnit is a testing library for .NET's Blazor. It's probably a mix-up with [[Bun]], the runtime ElysiaJS is designed for.
- **[[BFF - Backend for frontends]]**: the pattern where the blip suggests ElysiaJS is especially worth considering.
