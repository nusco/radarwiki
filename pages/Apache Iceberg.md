- **Blip:** [Apache Iceberg](https://www.thoughtworks.com/radar/languages-and-frameworks/apache-iceberg)
- **Time:** ~1 hour 30 minutes
- **Radar edition:** March 2022 and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know SQL, and what a data lake is: large amounts of data stored as files in object storage.

---

## Current state (late 2026)

Netflix created Iceberg around 2017, because tables made of plain files in a data lake broke easily: no transactions, slow listings, and schema changes that rewrote everything. It became an Apache project, and an open *table format*: a specification for the metadata that turns a pile of Parquet files into a table with transactions, snapshots, time travel and schema evolution, readable by any engine. It competed with Delta Lake and Apache Hudi, and by 2025 it had become the common ground: AWS, Google, Snowflake and even Databricks, Delta's creator, support it. The April 2026 Radar moved it to Adopt, as the default format for new data platforms, thanks to its open governance. A lighter alternative, [[DuckLake]], keeps the metadata in a SQL database instead. Iceberg isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what a table format adds to files in object storage.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/apache-iceberg) (~4 min for both versions) — read the April 2026 version for why it's now a default, and the 2022 one for the features.
- [ ] **~15 min** · Read: [Introduction](https://iceberg.apache.org/docs/latest/) (Apache Iceberg docs, ~4 min) — the official overview of the features: schema evolution, hidden partitioning, time travel and rollback.

## Level 2 — How it works (~25 min)

Follow the chain of metadata from a table to its data files.

- [ ] **~25 min** · Read: [A Dive into Apache Iceberg's Metadata](https://dev.to/thedanicafine/a-dive-into-apache-icebergs-metadata-gpp) (Danica Fine, Oct 2025, ~5 min) — the layers of metadata (metadata file, snapshots, manifest lists, manifests) and how they make atomic commits and fast query planning possible. Draw the chain as you read: you'll look for it in the exercise.

## Level 3 — Try it (~45 min)

Create an Iceberg table, change it, and look at what happens on disk.

- [ ] **~45 min** · **Do:** Follow the [Spark and Iceberg Quickstart](https://iceberg.apache.org/spark-quickstart/) (Apache Iceberg docs) to start a local environment with Docker. Create a table, insert some rows, add a column, and update a few rows. Then query an earlier snapshot, and look at the files in the warehouse: find the metadata files, manifests and data files you drew in Level 2. Done when you can explain what each change you made added on disk.

## Wrap-up

This plan covers it for a generalist. To go deeper, read the [specification](https://iceberg.apache.org/spec/), which is long but readable, or try Iceberg from another engine, such as [[Trino]] or DuckDB, to see the "one format, many engines" promise in practice.

## Review the blip

- [ ] **~5 min** · Re-read [Apache Iceberg](https://www.thoughtworks.com/radar/languages-and-frameworks/apache-iceberg) now that you know the topic.

## Related blips

- **[[Trino]]**: a distributed SQL engine that's one of the most common ways to query Iceberg tables.
