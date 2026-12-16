- **Blip:** [FoundationDB](https://www.thoughtworks.com/radar/platforms/foundationdb)
- **Time:** ~1 hour 50 minutes
- **Radar edition:** November 2019 and October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what a distributed database is, and what transactions guarantee.

---

## Current state (late 2026)

FoundationDB is a distributed key-value store with strictly serializable transactions across the whole cluster, a guarantee most distributed databases give up for speed. Richer data models, such as documents or records, are built as "layers" on top of it. A startup built it, Apple bought the company in 2015 and open-sourced the database in 2018, and Apple runs it at huge scale, for example under iCloud. Snowflake uses it to store its metadata. Its architecture separates transaction processing from storage, so each part scales on its own. It's also famous for how it was tested: the whole cluster runs in a deterministic simulation that injects faults and replays any failure exactly, an approach that inspired a new generation of testing tools, such as Antithesis. It's still developed, with version 8 out now.

## Level 1 — What it is (~20 min)

Know FoundationDB's architecture, and why it's unusual.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/foundationdb) (~2 min) — read both versions: strict serializability, the improvements since 2019, and the unbundled architecture.
- [ ] **~15 min** · Read: [FoundationDB Architecture](https://apple.github.io/foundationdb/kv-architecture.html) (FoundationDB docs, ~4 min) — the roles in a cluster, and how a transaction travels through them.

## Level 2 — How it was made reliable (~1 hour 25 min)

Know how deterministic simulation lets a small team build a correct distributed database.

- [ ] **~1 hour 25 min** · Watch: ["Testing Distributed Systems w/ Deterministic Simulation"](https://www.youtube.com/watch?v=4fFDFbi3toc) (Will Wilson, Strange Loop, Sep 2014, 40 min) — a classic talk by one of FoundationDB's engineers: how they ran the whole database inside a simulator, with simulated networks, disks and failures, so that any bug could be reproduced exactly. Its ideas apply well beyond databases.

## Wrap-up

This plan covers it for a generalist. For the full design, read the SIGMOD 2021 paper, *FoundationDB: A Distributed Unbundled Transactional Key Value Store*.

## Review the blip

- [ ] **~5 min** · Re-read [FoundationDB](https://www.thoughtworks.com/radar/platforms/foundationdb) now that you know the topic.

## Related blips

- **[[CockroachDB]]**: another distributed database with serializable transactions, with a SQL interface instead of key-value layers.
