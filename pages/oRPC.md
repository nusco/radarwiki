- **Blip:** [oRPC](https://www.thoughtworks.com/radar/tools/orpc)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you write TypeScript APIs on Node.js.

---

## Current state (late 2026)

TypeScript teams want types that flow from the server to the client, so that a changed field breaks the build instead of production. tRPC popularized this, but its APIs aren't plain REST, which makes life harder for clients in other languages. oRPC gives the same end-to-end type safety while generating a standard OpenAPI specification, and it plugs into existing frameworks like Express, Fastify, Hono and Next.js instead of requiring a new one. The November 2025 Radar put it in Assess, as a way to add type safety to existing APIs without a big refactor. It's a young project, maintained by a small team. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Know what oRPC adds compared with tRPC, and with plain REST.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/orpc) (~1 min) — type safety with OpenAPI, and integration with existing frameworks.
- [ ] **~15 min** · Read: [oRPC vs tRPC vs Hono](https://orpc.dev/docs/comparison) (oRPC docs, ~7 min) — a feature-by-feature comparison. It's written by oRPC's authors, so read it for the differences, not the verdict.

## Level 2 — Try it (~30 min)

Define a typed procedure, call it from a client, and publish its OpenAPI specification.

- [ ] **~30 min** · **Do:** Follow [Getting Started](https://orpc.dev/docs/getting-started) (oRPC docs) to define a couple of procedures with input validation, mount them in a framework you use, and call them from a typed client. Change a field on the server and watch the client fail to compile. Then generate the [OpenAPI specification](https://orpc.dev/docs/openapi/specification) and open it in a viewer. Done when you can say whether you'd add it to an existing API.

## Wrap-up

This plan covers it. A Node.js framework it works with is covered in [[Fastify]].

## Review the blip

- [ ] **~5 min** · Re-read [oRPC](https://www.thoughtworks.com/radar/tools/orpc) now that you know the topic.

## Related blips

- **[[ElysiaJs]]**: a TypeScript framework with end-to-end type safety, which requires adopting the framework itself.
- **[[Fastify]]**: a Node.js framework that oRPC integrates with.
- **[[Next.js]]**: another framework oRPC can be added to.
