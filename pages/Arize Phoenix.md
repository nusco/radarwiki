- **Blip:** [Arize Phoenix](https://www.thoughtworks.com/radar/platforms/arize-phoenix)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what LLM observability is, for example from [[Langfuse]]. The exercise needs Python and an LLM API key.

---

## Current state (late 2026)

Arize Phoenix is an open-source tool for tracing and evaluating LLM applications and agents, from Arize AI, a company that sells a broader commercial platform for ML and AI observability. It runs locally or self-hosted, collects traces through OpenTelemetry using Arize's [[OpenInference]] conventions, and adds evaluations, datasets, experiments and prompt management. It's one of the main open-source options in its category, next to [[Langfuse]], and both have kept growing as agents made observability more important. Phoenix's license, Elastic License 2.0, lets you self-host it freely, but not offer it as a hosted service.

## Level 1 — What it is (~15 min)

Know what Phoenix does, and where it fits among LLM observability tools.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/arize-phoenix) (~1 min) — tracing, evaluation and prompt management, and the comparison with Langfuse and W&B.
- [ ] **~10 min** · Skim: [What is Arize Phoenix?](https://arize.com/docs/phoenix) (Phoenix docs) — the main features, and the difference between Phoenix and the commercial Arize platform.

## Level 2 — Trace and evaluate (~45 min)

Trace an LLM application with Phoenix, and compare it with what you know.

- [ ] **~45 min** · **Do:** Run Phoenix locally, and follow [Set up tracing](https://arize.com/docs/phoenix/get-started/get-started-tracing) (Phoenix docs) to trace a small LLM application of yours, or the guide's example. Look at a trace, with its spans, token counts and latency. Then run one of Phoenix's built-in evaluations, such as hallucination or relevance, on your traces. Done when you can say what Phoenix gives you that your current tracing doesn't, and how it compares with Langfuse if you've used it.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Arize Phoenix](https://www.thoughtworks.com/radar/platforms/arize-phoenix) now that you know the topic.

## Related blips

- **[[LLM-powered autonomous agents]]**: the agentic applications that make LLM observability more and more important.
- **[[Langfuse]]**: another LLM observability platform that the Radar recommended earlier.
- **[[Weights & Biases]]**: another platform the Radar recommended for LLM observability.
