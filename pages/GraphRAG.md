- **Blip:** [GraphRAG](https://www.thoughtworks.com/radar/techniques/graphrag)
- **Time:** ~2 hours
- **Radar edition:** April 2025
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know how [[Retrieval-augmented generation (RAG)]] works, with embeddings and a vector store. The exercise needs an API key for an LLM provider, and costs a little to run.

---

## Current state (late 2026)

Microsoft Research introduced GraphRAG in 2024: an LLM reads a set of documents, extracts entities and relationships into a knowledge graph, and summarizes clusters of related entities. At query time, the graph helps find context that plain vector search misses, and it can answer "global" questions about a whole corpus, like "what are the main themes here?". It's open source, and graph database vendors like Neo4j built their own GraphRAG libraries. Its weak point is cost, because building the graph takes many LLM calls, and Microsoft's LazyGraphRAG variant was a response to that. The name now also covers a broader pattern of RAG guided by any graph, such as a graph of a codebase. Graph-based agent memory, like [[Graphiti]] and [[Context graph]], has taken the idea further.

## Level 1 — What it is (~35 min)

Know what GraphRAG adds to plain RAG, and when it helps.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/graphrag) (~1 min) — the two steps, and the codebase variant.
- [ ] **~30 min** · Read: [GraphRAG: Unlocking LLM discovery on narrative private data](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/) (Jonathan Larson and Steven Truitt, Microsoft Research, 2024, ~10 min) — the article that the blip links. It compares answers from plain RAG and GraphRAG on the same questions, so you can see where the graph helps.

## Level 2 — Run it (~1 hour)

Build a knowledge graph from a document, and compare the kinds of queries.

- [ ] **~1 hour** · **Do:** Follow [Getting Started](https://microsoft.github.io/graphrag/get_started/) (GraphRAG docs) to index a short text, such as the book the guide suggests, with a cheap model. Look at the entities and communities that the indexer produced. Then ask the same three questions with global search, with local search, and to a chat model with the plain text: one about a detail, one about a relationship between characters, one about the main themes. Done when you can say which kind of question each approach answers best, and roughly what the indexing cost.

## Level 3 — Is it worth it? (~30 min)

Weigh GraphRAG's quality against its cost.

- [ ] **~30 min** · Read: [LazyGraphRAG: Setting a new standard for quality and cost](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/) (Darren Edge, Ha Trinh and Jonathan Larson, Microsoft Research, 2024, ~10 min) — why full GraphRAG is expensive to index, and how deferring LLM work to query time changes the trade-off. Skim the benchmark charts.

## If you have extra time

- [ ] **~45 min** · Read: [From Local to Global: A GraphRAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130) (Darren Edge et al., Microsoft, Apr 2024, rev. Feb 2025, ~15 min for these sections) — the paper behind GraphRAG. Read the abstract, the introduction and the description of the pipeline in the [full text](https://arxiv.org/html/2404.16130v2).

## Wrap-up

This plan covers it for a generalist. Building the graph from a codebase instead of documents is covered in [[Using GenAI to understand legacy codebases]].

The blip mentions Neo4j's GraphRAG Python package. I used Microsoft's implementation instead, because it's the one the original articles describe. If you already use [[Neo4J]], its package is the natural choice.

## Review the blip

- [ ] **~5 min** · Re-read [GraphRAG](https://www.thoughtworks.com/radar/techniques/graphrag) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: GraphRAG extends RAG by following a knowledge graph to find more related context.
- **[[Using GenAI to understand legacy codebases]]**: applies the same idea to code, with a graph built from syntax trees and dependencies.
- **[[Graphiti]]**: fits a broader interpretation of GraphRAG, with a graph that's updated as new information arrives.
