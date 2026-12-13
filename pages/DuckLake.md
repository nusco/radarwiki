- **Blip:** [DuckLake](https://www.thoughtworks.com/radar/platforms/ducklake)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know SQL, and roughly what a data lakehouse is.

---

## Current state (late 2026)

Open table formats like [[Apache Iceberg]] and Delta Lake turned files in object storage into tables with transactions, by keeping their metadata in more files next to the data. In May 2025, the creators of DuckDB, Mark Raasveldt and Hannes Mühleisen, proposed a simpler design: keep the data as Parquet files, but put all the metadata in an ordinary SQL database, like PostgreSQL, SQLite or DuckDB itself. The result, DuckLake, has transactions, time travel and schema evolution, without the operational weight of Spark or Trino. The April 2026 Radar put it in Assess, as promising but early. It isn't in the November 2026 Radar.

## Level 1 — Why a new format (~40 min)

Explain what DuckLake does differently from file-based table formats, and why.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/ducklake) (~2 min) — metadata in a SQL database, data in Parquet, and DuckDB as the query engine.
- [ ] **~35 min** · Read: [The DuckLake Manifesto: SQL as a Lakehouse Format](https://ducklake.select/manifesto/) (Mark Raasveldt and Hannes Mühleisen, May 2025, ~11 min) — the creators' argument: formats like Iceberg already need a database for their catalog, so why not keep all the metadata there? It explains the problems of file-based metadata and how DuckLake avoids them.

## Level 2 — Try it (~35 min)

Create a small lakehouse on your laptop, and see where the data and metadata go.

- [ ] **~35 min** · **Do:** Following [the DuckLake introduction](https://ducklake.select/docs/stable/duckdb/introduction) (DuckLake docs, ~4 min), install the `ducklake` extension in DuckDB and attach a new lake with a local catalog and data folder. Create a table, insert and update some rows, then query an earlier version with time travel. Look at the Parquet files in the data folder and the tables in the catalog database. Done when you can explain what an update did to each of them.

## Wrap-up

This plan covers it for a generalist. Whether DuckLake grows beyond DuckDB, to other engines, will decide how widely it's adopted, so check the current list of supported engines before you commit to it.

## Review the blip

- [ ] **~5 min** · Re-read [DuckLake](https://www.thoughtworks.com/radar/platforms/ducklake) now that you know the topic.

## Related blips

- **[[DuckDB]]**: the embedded analytical database that serves as DuckLake's query engine.
