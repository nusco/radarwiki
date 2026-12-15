- **Blip:** [VectorChord](https://www.thoughtworks.com/radar/platforms/vectorchord)
- **Time:** ~55 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know PostgreSQL and what vector search is, ideally with [[pgvector]]. The exercise needs Docker.

---

## Current state (late 2026)

VectorChord is an open-source PostgreSQL extension for vector search, the successor of pgvecto.rs from the same team. It works with pgvector's data types, but replaces its indexes with a different design: an IVF index (vectors grouped into clusters) with RaBitQ quantization, which compresses vectors so that most of the search runs on small approximations and only the best candidates are checked in full. The result is cheap storage on disk and fast index builds, and its makers claim that it scales to a billion vectors on one machine. It reached version 1.0 in 2025, and it's actively developed. It competes with pgvector itself, which keeps improving, and with dedicated vector databases.

## Level 1 — What it is (~20 min)

Know how VectorChord differs from pgvector.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/vectorchord) (~1 min) — pgvector compatibility, IVF indexing and RaBitQ quantization.
- [ ] **~15 min** · Read: [VectorChord](https://github.com/supervc-stack/VectorChord) (README, ~5 min) — the features and the cost claims, with links to the benchmarks behind them. They come from the makers, so treat them as claims.

## Level 2 — Try it (~35 min)

Build a VectorChord index, and compare it with pgvector's.

- [ ] **~35 min** · **Do:** Start Postgres with VectorChord using the Docker image in the README's Quick Start. Create a table with a `vector` column, fill it with a few hundred thousand random vectors using `generate_series`, and build a VectorChord index on it, then a pgvector HNSW index on a copy. Compare the build times, the index sizes and the time of a nearest-neighbor query. Done when you can say which index you'd choose for that dataset, and why.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [VectorChord](https://www.thoughtworks.com/radar/platforms/vectorchord) now that you know the topic.

## Related blips

- **[[pgvector]]**: the PostgreSQL extension whose data types VectorChord is compatible with.
