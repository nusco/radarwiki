- **Blip:** [FastGraphRAG](https://www.thoughtworks.com/radar/languages-and-frameworks/fastgraphrag)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[GraphRAG]], and its exercise with Microsoft's implementation. The exercise needs Python and an LLM API key, and costs a little to run.

---

## Current state (late 2026)

FastGraphRAG is an open-source Python implementation of GraphRAG, released in late 2024 by Circlemind, a small startup. Like Microsoft's GraphRAG, it has an LLM build a knowledge graph from your documents. Its difference is retrieval: it uses Personalized PageRank, an algorithm that ranks the nodes most relevant to a query, to explore only the useful part of the graph, and it updates the graph incrementally as documents arrive. Its authors claim it's several times cheaper than Microsoft's GraphRAG. It got a burst of attention when it came out, but development has slowed: as of late 2026, the repository hasn't changed for about a year. Treat it as an interesting design rather than a maintained tool.

## Level 1 — What it is (~15 min)

Know how FastGraphRAG differs from Microsoft's GraphRAG.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/fastgraphrag) (~1 min) — Personalized PageRank, the graph visualization and incremental updates.
- [ ] **~10 min** · Read: [fast-graphrag](https://github.com/circlemind-ai/fast-graphrag) (README, ~4 min) — the features, the cost comparison with Microsoft's GraphRAG, and the quickstart's few lines of code.

## Level 2 — Compare it (~30 min)

Run FastGraphRAG on the same text as your GraphRAG exercise.

- [ ] **~30 min** · **Do:** Following the README's quickstart, index the same short text you used in the [[GraphRAG]] exercise, with a cheap model. Ask it the same three questions, and compare the answers, the indexing time and the cost with Microsoft's GraphRAG. Done when you can say which one you'd choose for a project, considering that FastGraphRAG is no longer actively developed.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [FastGraphRAG](https://www.thoughtworks.com/radar/languages-and-frameworks/fastgraphrag) now that you know the topic.

## Related blips

- **[[GraphRAG]]**: the technique that FastGraphRAG implements, with a different way to explore the graph.
