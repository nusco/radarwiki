- **Blip:** [StarRocks](https://www.thoughtworks.com/radar/platforms/starrocks)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know what a columnar analytical database is, as covered in [[ClickHouse]], and what Apache Iceberg is, as covered in [[Apache Iceberg]].

---

## Current state (late 2026)

Fast analytical databases usually want the data loaded into their own storage, while lakehouses keep data in open formats on object storage, where queries tend to be slower. StarRocks, an open-source analytical database and a Linux Foundation project, aims at both: a vectorized, columnar engine with a cost-based optimizer that gives sub-second queries on its own tables, and can also query open table formats like Iceberg directly, without copying the data. The November 2025 Radar put it in Assess, as a cost-effective option for workloads that need many concurrent queries on very fresh data. The space is crowded, with ClickHouse, Apache Doris, Trino and the cloud warehouses. It isn't in the 2026 Radars.

## Level 1 — What it is (~25 min)

Explain how StarRocks serves fast queries on both its own storage and the lakehouse.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/starrocks) (~1 min) — the engine, querying open formats in place, and concurrency with fresh data.
- [ ] **~20 min** · Read: [Architecture](https://docs.starrocks.io/docs/introduction/Architecture/) (StarRocks docs, ~7 min) — frontends and backends, and the two deployment modes: local storage, or compute nodes over object storage.

## Level 2 — Query an Iceberg table (~40 min)

Run StarRocks against a lakehouse on your machine.

- [ ] **~40 min** · **Do:** Follow [Apache Iceberg Lakehouse](https://docs.starrocks.io/docs/quick_start/iceberg/) (StarRocks docs) to start StarRocks with an Iceberg catalog in Docker, load a dataset and query it through StarRocks. Run the same query a few times, and look at its query plan. Done when you can say how it compares with querying the data from ClickHouse or from the engine you use today.

## Wrap-up

This plan covers it for a generalist. The architecture it fits into is covered in [[Lakehouse architecture]].

## Review the blip

- [ ] **~5 min** · Re-read [StarRocks](https://www.thoughtworks.com/radar/platforms/starrocks) now that you know the topic.

## Related blips

- **[[Lakehouse architecture]]**: StarRocks brings OLAP-level speed to queries on lakehouse data.
- **[[Apache Iceberg]]**: an open table format that StarRocks can query in place, without copying data.
