- **Blip:** [OpenInference](https://www.thoughtworks.com/radar/languages-and-frameworks/openinference)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know OpenTelemetry tracing, and have traced an LLM application, as in [[Langfuse]].

---

## Current state (late 2026)

OpenTelemetry standardized traces for ordinary services, but LLM applications have their own kinds of steps, like model calls, retrievals, tool calls and agents, with attributes like prompts and token counts. OpenInference, an open-source project led by the observability company Arize, defines conventions for those spans, plus ready-made instrumentation for popular frameworks and model SDKs. Its traces are plain OpenTelemetry, so they go to any compatible backend, like Langfuse or Arize's own Phoenix. The November 2025 Radar put it in Assess. OpenTelemetry has its own semantic conventions for generative AI, still evolving, so check which ones your tools expect. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what OpenInference adds on top of OpenTelemetry.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/openinference) (~1 min) — conventions and plugins for AI applications, and export to any OpenTelemetry collector.
- [ ] **~10 min** · Read: [OpenInference Specification](https://arize-ai.github.io/openinference/spec/) (~4 min) — the span kinds for LLM applications, and the attributes they carry.

## Level 2 — Instrument an app (~40 min)

Trace an LLM application without writing tracing code.

- [ ] **~40 min** · **Do:** Following [Tracing using the OpenInference SDK](https://langfuse.com/guides/cookbook/otel_integration_arize) (Langfuse docs), add the OpenInference instrumentation for a framework or SDK you use to a small LLM application, and send its traces to Langfuse. Look at the span kinds and attributes of one run, and compare them with the specification. Done when you can say what you'd gain by instrumenting with an open convention instead of a vendor's SDK.

## Wrap-up

This plan covers it for a generalist.

## Review the blip

- [ ] **~5 min** · Re-read [OpenInference](https://www.thoughtworks.com/radar/languages-and-frameworks/openinference) now that you know the topic.

## Related blips

- **[[Langfuse]]**: an LLM observability platform that can receive OpenInference traces.
- **[[OpenTelemetry]]**: the standard that OpenInference extends with conventions for AI applications.
