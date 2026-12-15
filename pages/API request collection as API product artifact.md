- **Blip:** [API request collection as API product artifact](https://www.thoughtworks.com/radar/techniques/api-request-collection-as-api-product-artifact)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've built or used an HTTP API, and that you've sent requests with an API client like Postman, Bruno or Insomnia.

---

## Current state (late 2026)

An API request collection is a set of ready-made, runnable requests for an API, with authentication and example data already filled in. Public API providers have shared Postman collections for years. The blip's point is to treat the collection as part of the product, designed to walk a developer through the API's main workflows, and kept in the repository and released with the API so it never goes stale. That has become easier as Git-friendly clients like Bruno store collections as plain-text files. The blip hasn't come back since April 2025, but the practice is unchanged.

## Level 1 — What it is (~20 min)

Know why a collection belongs with the API, and what it does for its users.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/api-request-collection-as-api-product-artifact) (~1 min) — the gap that OpenAPI specs leave, and the advice to store collections in the repository.
- [ ] **~15 min** · Read: [Improve your time to first API call by 20x](https://blog.postman.com/improve-your-time-to-first-api-call-by-20x/) (Joyce, Postman blog, Apr 2023, ~5 min) — a short experiment that measures how much faster developers make their first successful call with a collection than with docs alone. It's from a vendor, but the measure, time to first call, is the reason the technique matters.

## Level 2 — Build one (~40 min)

Design a collection that guides a new developer through an API, and keep it in the repository.

- [ ] **~40 min** · **Do:** Pick an API you work on, or a public one you know. Using [Bruno](https://docs.usebruno.com/introduction/quick-start) (Bruno docs), create a collection in the API's repository, or in a new one. Organize it as two or three workflows in the order a new user would follow them (for example, "authenticate, create an order, check its status"), with environment variables for the base URL and credentials, and a short description on each request. Keep secrets out of the committed files. Then run the collection from the command line with the [Bruno CLI](https://docs.usebruno.com/bru-cli/overview) (Bruno docs), as a release pipeline would. Done when a colleague could clone the repository and make a successful call in a few minutes, without reading other docs.

## Wrap-up

This plan covers it. The broader idea behind it is [[APIs as a product]].

## Review the blip

- [ ] **~5 min** · Re-read [API request collection as API product artifact](https://www.thoughtworks.com/radar/techniques/api-request-collection-as-api-product-artifact) now that you know the topic.

## Related blips

- **[[APIs as a product]]**: the approach this technique serves, putting developer experience first.
- **[[Swagger]]**: OpenAPI specs document an API's interface, but collections make onboarding easier.
- **[[Postman]]**: one of the API clients that make collections practical.
- **[[Bruno]]**: an API client whose plain-text collections live in the repository.
- **[[Insomnia]]**: another API client for building collections.
