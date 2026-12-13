- **Blip:** [Langfuse](https://www.thoughtworks.com/radar/platforms/langfuse)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** April 2024, October 2024 and April 2026
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you've built an application that calls an LLM.

---

## Current state (late 2026)

Langfuse started in 2023 as an open-source observability tool for LLM applications: it records every call, with its prompt, response, cost and latency, as a trace you can inspect and score. The Radar followed it from 2024, and by April 2026 it had grown into a broader platform, with prompt management, evaluations and datasets, and SDKs built on OpenTelemetry. Self-hosting got heavier along the way (ClickHouse, Redis and S3). In January 2026, ClickHouse acquired Langfuse, which stays open source under the MIT license. The space is crowded, with LangSmith, Arize Phoenix, Helicone and Pydantic Logfire. Langfuse isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Explain why LLM applications need observability, and what Langfuse records.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/langfuse) (~4 min for all versions) — read the April 2026 version, then the 2024 ones for how teams used traces to find which part of a RAG pipeline to fix.
- [ ] **~10 min** · Read: [LLM Observability & Application Tracing](https://langfuse.com/docs/observability/overview) (Langfuse docs, ~3 min) — traces, observations and sessions, and why tracing is the base for everything else in the platform.

## Level 2 — Trace an application (~1 hour 5 min)

Instrument an LLM application, and use the traces to find something to improve.

- [ ] **~1 hour 5 min** · **Do:** Follow [Get Started with LLM Tracing](https://langfuse.com/docs/observability/get-started) (Langfuse docs) to add Langfuse to a small LLM application of yours, using Langfuse Cloud's free tier or a local Docker setup. Run the application on a dozen realistic inputs. Then go through the traces: find the slowest and the most expensive call, and one output you'd judge as bad. Add a score to that trace, and write down what you'd change in the application. Done when you've found at least one problem you didn't know about.

## Wrap-up

This plan covers tracing, which is where most teams start. Langfuse's evaluation features overlap with dedicated evaluation tools like [[DeepEval]].

## Review the blip

- [ ] **~5 min** · Re-read [Langfuse](https://www.thoughtworks.com/radar/platforms/langfuse) now that you know the topic.

## Related blips

- **[[ClickHouse]]**: the analytics database behind Langfuse's v3 architecture, and since 2026 its owner.
- **[[Helicone]]**: a narrower tool, which may be enough if you mainly need cost and latency visibility.
- **[[LangSmith]]**: LangChain's commercial alternative for tracing and evaluating LLM applications.
- **[[OpenTelemetry]]**: Langfuse's SDKs are built on it, so it fits into OTEL-based observability.
- **[[Pydantic AI]]**: teams building on Pydantic AI may prefer Pydantic Logfire, a broader OTEL platform.
