- **Blip:** [Databricks Delta Live Tables](https://www.thoughtworks.com/radar/tools/databricks-delta-live-tables)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** October 2024 and April 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what a data pipeline is, and the basics of Apache Spark or SQL on a data platform. The exercise needs Python and Java on your machine.

---

## Current state (late 2026)

Delta Live Tables (DLT) let you declare the tables of a data pipeline and how each one derives from the others, in SQL or Python, and the platform works out the order, the incremental updates, the retries and the data quality checks. Databricks launched it in 2022. In June 2025 it [renamed](https://docs.databricks.com/aws/en/ldp/concepts/where-is-dlt) it, first to Lakeflow Declarative Pipelines and then just Lakeflow pipelines, and contributed the core framework to Apache Spark, where it's called Spark Declarative Pipelines and ships with Spark from version 4.1. Old DLT code still runs. So the declarative approach that the Radar liked is no longer tied to Databricks, while the managed version keeps the extras: monitoring, autoscaling and the rest of the platform.

## Level 1 — What it is (~20 min)

Know what a declarative pipeline is, and what it does for you.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/databricks-delta-live-tables) (~3 min) — read both versions. The April 2025 one lists the pitfalls: one pipeline per table, append-only streaming tables, and deleting a pipeline deletes its data.
- [ ] **~15 min** · Read: [What is Spark Declarative Pipelines?](https://spark.apache.org/docs/latest/declarative-pipelines-programming-guide.html) (Apache Spark docs, ~5 min for these sections) — the open-source version of DLT. Read "What is Spark Declarative Pipelines (SDP)?" and "Key Concepts": flows, datasets (streaming tables, materialized views and temporary views) and pipelines.

## Level 2 — Build one (~45 min)

Build a small declarative pipeline, and see the framework work out the rest.

- [ ] **~45 min** · **Do:** Following the same [guide](https://spark.apache.org/docs/latest/declarative-pipelines-programming-guide.html), install PySpark and create a project with `spark-pipelines init`. Define a pipeline of three datasets in Python or SQL: raw data loaded from a CSV file, a cleaned table, and a materialized view with an aggregate. Run it with `spark-pipelines run`, then change the cleaning rule and run it again. Done when the pipeline runs, and you can explain how Spark decided the order of the steps without you writing it.

## Wrap-up

This plan covers it. If you work on Databricks, its [Lakeflow pipelines](https://docs.databricks.com/aws/en/ldp/) docs cover the managed features on top of the open-source framework, such as monitoring and the pipeline graph in the UI.

## Review the blip

- [ ] **~5 min** · Re-read [Databricks Delta Live Tables](https://www.thoughtworks.com/radar/tools/databricks-delta-live-tables) now that you know the topic.

## Related blips

- **[[Apache Spark]]**: the engine under Delta Live Tables, which now includes its declarative framework as Spark Declarative Pipelines.
- **[[Delta Lake]]**: the table format that Delta Live Tables manages.
- **[[dbt]]**: another declarative way to define data transformations, in SQL, often compared with Delta Live Tables.
