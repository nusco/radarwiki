- **Blip:** [ClickHouse](https://www.thoughtworks.com/radar/tools/clickhouse)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** October 2021, October 2024 and November 2025
- **Quadrant:** Tools
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know SQL.

---

## Current state (late 2026)

ClickHouse started at Yandex in 2009 for web analytics, was open-sourced in 2016, and became its own company in 2021. It's a columnar database for analytics: it stores data by column, compresses it heavily, and scans billions of rows per second, so interactive queries need no pre-aggregation. The Radar followed it from Trial (2021) to Adopt (November 2025), noting its use for observability data and its ability to keep tables on object storage like S3. It now powers several observability tools, like [[SigNoz]] and its own [[ClickStack]], and in January 2026 ClickHouse bought the LLM observability platform [[Langfuse]]. It isn't in the 2026 Radars, which for an Adopt tool most likely means it's established.

## Level 1 — What it is (~30 min)

Explain what a columnar analytics database is for, and what makes ClickHouse stand out.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/clickhouse) (~3 min for all versions) — read the November 2025 version for why it's now in Adopt.
- [ ] **~25 min** · Read: [What is ClickHouse?](https://clickhouse.com/docs/intro) (ClickHouse docs, ~8 min) — the difference between row-oriented and column-oriented databases, with the example the docs use to show why a column store answers analytical queries faster.

## Level 2 — Why it's fast (~25 min)

Know the design choices behind ClickHouse's speed.

- [ ] **~25 min** · Read: [Why is ClickHouse so fast?](https://clickhouse.com/docs/concepts/why-clickhouse-is-so-fast) (ClickHouse docs, ~10 min for the first sections) — the storage layer (parts and merges), the query processing layer, and the attention to detail in data structures and algorithms. Skim the rest.

## Level 3 — Query a large dataset (~35 min)

Run analytical queries on real data, without setting up a server.

- [ ] **~35 min** · **Do:** Install ClickHouse and use [clickhouse-local](https://clickhouse.com/docs/operations/utilities/clickhouse-local) (ClickHouse docs) to query a large file directly, like a few gigabytes of Parquet or CSV from a public dataset, or your own logs. Write three aggregation queries, such as counts by day or the top values of a column, and time them. If you have a tool you'd normally use for this, like pandas or SQLite, run one query there too. Done when you can say for which of your workloads it would make a difference.

## Wrap-up

This plan covers it for a generalist. Running ClickHouse as a server in production, with replication and sharding, is the next step if you need it.

## Review the blip

- [ ] **~5 min** · Re-read [ClickHouse](https://www.thoughtworks.com/radar/tools/clickhouse) now that you know the topic.

## Related blips

- **[[Sentry]]**: an error tracking tool that the blip says works well with ClickHouse as its backend.
