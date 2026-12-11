- **Blip:** [Zipkin](https://www.thoughtworks.com/radar/tools/zipkin)
- **Time:** ~1 hour
- **Radar edition:** October 2012 to November 2016 (three editions)
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-11
- **Status:** #undone

This plan builds on [[Microservices]].

---

## Current state (late 2026)

When one request passes through many services, a slow response is hard to explain: which service was slow? Distributed tracing answers this by tagging each request with an ID and recording a "span" for each step, so you can see the whole request as a timeline. Google described its internal tracer, Dapper, in 2010, and Twitter built Zipkin on the same design and open-sourced it in 2012. Zipkin became the reference open-source tracer, followed by Uber's Jaeger. Then OpenTracing and OpenCensus merged into OpenTelemetry (2019), which standardized how applications produce traces, so that any backend can store them. Zipkin is still maintained, but most teams now instrument with OpenTelemetry and send traces to Jaeger, Grafana Tempo or a commercial service.

## Level 1 — Following a request across services (~1 hour)

How distributed tracing works.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/zipkin) (~2 min) — read the October 2012 and November 2016 versions.
- [ ] **~45 min** · Read: [Dapper, a Large-Scale Distributed Systems Tracing Infrastructure](https://research.google.com/archive/papers/dapper-2010-1.pdf) (Benjamin Sigelman and others, Google, 2010, ~15 min for the part) — read Sections 1 and 2, on why Google needed tracing and how traces, spans and annotations work. Zipkin and today's tracers still use these concepts.
- [ ] **~10 min** · Skim: [Zipkin](https://zipkin.io/) (OpenZipkin) — the project's home page, with a screenshot of a trace. Find the spans you just read about.

## Wrap-up

This plan covers it. The standard that most teams now use to produce traces is in [[OpenTelemetry]].

## Review the blip

- [ ] **~5 min** · Re-read [Zipkin](https://www.thoughtworks.com/radar/tools/zipkin) now that you know the topic.

## Related blips

- **[[Microservices]]**: the architecture that makes distributed tracing necessary.
- **[[OpenTelemetry]]**: the later standard for producing traces, which Zipkin can receive.
- **[[Jaeger]]**: another open-source tracer, built on the same ideas.
