- **Blip:** [Graphiti](https://www.thoughtworks.com/radar/platforms/graphiti)
- **Time:** ~1 hour 25 minutes
- **Radar edition:** April 2025 and April 2026
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know how [[Retrieval-augmented generation (RAG)]] works.

---

## Current state (late 2026)

Graphiti is the open-source engine behind Zep, a memory service for AI agents, released in 2024. Instead of storing chunks in a vector database, it builds a knowledge graph from *episodes* (messages, documents, events) and records when each fact became true and when it stopped being true, so an agent can tell current facts from outdated ones. The Radar put it in Assess in April 2025 and in Trial in April 2026, after peer-reviewed benchmarks and a first-class MCP server that lets any MCP-compatible agent use it as memory. It's still before version 1.0, and each write costs LLM calls to extract entities and facts. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what a temporal knowledge graph adds to agent memory.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/graphiti) (~3 min for both versions) — episodes, bi-temporal validity on edges, incremental updates, and hybrid retrieval without LLM calls at query time.
- [ ] **~15 min** · Read: [Graphiti: Knowledge graph memory for an agentic world](https://neo4j.com/blog/developer/graphiti-knowledge-graph-memory/) (Daniel Chalef, Neo4j blog, Mar 2025, 5 min) — the founder of Zep explains why agents need a memory that changes over time, and how Graphiti builds it.

## Level 2 — The evidence (~25 min)

See how Graphiti is designed, and what the benchmarks claim.

- [ ] **~25 min** · Read: [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://arxiv.org/abs/2501.13956) (Preston Rasmussen, Pavlo Paliychuk, Travis Beauvais, Jack Ryan and Daniel Chalef, Jan 2025, ~5 min for the abstract and introduction) — the paper the blip cites for its accuracy and latency numbers. Read the abstract and the introduction, and look at the architecture diagram in the full text. Note that the benchmarks are run by the authors.

## Level 3 — Try it (~40 min)

Watch a fact change, and see the graph invalidate the old one.

- [ ] **~40 min** · **Do:** Follow the [Quick Start](https://help.getzep.com/graphiti/getting-started/quick-start) (Graphiti docs) to run Graphiti with a graph database. Add a few episodes in which a fact changes, like "Alice works at Acme" and later "Alice joined Globex". Search the graph, and check that the old fact is marked as no longer valid rather than deleted. Alternatively, connect the [MCP server](https://github.com/getzep/graphiti/tree/main/mcp_server) to your coding agent and use it as memory for a few sessions. Note how many LLM calls each write takes.

## Wrap-up

This plan covers it. Modeling decisions and their reasons as a graph, a related idea, is covered in [[Context graph]].

## Review the blip

- [ ] **~5 min** · Re-read [Graphiti](https://www.thoughtworks.com/radar/platforms/graphiti) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: flat vector stores in RAG pipelines can't track how facts change, which is what Graphiti adds.
- **[[GraphRAG]]**: builds graphs in batch from static documents, while Graphiti updates its graph incrementally.
- **[[Model Context Protocol (MCP)]]**: Graphiti's MCP server lets agents attach temporal memory with little integration work.
