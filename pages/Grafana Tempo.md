- **Blip:** [Grafana Tempo](https://www.thoughtworks.com/radar/platforms/grafana-tempo)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what distributed tracing is, for example from [[Zipkin]] or [[OpenTelemetry]]. The exercise needs Docker.

---

## Current state (late 2026)

Grafana Tempo is an open-source backend for distributed traces, released by Grafana Labs in 2020. Its design follows Loki's: instead of indexing every trace like Jaeger or Zipkin's databases, it stores traces cheaply in object storage, in a columnar format based on Apache Parquet. Early versions could only fetch a trace by its ID, but TraceQL, a query language added in 2023, lets you search traces by their attributes. Tempo can also turn spans into metrics, such as request rates and latencies, and links traces to logs and metrics in Grafana. It accepts OpenTelemetry, Jaeger and Zipkin formats, and it's one of the main open-source trace stores, alongside Jaeger.

## Level 1 — What it is (~20 min)

Know how Tempo stores and finds traces.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/grafana-tempo) (~2 min) — object storage, the Parquet format, TraceQL, and the self-hosted setup the Radar's teams used.
- [ ] **~15 min** · Read: [Introduction](https://grafana.com/docs/tempo/latest/introduction/) (Grafana docs, ~5 min) — what traces are good for, and how Tempo fits with logs and metrics.

## Level 2 — Search traces with it (~45 min)

Run Tempo with a traced application, and search its traces.

- [ ] **~45 min** · **Do:** Follow [Quick start for Tempo](https://grafana.com/docs/tempo/latest/docker-example/) (Grafana docs), which runs Tempo, Grafana and a load generator in Docker. In Grafana's Explore view, open a trace and find its slowest span. Then write [TraceQL](https://grafana.com/docs/tempo/latest/traceql/) (Grafana docs) queries that find traces with errors, and traces where a given service took longer than a threshold. Done when you can find the slowest requests of a service without knowing their trace IDs.

## Wrap-up

This plan covers it. Collecting traces for Tempo is covered in [[Grafana Alloy]].

## Review the blip

- [ ] **~5 min** · Re-read [Grafana Tempo](https://www.thoughtworks.com/radar/platforms/grafana-tempo) now that you know the topic.

## Related blips

- **[[OpenTelemetry]]**: the open standard for traces that Tempo supports.
- **[[Grafana Alloy]]**: can collect traces and forward them to Tempo.
- **[[GKE]]**: where the Radar's teams self-hosted Tempo.
- **[[MinIO]]**: the object storage the Radar's teams used for Tempo.
