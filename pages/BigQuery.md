- **Blip:** [BigQuery](https://www.thoughtworks.com/radar/platforms/bigquery)
- **Time:** ~1 hour
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan assumes that you know basic SQL.

---

## Current state (late 2026)

BigQuery (2010, generally available in 2012) was the public version of Dremel, Google's internal engine for querying huge datasets in seconds. Its big idea, which the blip noticed early, was the serverless data warehouse: no hardware to buy and no cluster to size, just load the data and pay for what each query reads. That model won. Snowflake (2014) and Amazon Redshift's serverless mode followed, and the "modern data stack" of the late 2010s was built on top of such cloud warehouses. BigQuery is still one of the main ones, and it now also runs machine learning and AI functions inside SQL. The blip's broader point, getting data out of "data fortresses" and into the hands of decision makers, is still more an organizational problem than a technical one.

## Level 1 — A data warehouse without servers (~25 min)

What BigQuery is, and how it can be so fast.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/bigquery) (~2 min) — read both versions. Note how the May 2013 version shifts from the technology to who gets access to data.
- [ ] **~20 min** · Read: [BigQuery under the hood](https://cloud.google.com/blog/products/bigquery/bigquery-under-the-hood) (Tino Tereshko and Jordan Tigani, Google Cloud, Jan 2016, ~6 min) — the Google systems behind BigQuery, from storage to network to the Dremel query engine. Note why separating storage from compute matters.

## Level 2 — Query a public dataset (~35 min)

Run real queries on a large dataset, for free.

- [ ] **~35 min** · **Do:** Follow [Try BigQuery using the sandbox](https://docs.cloud.google.com/bigquery/docs/sandbox) (Google Cloud docs, ~5 min) to set up the sandbox, which needs a Google account but no credit card. Then pick a table from the `bigquery-public-data` project, such as the Citi Bike trips, and write two queries: one that aggregates the whole table, and one that reads only a couple of columns. Done when you've compared how many bytes each query processed, and can explain the difference with what you read about columnar storage.

## Wrap-up

This plan covers it. Analytics at this scale is also the subject of [[Advanced analytics]].

## Review the blip

- [ ] **~5 min** · Re-read [BigQuery](https://www.thoughtworks.com/radar/platforms/bigquery) now that you know the topic.

## Related blips

- **[[Advanced analytics]]**: a technique from the same edition that needs this kind of large-scale data processing.
- **[[Apache Pig]]**: the Hadoop-based way to analyze large datasets at the time, which needed a cluster of your own.
- **[[Snowflake]]**: a later cloud data warehouse built on the same idea of separate storage and compute.
- **[[dbt]]**: the transformation tool most often used to build models in warehouses like BigQuery.
