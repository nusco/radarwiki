- **Blip:** [Text to SQL](https://www.thoughtworks.com/radar/techniques/text-to-sql)
- **Time:** ~55 minutes
- **Radar edition:** April 2024 and November 2025
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know SQL, and what an LLM is.

---

## Current state (late 2026)

Letting people ask questions of a database in plain language is an old dream, and LLMs seemed to make it real: give a model the schema, and it writes the query. The Radar put text to SQL in Trial in April 2024, then on Hold (currently Caution) in November 2025 for unsupervised use: models hallucinate when they don't understand the schema or the business rules behind it, the results are hard to audit, and a wrong query can even modify data. Generated SQL is fine with human review. For agents that answer business questions, the Radar recommends a governed layer in between: a semantic layer, GraphQL or MCP. It isn't in the 2026 Radars.

## Level 1 — Why it fails (~30 min)

Explain why a schema isn't enough for a model to answer business questions correctly.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/text-to-sql) (~3 min for both versions) — read April 2024 for the original optimism, then November 2025 for why it moved to Hold.
- [ ] **~20 min** · Read: [A Darker Truth](https://davidsj.substack.com/p/a-darker-truth) (David Jayatillake, Mar 2024, ~7 min) — linked by the blip. A data practitioner on why text to SQL fails: the meaning of the data lives outside the schema. He founded a company built on a semantic layer instead, so he has a stake, but the argument stands on its own.

## Level 2 — See it fail, safely (~25 min)

Test text to SQL on a real schema, and find where it goes wrong.

- [ ] **~25 min** · **Do:** Using a read-only copy of a database you know, give an LLM the schema and ask five business questions, including two that depend on rules not visible in the schema, like how refunds or test accounts are counted. Run the queries and check the answers by hand. Done when you've found which questions it got wrong, and why.

## Wrap-up

This plan covers it. The safer alternatives the blip recommends have their own plans: [[Semantic layer]] and [[GraphQL as data access pattern for LLMs]].

## Review the blip

- [ ] **~5 min** · Re-read [Text to SQL](https://www.thoughtworks.com/radar/techniques/text-to-sql) now that you know the topic.

## Related blips

- **[[dbt]]**: its semantic layer is one of the governed alternatives the blip recommends.
- **[[Model Context Protocol (MCP)]]**: another way to give agents controlled access to data instead of raw SQL.
