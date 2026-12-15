- **Blip:** [Hasura GraphQL engine](https://www.thoughtworks.com/radar/languages-and-frameworks/hasura-graphql-engine)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what [[GraphQL]] is, and the basics of PostgreSQL. The exercise needs Docker.

---

## Current state (late 2026)

The Hasura GraphQL engine, open-sourced in 2018, generates a GraphQL API from your database: point it at PostgreSQL (or other sources), and you get queries, mutations and real-time subscriptions with fine-grained, row-level permissions, without writing resolvers. It was one of the most popular ways to get a GraphQL API quickly. Hasura then built a second generation, Hasura DDN (version 3), a managed "data delivery network" that composes many sources into one API. After the blip, the company's focus moved to AI: its new product, PromptQL, lets LLMs query data more reliably, and Hasura calls it ["the spiritual successor to GraphQL"](https://hasura.io/blog/from-graphql-to-promptql-a-new-chapter-begins). The open-source engine (version 2) and DDN are still maintained, but they're no longer where the company's attention is.

## Level 1 — What it is (~15 min)

Know what Hasura generates, and where it fits.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/hasura-graphql-engine) (~1 min) — instant GraphQL APIs, server-side aggregation, data products, the caution on federation, and PromptQL.
- [ ] **~10 min** · Skim: [Hasura GraphQL engine](https://github.com/hasura/graphql-engine) (README) — the features of the open-source engine, and the demos.

## Level 2 — Generate an API (~45 min)

Get a GraphQL API with permissions from a database, without writing a server.

- [ ] **~45 min** · **Do:** Follow [Quickstart with Docker](https://hasura.io/docs/2.0/getting-started/docker-simple/) (Hasura docs) to run the open-source engine with Postgres. Create two related tables, such as authors and articles, and query them together in the console. Then add a permission rule so that a "user" role sees only its own rows, and test it by sending the role in a request header. Done when you have an API that enforces the rule, and you can say what you'd have had to write by hand without Hasura.

## Wrap-up

This plan covers it. The idea behind PromptQL, giving LLMs structured access to data, is covered in [[GraphQL as data access pattern for LLMs]].

## Review the blip

- [ ] **~5 min** · Re-read [Hasura GraphQL engine](https://www.thoughtworks.com/radar/languages-and-frameworks/hasura-graphql-engine) now that you know the topic.

## Related blips

- **[[GraphQL]]**: the query language whose APIs Hasura generates from your data sources.
- **[[GraphQL for server-side resource aggregation]]**: a use the Radar's teams found Hasura easy for.
- **[[GraphQL for data products]]**: Hasura has been applied in multiple data product projects.
- **[[Apollo Federation]]**: the reason the Radar stays cautious about Hasura's federated queries.
