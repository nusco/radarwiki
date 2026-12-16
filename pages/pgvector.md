- **Blip:** [pgvector](https://www.thoughtworks.com/radar/tools/pgvector)
- **Time:** ~1 hour
- **Radar edition:** September 2023 and October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know SQL and PostgreSQL, and what embeddings are, for example from [[Retrieval-augmented generation (RAG)]]. The exercise needs Docker and an embeddings API.

---

## Current state (late 2026)

pgvector is an open-source PostgreSQL extension, created by Andrew Kane in 2021, that adds a vector column type and similarity search, so you can store embeddings next to your ordinary data and query both with SQL. With the RAG boom, it became the default choice for teams that already run Postgres, and every major cloud's managed Postgres now offers it, as do platforms like [[Supabase]]. It supports approximate nearest-neighbor indexes, HNSW and IVFFlat, and has kept improving on performance and filtering. It reached version 1.0 in December 2026. Dedicated vector databases still win at very large scale or with advanced features, and newer Postgres extensions like [[VectorChord]] compete on cost and speed, but for most applications "just use Postgres" holds.

## Level 1 — What it is (~10 min)

Know what pgvector adds to Postgres.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/pgvector) (~2 min) — read both versions: vectors next to structured data, and the robustness of Postgres.
- [ ] **~5 min** · Skim: [pgvector](https://github.com/pgvector/pgvector) (README) — the operators, the index types, and the section on filtering.

## Level 2 — Search with it (~45 min)

Store embeddings in Postgres, and combine similarity search with ordinary SQL.

- [ ] **~45 min** · **Do:** Run Postgres with pgvector in Docker, following the README's installation section. Create a table of a few hundred short texts with a category column, such as article titles or support tickets, and fill an `embedding` column using an embeddings API. Write a query that finds the five texts most similar to a question, then one that does the same within a single category. Add an HNSW index and compare the query plans before and after. Done when your filtered similarity search works, and you can explain what the index changed.

## Wrap-up

This plan covers it. A faster, cheaper index for large datasets is covered in [[VectorChord]].

## Review the blip

- [ ] **~5 min** · Re-read [pgvector](https://www.thoughtworks.com/radar/tools/pgvector) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: the pattern that made storing and searching embeddings common.
- **[[VectorChord]]**: a newer PostgreSQL extension for vector search, compatible with pgvector's types.
