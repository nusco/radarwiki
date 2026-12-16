- **Blip:** [Qdrant](https://www.thoughtworks.com/radar/platforms/qdrant)
- **Time:** ~1 hour
- **Radar edition:** April 2024 and October 2024
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Retrieval-augmented generation (RAG)]], and assumes that you can write a little Python. The exercise needs Docker.

---

## Current state (late 2026)

Qdrant is an open-source vector database written in [[Rust]], from a Berlin-based company of the same name that also runs a managed cloud. It stores vectors together with a JSON "payload" per point, and combines similarity search with filtering on that payload efficiently, which matters for real applications where a search is always restricted to a user, a tenant or a date range. It supports dense and sparse vectors, hybrid search, multi-vector models like [[ColPali]], quantization to save memory, and multitenancy. It's one of the most popular dedicated vector databases, next to Weaviate, Milvus and Pinecone, with [[pgvector]] as the default alternative when your data already lives in PostgreSQL. It's actively developed, with frequent releases.

## Level 1 — What it is (~15 min)

Know how Qdrant organizes and searches vectors.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/qdrant) (~2 min) — read both versions: open-source embedding models, and multitenancy with separate collections.
- [ ] **~10 min** · Skim: [Overview](https://qdrant.tech/documentation/overview/) (Qdrant docs) — collections, points, payloads, and the kinds of search it supports.

## Level 2 — Search with filters (~40 min)

Store embeddings with metadata, and combine similarity with filters.

- [ ] **~40 min** · **Do:** Follow the [Local Quickstart](https://qdrant.tech/documentation/quickstart/) (Qdrant docs) to run Qdrant in Docker and search a small collection. Then load a few hundred texts of your own with embeddings and a payload with two fields, such as a category and a date, and run a search filtered on both. Done when your filtered search returns the right results, and you can say what Qdrant gives you that [[pgvector]] wouldn't for this case.

## Wrap-up

This plan covers it. If your data already lives in PostgreSQL, compare with [[pgvector]] before adding a separate database.

## Review the blip

- [ ] **~5 min** · Re-read [Qdrant](https://www.thoughtworks.com/radar/platforms/qdrant) now that you know the topic.

## Related blips

- **[[Rust]]**: the language Qdrant is written in.
