- **Blip:** [GraphQL for data products](https://www.thoughtworks.com/radar/techniques/graphql-for-data-products)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Data product thinking]], and assumes that you know what [[GraphQL]] is.

---

## Current state (late 2026)

In a data mesh, each data product exposes its data through one or more "output ports": SQL tables, files, event streams or APIs. This technique uses GraphQL as one of those ports, so that consumers can discover the data's shape and relationships from the schema, and fetch exactly what they need with familiar client tools. Tools like [[Hasura GraphQL engine]] generate such an API from a database. The Radar's teams used it especially for "talk to data" applications, where an LLM writes GraphQL queries from a user's question, guided by the schema. That second use grew into a blip of its own in 2026, [[GraphQL as data access pattern for LLMs]], which is where most of the attention has gone since.

## Level 1 — What it is (~35 min)

Know why GraphQL suits a data product's output port.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/graphql-for-data-products) (~1 min) — GraphQL as an output port, schema discovery, and the talk-to-data use case.
- [ ] **~30 min** · Read: [GraphQL for data products](https://hasura.io/blog/graphql-for-data-products) (Sanjeev Mohan, Hasura blog, ~12 min) — a data analyst's argument for GraphQL as the standard access layer for data products, and how it fits next to SQL and REST. It's published by a GraphQL vendor, so weigh the claims.

## Level 2 — Design a port (~20 min)

Sketch a GraphQL output port for a data product.

- [ ] **~20 min** · **Do:** Take one of the data products you designed in the [[Data product thinking]] exercise, or one you know. Write the GraphQL schema of its output port: the types, their relationships, and the queries consumers would need, with descriptions on each field. Then write two queries that real consumers would run. Done when someone who doesn't know the data could understand it from the schema alone, and you can say which consumers would still prefer SQL.

## Wrap-up

This plan covers it. Letting LLMs query data through GraphQL is covered in [[GraphQL as data access pattern for LLMs]].

## Review the blip

- [ ] **~5 min** · Re-read [GraphQL for data products](https://www.thoughtworks.com/radar/techniques/graphql-for-data-products) now that you know the topic.

## Related blips

- **[[GraphQL]]**: the API protocol used as the output port, with a unified API layer over complex data.
