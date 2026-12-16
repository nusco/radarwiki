- **Blip:** [Observability 2.0](https://www.thoughtworks.com/radar/techniques/observability-2-0)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** October 2024
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know the "three pillars" of observability (logs, metrics and traces), for example from [[OpenTelemetry]].

---

## Current state (late 2026)

"Observability 2.0" is a term coined in 2024 by Charity Majors, co-founder of Honeycomb. In her framing, observability 1.0 is the classic setup of separate tools for metrics, logs and traces, each storing its own copy of the data, so that answering a new question means jumping between tools and guessing. Observability 2.0 stores wide, structured events, one rich record per unit of work with many fields of high cardinality like user IDs, in a single store, and derives metrics, traces and dashboards from them when needed. The term is partly marketing from a vendor whose product works that way, and some practitioners prefer to avoid it. But the idea has spread: columnar databases like ClickHouse made storing raw events affordable, and stacks such as [[ClickStack]] and [[SigNoz]] are built on that model.

## Level 1 — What it is (~40 min)

Know what changes between observability 1.0 and 2.0.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/observability-2-0) (~1 min) — high-cardinality structured events in one store, as a single source of truth.
- [ ] **~35 min** · Read: [Is It Time To Version Observability? (Signs Point To Yes)](https://charity.wtf/p/is-it-time-to-version-observability-signs-point-to-yes) (Charity Majors, Aug 2024, ~12 min) — the post that named the idea: the "many sources of truth" problem of 1.0, and what wide events change for developers and for costs.

## Level 2 — Emit wide events (~35 min)

Turn scattered logs into one wide event per request.

- [ ] **~35 min** · **Do:** Pick one request handler in a service of yours. Instead of several log lines, have it emit a single structured event at the end of the request, with every field you'd want when debugging: request ID, user or tenant ID, route, status, duration, feature flags, the versions involved and the main business values. Aim for 20 fields or more. Then write three questions you could answer by grouping and filtering those events, that your current logs and metrics can't answer easily. Done when the event is emitted, and you have your three questions.

## If you have extra time

- [ ] **~1.5 hours** · Watch: [Shifting from Observability 1.0 to 2.0 with Charity Majors](https://www.youtube.com/watch?v=IVpQeMDWysA) (Apr 2024, 33 min) — the talk that the blip links, with more on how teams work differently with wide events.

## Wrap-up

This plan covers it. Platforms built on a single store for all telemetry have their own plans, such as [[ClickStack]] and [[SigNoz]].

## Review the blip

- [ ] **~5 min** · Re-read [Observability 2.0](https://www.thoughtworks.com/radar/techniques/observability-2-0) now that you know the topic.

## Related blips

- **[[Structured logging]]**: the first step toward the structured, rich events that observability 2.0 is built on.
- **[[OpenTelemetry]]**: the standard for producing telemetry, including the traces and attributes that wide events are made of.
