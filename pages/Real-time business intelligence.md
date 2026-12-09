- **Blip:** [Real-time business intelligence](https://www.thoughtworks.com/radar/techniques/real-time-business-intelligence)
- **Time:** ~1 hour
- **Radar edition:** January 2011
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you know roughly what a data warehouse is, and that you've heard of Apache Kafka.

---

## Current state (late 2026)

In 2011, business intelligence meant nightly batch jobs (ETL) that copied data from transactional systems into a data warehouse, so reports were always at least a day old. The blip proposed sending each business event to the warehouse as it happened. The tools to do that arrived over the following decade. Change data capture tools like Debezium read a database's transaction log and publish every change, Kafka carries those changes, and stream processors like Apache Flink transform them on the way. Real-time analytical databases like ClickHouse, Druid and Pinot answer queries on fresh data in milliseconds, and cloud warehouses like Snowflake and BigQuery can ingest streams directly. Even so, most reports are still refreshed in batches, because few business decisions need data that is seconds old, and streaming pipelines cost more to build and run.

## Level 1 — The problem (~5 min)

Why batch reports were not enough.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/real-time-business-intelligence) (~1 min) — note the "shrinking batch window" that the blip starts from.

## Level 2 — From batch to streams (~55 min)

How data gets from transactions to analytics as it happens, and what it costs.

- [ ] **~10 min** · Read: [Debezium Features](https://debezium.io/documentation/reference/stable/features.html) (Debezium docs, ~2 min) — what change data capture provides when it reads the database's log instead of querying its tables: every change, in order, with low delay.
- [ ] **~45 min** · Read: [Questioning the Lambda Architecture](https://www.oreilly.com/radar/questioning-the-lambda-architecture/) (Jay Kreps, O'Reilly, Jul 2014, ~14 min) — one of Kafka's creators on running the same processing in batch and in real time, why that's painful, and how a log of events can replace both. The idea became known as the Kappa architecture.

## Wrap-up

This plan covers it. The batch-oriented technique from the same years is in [[Iterative data warehousing]], and the modern building blocks have their own blips, such as [[Debezium]], [[Apache Flink]] and [[ClickHouse]].

## Review the blip

- [ ] **~5 min** · Re-read [Real-time business intelligence](https://www.thoughtworks.com/radar/techniques/real-time-business-intelligence) now that you know the topic.

## Related blips

- **[[Iterative data warehousing]]**: a data warehousing technique from the same editions, which builds the warehouse incrementally.
- **[[The streaming data warehouse]]**: a later blip on feeding warehouses from streams of events.
- **[[Debezium]]**: the change data capture tool that makes feeding events from transactional databases practical.
