- **Blip:** [Apache Paimon](https://www.thoughtworks.com/radar/platforms/apache-paimon)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an open table format is, as covered in [[Apache Iceberg]], and the basics of stream processing.

---

## Current state (late 2026)

Table formats like Iceberg were designed mostly for batch data, where frequent small updates are expensive. Apache Paimon, which started in the Flink community as Flink Table Store, is a lake format built for streaming: it combines a data lake with a log-structured merge-tree (LSM tree), the structure behind many fast databases, so it can absorb a stream of updates and still serve low-latency reads. Primary-key tables and merge engines handle deduplication, partial updates and aggregation in the lake itself. The November 2025 Radar put it in Trial for projects that need one storage layer for both large batch data and real-time updates. It works with Flink and Spark. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Explain why an LSM tree helps a data lake handle streams of updates.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/apache-paimon) (~2 min) — the LSM-based design, primary-key tables and merge engines.
- [ ] **~15 min** · Read: [Log-structured merge-tree](https://en.wikipedia.org/wiki/Log-structured_merge-tree) (Wikipedia, ~5 min for the introduction and "Operations") — the data structure that lets Paimon accept many small writes cheaply and merge them later.

## Level 2 — Try it with Flink (~40 min)

Stream updates into a Paimon table, and query its current state.

- [ ] **~10 min** · Read: [Primary-Key Table](https://paimon.apache.org/docs/master/primary-key-table/) (Paimon docs, ~3 min) — how a primary key and a merge engine decide what happens when the same row arrives twice.
- [ ] **~30 min** · **Do:** Follow the [Flink Quick Start](https://paimon.apache.org/docs/master/flink/quick-start/) (Paimon docs) to create a Paimon table with a primary key and write a stream of changes into it. Query it while the stream runs, and look at how the files on disk grow and get compacted. Done when you can say for which of your pipelines a streaming lake format would replace a separate database or cache.

## Wrap-up

This plan covers it for a generalist. Paimon's main alternatives for streaming updates in a lakehouse are Apache Hudi and Iceberg with frequent commits.

## Review the blip

- [ ] **~5 min** · Re-read [Apache Paimon](https://www.thoughtworks.com/radar/platforms/apache-paimon) now that you know the topic.

## Related blips

- **[[Lakehouse architecture]]**: the architecture that Paimon is designed for, with streaming updates.
- **[[Apache Flink]]**: the stream processing engine Paimon grew out of, and works with most closely.
- **[[Apache Spark]]**: the other main engine Paimon integrates with, for batch processing.
