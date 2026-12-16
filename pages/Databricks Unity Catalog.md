- **Blip:** [Databricks Unity Catalog](https://www.thoughtworks.com/radar/platforms/databricks-unity-catalog)
- **Time:** ~50 minutes
- **Radar edition:** October 2022 and October 2024
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what a data lakehouse is, and the role of a metastore like Hive's in one.

---

## Current state (late 2026)

Unity Catalog is Databricks' governance layer for a lakehouse: one place to register tables, files, machine learning models and AI functions, control who can access them down to rows and columns, track lineage, and discover data. It replaced the old Hive metastore inside Databricks. In June 2024 Databricks open-sourced a version of it, now hosted by the Linux Foundation, which works with engines beyond Databricks and with open table formats like [[Delta Lake]] and [[Apache Iceberg]]. The managed version on Databricks is still richer than the open-source one. Its main rival is Snowflake's Polaris catalog, also open-sourced (as Apache Polaris), and catalogs have become a key battleground between data platforms.

## Level 1 — What it is (~20 min)

Know what a catalog governs, and why it matters in a lakehouse.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/databricks-unity-catalog) (~2 min) — read both versions: governance, metastore and discovery in one, and the open-source version.
- [ ] **~15 min** · Read: [What is Unity Catalog?](https://docs.databricks.com/aws/en/data-governance/unity-catalog/) (Databricks docs, ~4 min) — the object model (metastore, catalog, schema, table), access control, and lineage.

## Level 2 — Run the open-source version (~25 min)

Register and query tables in a local Unity Catalog.

- [ ] **~25 min** · **Do:** Follow [Create your first catalog](https://unitycatalog.io/docs/tutorials/getting-started/) (Unity Catalog docs) to run the open-source server and CLI on your machine. List the sample catalog, schemas and tables, create a table of your own, and read it. Done when you can explain the three-level namespace, and what the managed version on Databricks adds.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Databricks Unity Catalog](https://www.thoughtworks.com/radar/platforms/databricks-unity-catalog) now that you know the topic.

## Related blips

- **[[Delta Lake]]**: the open table format that Unity Catalog governs natively.
- **[[Databricks Delta Live Tables]]**: Databricks' declarative pipelines, whose tables are governed by Unity Catalog.
