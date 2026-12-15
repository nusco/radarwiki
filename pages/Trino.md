- **Blip:** [Trino](https://www.thoughtworks.com/radar/platforms/trino)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** September 2023 and April 2025
- **Quadrant:** Platforms
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you can write SQL. The exercise needs Docker.

---

## Current state (late 2026)

Trino is an open-source, distributed SQL query engine for analytics. It doesn't store data: it queries data where it lives, through connectors to relational databases, object storage in formats like Parquet and [[Apache Iceberg]], Kafka and many others, and it can join across them in one query. It started at Facebook in 2012 as Presto. In 2018 Presto's creators left Facebook and forked it as PrestoSQL, which they [renamed Trino](https://trino.io/blog/2020/12/27/announcing-trino.html) in December 2020 after a trademark dispute. Facebook's version continues separately as PrestoDB. Trino is now the more active of the two, and it powers commercial services such as Starburst and Amazon Athena. Its main rivals for lakehouse queries are Spark SQL and newer engines like [[StarRocks]].

## Level 1 — What it is (~25 min)

Know what Trino does, and how it runs a query across many sources.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/trino) (~2 min) — read both versions: querying data where it resides, and federation across sources.
- [ ] **~20 min** · Read: [Trino concepts](https://trino.io/docs/current/overview/concepts.html) (Trino docs, ~8 min) — the vocabulary you need: coordinator and workers, connectors and catalogs, and how a query is split into stages and tasks.

## Level 2 — Query with it (~50 min)

Run Trino, and query and join data from different sources.

- [ ] **~50 min** · **Do:** Start Trino following [Trino in a Docker container](https://trino.io/docs/current/installation/containers.html) (Trino docs), and run a few queries on the built-in `tpch` catalog with the Trino CLI. Then add a second catalog, such as a PostgreSQL or MySQL database running in another container, and write a query that joins a table from it with a `tpch` table. Look at the query plan with `EXPLAIN`. Done when your federated query works, and you can say which part of the work Trino pushed down to the database.

## Wrap-up

This plan covers it for a generalist. If you want to go deeper, *Trino: The Definitive Guide* (O'Reilly) is the standard book, written by members of the Trino project.

## Review the blip

- [ ] **~5 min** · Re-read [Trino](https://www.thoughtworks.com/radar/platforms/trino) now that you know the topic.

## Related blips

- **[[Apache Iceberg]]**: an open table format that Trino can query.
