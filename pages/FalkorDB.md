- **Blip:** [FalkorDB](https://www.thoughtworks.com/radar/platforms/falkordb)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a graph database is.

---

## Current state (late 2026)

FalkorDB is an open-source graph database that runs on Redis and speaks Cypher, the query language popularized by Neo4j. Under the hood it stores graphs as sparse matrices and answers queries with linear algebra (GraphBLAS), which makes it fast and light to run. It markets itself mostly as a store for knowledge graphs behind AI applications, and it's one of the backends supported by [[Graphiti]]. The April 2026 Radar put it in Assess: a promising architecture and an approachable developer model, but teams should check how it scales and how mature its tooling is before relying on it. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Explain what makes FalkorDB lightweight, and who it's for.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/falkordb) (~1 min) — graph capabilities without a heavyweight platform, and what to validate before adopting it.
- [ ] **~10 min** · Skim: [FalkorDB](https://github.com/FalkorDB/FalkorDB) (README) — the sparse-matrix design, Cypher support, and the focus on knowledge graphs for LLMs.

## Level 2 — Try it (~30 min)

Run FalkorDB, and model a small graph with Cypher.

- [ ] **~30 min** · **Do:** Follow [Getting Started with FalkorDB](https://docs.falkordb.com/getting-started) (FalkorDB docs) to start it with Docker and connect from a language you know. Model a small graph from your own domain, like services and the teams that own them, with a few dozen nodes. Write two Cypher queries that would be awkward in SQL, like "which teams depend, directly or not, on this service?". Done when you can say whether a graph database is worth adding for that use.

## Wrap-up

This plan covers it for a generalist. If you already run Redis, FalkorDB is cheap to try. For large graphs, compare it with Neo4j before committing.

## Review the blip

- [ ] **~5 min** · Re-read [FalkorDB](https://www.thoughtworks.com/radar/platforms/falkordb) now that you know the topic.

## Related blips

- **[[Graphiti]]**: a temporal knowledge graph engine that supports FalkorDB as a lighter alternative to Neo4j.
