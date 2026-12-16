- **Blip:** [TypeScript OpenAPI](https://www.thoughtworks.com/radar/tools/typescript-openapi)
- **Time:** ~50 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've built an HTTP API in TypeScript with Express or a similar framework, and that you know what an OpenAPI spec is.

---

## Current state (late 2026)

TypeScript OpenAPI, usually called tsoa, is an open-source library that generates OpenAPI specs and route registration code from TypeScript controllers. Your controller classes and their types, with a few decorators, are the single source of truth, so the spec can't drift from the code. It works with Express, Koa and Hapi. It's a mature, steadily maintained project, with a version 7 in the works. The "code-first" approach it represents now has several competitors in TypeScript: NestJS generates OpenAPI from its own decorators, and libraries like Zod-based ones and [[oRPC]] derive specs from runtime schemas instead of TypeScript types.

## Level 1 — What it is (~10 min)

Know what tsoa generates, and from what.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/typescript-openapi) (~1 min) — code-first specs, TypeScript as the source of truth, and the supported frameworks.
- [ ] **~5 min** · Skim: [tsoa](https://github.com/lukeautry/tsoa) (README) — the goals and philosophy, and an example controller.

## Level 2 — Generate a spec (~35 min)

Build an API whose spec comes from the code.

- [ ] **~35 min** · **Do:** Follow [Getting started](https://tsoa-community.github.io/docs/getting-started.html) (tsoa docs) to build a small Express API with a controller, a model and validation. Generate the OpenAPI spec and the routes, and open the spec in a viewer such as Swagger UI. Then add a field to the model and regenerate. Done when the spec updates without you touching it, and you can say whether you'd prefer code-first or spec-first for your next API.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [TypeScript OpenAPI](https://www.thoughtworks.com/radar/tools/typescript-openapi) now that you know the topic.

## Related blips

- **[[Swagger]]**: the tooling that tsoa is an alternative to for generating OpenAPI specs.
