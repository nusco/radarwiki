- **Blip:** [PageIndex](https://www.thoughtworks.com/radar/tools/pageindex)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know how [[Retrieval-augmented generation (RAG)]] works with embeddings and a vector database.

---

## Current state (late 2026)

Classic RAG cuts documents into chunks, turns them into vectors, and retrieves the chunks most similar to a question, which loses the document's structure and doesn't explain why a chunk was chosen. In 2025, the startup VectifyAI open-sourced PageIndex, which takes another route: it builds a table of contents of a long document, and lets an LLM navigate it the way a person would, section by section. The approach became known as "vectorless" RAG. The April 2026 Radar put it in Assess for documents whose meaning depends on structure, like financial reports and legal texts, and warned that every retrieval now involves LLM calls, which adds latency and cost. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Explain how reasoning-based retrieval differs from vector search, and when it helps.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/pageindex) (~1 min) — the tree index, the reasoning trace, the documents it suits, and the trade-off in latency and cost.
- [ ] **~20 min** · Read: [PageIndex: Next-Generation Vectorless, Reasoning-based RAG](https://pageindex.ai/blog/pageindex-intro) (Yu Tang, PageIndex, Sep 2025, ~7 min) — the creators' explanation of the idea: why similarity isn't relevance, and how an LLM searches a tree of sections. It's written by the vendor, so read it for the mechanism rather than the claims.

## Level 2 — Weigh it (~40 min)

Hear the objections, and try it on a document of your own.

- [ ] **~10 min** · Skim: [Show HN: PageIndex – Vectorless RAG](https://news.ycombinator.com/item?id=45036944) (Hacker News) — the discussion when PageIndex was launched. Look for the objections: latency, cost, and how it scales beyond a handful of documents.
- [ ] **~30 min** · **Do:** Pick a long, well-structured document, like an annual report or a contract. Run PageIndex on it, with the open-source code from its [repository](https://github.com/VectifyAI/PageIndex) or its hosted app, and look at the tree it builds. Ask three questions whose answers depend on the structure, like a figure from a specific section. Note how long each answer takes, and whether the reasoning trace explains the choice. Done when you can say for which of your documents you'd pick this over vector search.

## Wrap-up

This plan covers it. Reasoning-based retrieval is one of several answers to the limits of chunk-and-embed RAG, and it pays off on a few long, structured documents rather than on large collections.

## Review the blip

- [ ] **~5 min** · Re-read [PageIndex](https://www.thoughtworks.com/radar/tools/pageindex) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: the technique that PageIndex implements without vectors.
