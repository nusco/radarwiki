- **Blip:** [ClickStack](https://www.thoughtworks.com/radar/platforms/clickstack)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the three signals of observability (logs, metrics and traces), and what [[OpenTelemetry]] is.

---

## Current state (late 2026)

ClickHouse, a fast columnar database, had long been a popular storage engine for observability data at companies like Netflix and eBay, but teams had to build the rest of the stack themselves. In May 2025, ClickHouse released ClickStack: an open-source, ready-made stack with an OpenTelemetry collector, ClickHouse for storage, and the HyperDX interface, from a company it had acquired, for searching logs, traces, metrics and session replays. The April 2026 Radar put it in Assess, as a cheaper, simpler alternative to fragmented toolchains and expensive vendors. ClickHouse also bought [[Langfuse]] in 2026, which shows how much it's betting on observability. ClickStack's closest open-source competitor is [[SigNoz]], also built on ClickHouse. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Explain what ClickStack bundles, and why a columnar database suits telemetry.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/clickstack) (~1 min) — one data store for all signals, and fast queries over high-cardinality data.
- [ ] **~20 min** · Read: [ClickStack: A High-Performance OSS Observability Stack on ClickHouse](https://clickhouse.com/blog/clickstack-a-high-performance-oss-observability-stack-on-clickhouse) (Mike Shi, ClickHouse, May 2025, ~6 min for the first sections) — the launch post: why ClickHouse built a full stack, and the idea of *wide events*, records that carry all the context of a request. Read up to the description of the components.

## Level 2 — Try it (~40 min)

Run ClickStack, and query telemetry with it.

- [ ] **~40 min** · **Do:** Follow [Getting started with ClickStack Open Source](https://clickhouse.com/docs/clickstack/getting-started/oss) (ClickHouse docs) to run the all-in-one Docker image, and load the sample data or send telemetry from an application of yours through OpenTelemetry. Search the logs, follow a trace, and write a query that groups errors by a high-cardinality field, like a user ID. Done when you can say how it compares with the observability tool you use today.

## Wrap-up

This plan covers it for a generalist. As with any self-hosted observability stack, most of the long-term work is in running ClickHouse.

## Review the blip

- [ ] **~5 min** · Re-read [ClickStack](https://www.thoughtworks.com/radar/platforms/clickstack) now that you know the topic.

## Related blips

- **[[OpenTelemetry]]**: ClickStack collects telemetry through OpenTelemetry.
- **[[ClickHouse]]**: the columnar database that stores all of ClickStack's data.
