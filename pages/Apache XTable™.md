- **Blip:** [Apache XTable™](https://www.thoughtworks.com/radar/languages-and-frameworks/apache-xtable)
- **Time:** ~55 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know what an open table format is, for example from [[Apache Iceberg]]. The exercise needs Java and Spark.

---

## Current state (late 2026)

Lakehouses store tables as files in object storage, described by metadata in an open table format: [[Apache Iceberg]], [[Delta Lake]] or Apache Hudi. Engines don't all support all formats equally, so teams that mix engines get stuck. Apache XTable, started at Onehouse and donated to the Apache incubator in 2024, translates the metadata between the formats without copying the data, so the same files can be read as Iceberg, Delta or Hudi tables. Since the blip, the format war has largely settled in Iceberg's favor: Databricks bought Tabular, the company of Iceberg's creators, in 2024, and most engines and catalogs now support Iceberg. Delta's UniForm lets Delta tables be read as Iceberg too. XTable remains useful where Hudi or Delta must coexist with other engines, and it's still incubating.

## Level 1 — What it is (~15 min)

Know the problem XTable solves, and how.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/apache-xtable) (~2 min) — no clear winner among table formats, Delta UniForm, and XTable's omnidirectional translation.
- [ ] **~10 min** · Skim: [Apache XTable](https://xtable.apache.org/) (Apache XTable) — how metadata translation works, and the formats it supports.

## Level 2 — Translate a table (~35 min)

Make one table readable in two formats.

- [ ] **~35 min** · **Do:** Follow [Creating your first interoperable table](https://xtable.apache.org/docs/how-to/) (Apache XTable docs) to create a small table in one format with Spark, run XTable to add the metadata of another format, and read the same data through both. Look at the metadata files XTable wrote. Done when you can read the table in both formats, and explain why no data was copied.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Apache XTable™](https://www.thoughtworks.com/radar/languages-and-frameworks/apache-xtable) now that you know the topic.

## Related blips

- **[[Lakehouse architecture]]**: the architecture that open table formats enable.
- **[[Apache Iceberg]]**: one of the open table formats that XTable translates between.
- **[[Delta Lake]]**: another of the formats XTable supports.
- **[[Apache Hudi]]**: the third format XTable supports.
