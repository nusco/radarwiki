- **Blip:** [Grafana Alloy](https://www.thoughtworks.com/radar/platforms/grafana-alloy)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know the three kinds of telemetry (logs, metrics and traces), and what [[OpenTelemetry]] is. The exercise needs Docker.

---

## Current state (late 2026)

Grafana Alloy is Grafana Labs' telemetry collector: an agent that gathers logs, metrics, traces and profiles from your systems, processes them, and sends them to a backend. It's Grafana's distribution of the OpenTelemetry Collector, extended with native Prometheus pipelines and its own configuration language, in which you wire components into a pipeline. Grafana introduced it in April 2024 as the successor to Grafana Agent, which reached end of life in November 2025. Promtail, Loki's original log shipper, followed in March 2026, which makes Alloy the standard way to collect data for the Grafana stack. If you don't use Grafana's backends, the upstream OpenTelemetry Collector does much of the same job.

## Level 1 — What it is (~20 min)

Know what Alloy replaced, and how it relates to OpenTelemetry.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/grafana-alloy) (~1 min) — an all-in-one collector, and Promtail's deprecation.
- [ ] **~15 min** · Read: [From Agent to Alloy](https://grafana.com/blog/grafana-agent-to-grafana-alloy-opentelemetry-collector-faq/) (Richard Lam, Grafana Labs, Apr 2024, 5 min) — why Grafana replaced its agent with an OpenTelemetry Collector distribution, and what that means for users. It's a vendor's post, but a short and honest one.

## Level 2 — Collect logs with it (~40 min)

Build a small Alloy pipeline that ships logs to Loki.

- [ ] **~40 min** · **Do:** Follow [Use Grafana Alloy to send logs to Loki](https://grafana.com/docs/alloy/latest/tutorials/send-logs-to-loki/) (Grafana docs), which runs Alloy, Loki and Grafana in Docker. Open Alloy's UI and look at the graph of components in your pipeline. Then add a processing step, such as a label taken from the log content or a filter that drops noisy lines. Done when you can see the processed logs in Grafana, and explain each block of your configuration.

## Wrap-up

This plan covers it. The backends that Alloy feeds have their own plans: [[Grafana Loki]] for logs, [[Grafana Tempo]] for traces, and [[Prometheus]] for metrics.

## Review the blip

- [ ] **~5 min** · Re-read [Grafana Alloy](https://www.thoughtworks.com/radar/platforms/grafana-alloy) now that you know the topic.

## Related blips

- **[[OpenTelemetry]]**: Alloy is an OpenTelemetry Collector, and collects data in its formats.
- **[[Prometheus]]**: one of the telemetry formats that Alloy collects, with native pipelines.
