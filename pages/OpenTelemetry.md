- **Blip:** [OpenTelemetry](https://www.thoughtworks.com/radar/languages-and-frameworks/opentelemetry)
- **Time:** ~3 hours
- **Radar edition:** March 2017, November 2017, May 2020, September 2023 and April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've run services in production, and that you know what logs and metrics are. The exercises need Docker.

---

## Current state (late 2026)

OpenTelemetry (OTel) is the open standard for producing and moving telemetry: traces, metrics, logs and, more recently, profiles. It was born in 2019 from the merger of two rival tracing projects, OpenTracing (which the Radar covered in 2017) and Google's OpenCensus. It defines APIs and SDKs to instrument code in all major languages, automatic instrumentation for common libraries, a vendor-neutral protocol (OTLP), and the Collector, which receives, processes and forwards telemetry. Almost every observability vendor now accepts OTLP, so you can instrument once and change backends later. In May 2026 it became a [CNCF graduated project](https://opentelemetry.io/blog/2026/otel-graduates/), the foundation's highest maturity level, and it's the second most active CNCF project after Kubernetes. It's also the base for LLM and agent observability, through conventions like [[OpenInference]].

## Level 1 — What it is (~30 min)

Know what OpenTelemetry is, and what it isn't.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/opentelemetry) (~5 min for all versions) — read from the oldest, OpenTracing in 2017, to OTLP and Adopt in 2025.
- [ ] **~20 min** · Read: [What is OpenTelemetry?](https://opentelemetry.io/docs/what-is-opentelemetry/) (OpenTelemetry docs, ~4 min) — the main components, and the important point that OpenTelemetry isn't an observability backend: it produces and ships data to one.

## Level 2 — The concepts (~30 min)

Know the signals, and how they connect.

- [ ] **~30 min** · Read: [Observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) (OpenTelemetry docs, ~5 min) and [Signals](https://opentelemetry.io/docs/concepts/signals/) (OpenTelemetry docs, ~5 min including the linked pages on traces and metrics) — spans, traces, context propagation, metrics and logs, and how a trace ID ties them together.

## Level 3 — Instrument an application (~1 hour 15 min)

Add OpenTelemetry to a real service, and send its telemetry through a Collector.

- [ ] **~1 hour 15 min** · **Do:** Pick your language in [Getting started for Developers](https://opentelemetry.io/docs/getting-started/dev/) (OpenTelemetry docs), and instrument a small web service of yours, or the guide's example: first with zero-code (automatic) instrumentation, then add one custom span and one custom metric of your own. Then run a Collector following its [Quick start](https://opentelemetry.io/docs/collector/quick-start/) (OpenTelemetry docs), point the service at it over OTLP, and have the Collector send traces to a backend such as Jaeger. Done when you can follow one request through the trace view, and see your custom span and metric.

## Level 4 — The whole picture (~40 min)

See OpenTelemetry in a realistic system of many services.

- [ ] **~40 min** · **Do:** Run the [OpenTelemetry Demo](https://opentelemetry.io/docs/demo/) (OpenTelemetry docs), an online shop of a dozen services in different languages, instrumented with OpenTelemetry. Use one of its feature flags to inject a failure, then find the cause using the traces, metrics and logs it collects. Done when you've traced the failure to the service and the line of reasoning that caused it.

## If you have extra time

- [ ] **~1.5 hours** · Watch: [OpenTelemetry: Unpacking 2025, Charting 2026](https://www.youtube.com/watch?v=RRX_L1ZjMco) (Alolita Sharma, Morgan McLean, Josh Suereth and Austin Parker, KubeCon NA, Nov 2025, 36 min) — the project's maintainers on where it stands and where it's going, including profiles and AI observability.

## Wrap-up

This plan covers it for a generalist. Backends that receive OpenTelemetry data have their own plans, such as [[Grafana Tempo]], [[Grafana Loki]] and [[SigNoz]], and so does the collector of the Grafana stack, [[Grafana Alloy]].

## Review the blip

- [ ] **~5 min** · Re-read [OpenTelemetry](https://www.thoughtworks.com/radar/languages-and-frameworks/opentelemetry) now that you know the topic.

## Related blips

- **[[Zipkin]]**: an earlier distributed tracing system, which OpenTelemetry can send traces to.
- **[[Grafana Alloy]]**: an OpenTelemetry Collector distribution, for all telemetry signals.
- **[[Grafana Loki]]**: a log backend that ingests OpenTelemetry data natively.
- **[[Grafana Tempo]]**: a trace backend that supports OpenTelemetry.
