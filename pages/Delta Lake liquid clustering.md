- **Blip:** [Delta Lake liquid clustering](https://www.thoughtworks.com/radar/techniques/delta-lake-liquid-clustering)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an open table format is, as covered in [[Apache Iceberg]], and that you've worked with Spark or Databricks. A short plan, for teams that use Delta Lake.

---

## Current state (late 2026)

Delta Lake, the open table format created by Databricks, used to speed up queries with two techniques: Hive-style partitioning and Z-ordering. Both made you choose the layout columns up front, and changing them later meant rewriting all the data. Liquid clustering, introduced in 2023, replaces both: you name clustering columns, data is organized incrementally as it's written and optimized, and you can change the columns later without a full rewrite. On Databricks, it can even choose the columns automatically from past queries. The November 2025 Radar put it in Trial. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Explain why fixed partitioning hurts, and how liquid clustering avoids it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/delta-lake-liquid-clustering) (~1 min) — the problem with partition and Z-order keys, and what liquid clustering changes.
- [ ] **~15 min** · Read: [Delta Lake Liquid Clustering](https://delta.io/blog/liquid-clustering/) (Avril Aysha, Delta Lake blog, ~6 min) — a walkthrough with examples, comparing liquid clustering with partitioning and Z-ordering.

## Level 2 — Try it (~30 min)

Create a clustered table, and change its clustering columns.

- [ ] **~30 min** · **Do:** Following [Use liquid clustering for Delta tables](https://docs.delta.io/delta-clustering/) (Delta Lake docs), create a table with `CLUSTER BY` on a column you filter by, in Spark with Delta Lake or in a Databricks workspace. Load some data, run `OPTIMIZE`, and query it. Then change the clustering column with `ALTER TABLE ... CLUSTER BY`, and note what had to be rewritten. Done when you can say for which of your tables liquid clustering would replace partitioning.

## Wrap-up

This plan covers it. If your platform is on Databricks, look at automatic liquid clustering, which picks the columns for you.

## Review the blip

- [ ] **~5 min** · Re-read [Delta Lake liquid clustering](https://www.thoughtworks.com/radar/techniques/delta-lake-liquid-clustering) now that you know the topic.

## Related blips

- **[[Delta Lake]]**: the open table format that liquid clustering optimizes.
