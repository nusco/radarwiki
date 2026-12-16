- **Blip:** [Vespa](https://www.thoughtworks.com/radar/platforms/vespa)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Retrieval-augmented generation (RAG)]], and assumes that you know the difference between keyword and vector search. The exercise needs Docker and a few GB of memory.

---

## Current state (late 2026)

Vespa is an open-source platform for search, recommendation and ranking at large scale. It started at Yahoo, where it powered search and personalization for decades, was open-sourced in 2017, and was spun out as an independent company, Vespa.ai, in 2023. Unlike most vector databases, it's a full search engine: it combines keyword search, vector search and structured filtering in one query, supports several vectors per document, and runs ranking in multiple phases, from cheap to expensive models, close to the data. That makes it powerful for demanding retrieval, such as hybrid search in large RAG systems, at the cost of a steeper learning curve than simpler stores like [[Qdrant]] or [[pgvector]]. Elasticsearch and OpenSearch are its closest competitors.

## Level 1 — What it is (~25 min)

Know what Vespa does beyond a vector database.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/vespa) (~1 min) — hybrid search, metadata filtering, multi-phase ranking and multiple vectors per document.
- [ ] **~20 min** · Read: [Vespa Overview](https://docs.vespa.ai/en/learn/overview.html) (Vespa docs, ~8 min) — the main concepts: applications, schemas, queries and ranking, and how a query is executed across nodes.

## Level 2 — Hybrid search (~1 hour)

Build a small hybrid search, and see how ranking combines the signals.

- [ ] **~1 hour** · **Do:** Work through the [Hybrid Text Search Tutorial](https://docs.vespa.ai/en/learn/tutorials/hybrid-search.html) (Vespa docs), which runs Vespa locally and compares keyword, vector and hybrid ranking on a public dataset. Done when you can explain how the rank profile combines the two kinds of scores, and when hybrid ranking beat either one alone.

## Wrap-up

This plan covers it for a generalist. Vespa is a deep platform: if you adopt it, its docs on ranking and on scaling are the next step.

## Review the blip

- [ ] **~5 min** · Re-read [Vespa](https://www.thoughtworks.com/radar/platforms/vespa) now that you know the topic.

## Related blips

- **[[Elasticsearch Relevance Engine]]**: another search engine that combines keyword and vector search for RAG.
- **[[Qdrant]]**: a simpler, dedicated vector database.
