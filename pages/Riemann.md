- **Blip:** [Riemann](https://www.thoughtworks.com/radar/tools/riemann)
- **Time:** ~25 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan: Riemann is still maintained, but rarely chosen today.

---

## Current state (late 2026)

Riemann (2012), by Kyle Kingsbury, is a server that receives events from your systems, such as a request's latency or an exception, and processes them as a stream with small rules written in Clojure: aggregate them, alert on them, or forward them to systems like Graphite. Its idea, treating monitoring data as a real-time stream of events, was ahead of its time. Riemann itself stayed a niche tool, partly because its rules require Clojure, and it still gets occasional releases. Kingsbury went on to become famous for Jepsen, his tests of distributed databases. Monitoring moved toward Prometheus for metrics and, later, OpenTelemetry for events and traces, while stream processing became a field of its own, with tools like Kafka Streams and Flink.

## Level 1 — Monitoring as a stream of events (~25 min)

How Riemann treats events, and what its rules look like.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/riemann) (~1 min) — the May 2013 version.
- [ ] **~20 min** · Read: [Core Concepts](https://riemann.io/concepts.html) (Riemann docs, ~5 min) — what an event is, and how streams process it. Note how much of the logic lives in small functions, chained together.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Riemann](https://www.thoughtworks.com/radar/tools/riemann) now that you know the topic.

## Related blips

- **[[Graphite]]**: the blip says Riemann forwards events to Graphite, which the same edition recommends.
- **[[Clojure]]**: the language that Riemann is written in, and that its rules use.
- **[[Logs as data]]**: another technique from the same edition that treats operational data as a source of insight.
