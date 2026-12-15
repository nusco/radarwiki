- **Blip:** [Grafana Loki](https://www.thoughtworks.com/radar/platforms/grafana-loki)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what log aggregation is, for example from [[Log aggregation & indexing]]. The exercise needs Docker.

---

## Current state (late 2026)

Grafana Labs released Loki in 2018, describing it as "like Prometheus, but for logs". Search engines like Elasticsearch index the full text of every log line. Loki indexes only a few labels per log stream, such as the app and the environment, and keeps the log lines compressed in cheap object storage like S3. That makes it much cheaper to run at scale, at the cost of slower searches over the text, and it puts the burden on choosing labels well. Version 3.0 (2024) added native OpenTelemetry ingestion, and Loki is now one of the most common log backends, especially in Kubernetes and Grafana setups. Newer competitors, like [[VictoriaLogs]], try to keep the low cost with faster full-text search.

## Level 1 — What it is (~30 min)

Know how Loki stores logs, and why labels matter so much.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/grafana-loki) (~2 min) — indexing only labels, object storage, OpenTelemetry support and multi-tenancy.
- [ ] **~25 min** · Read: [Loki overview](https://grafana.com/docs/loki/latest/get-started/overview/) (Grafana docs, ~6 min) and [Label best practices](https://grafana.com/docs/loki/latest/get-started/labels/bp-labels/) (Grafana docs, ~5 min) — how Loki's design differs from full-text indexing, and why too many labels, or labels with too many values, make it slow and expensive.

## Level 2 — Query logs with it (~40 min)

Run Loki with sample data, and query it with LogQL.

- [ ] **~40 min** · **Do:** Follow [Quick Start Loki](https://grafana.com/docs/loki/latest/get-started/quick-start/) (Grafana docs), which runs Loki, Alloy, Grafana and a sample application in Docker. In Grafana's Explore view, write LogQL queries that filter a stream by label, search for a string in the lines, parse a field, and count errors per minute, using [Query Loki](https://grafana.com/docs/loki/latest/query/) (Grafana docs) as a reference. Done when you have a query that charts an error rate, and you can explain which part of it uses the index and which part scans the lines.

## Wrap-up

This plan covers it for a generalist. Collecting logs for Loki is covered in [[Grafana Alloy]].

## Review the blip

- [ ] **~5 min** · Re-read [Grafana Loki](https://www.thoughtworks.com/radar/platforms/grafana-loki) now that you know the topic.

## Related blips

- **[[Grafana Alloy]]**: the collector that integrates most tightly with Loki.
- **[[OpenTelemetry]]**: Loki 3.0 ingests OpenTelemetry data natively.
