- **Blip:** [DataDog LLM Observability](https://www.thoughtworks.com/radar/platforms/datadog-llm-observability)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what tracing an LLM application involves, as covered in [[Langfuse]]. A short plan: this is a feature of a commercial platform, mostly relevant to teams already on Datadog.

---

## Current state (late 2026)

Datadog, one of the largest commercial observability platforms, added LLM Observability to trace AI applications in the same place as everything else: each prompt, tool call and step becomes a span, with latency, token usage, errors and quality checks, next to the application's usual traces and logs. The November 2025 Radar put it in Trial for organizations already on Datadog, with two cautions: its costs, and instrumentation that takes care and a good understanding of the workloads, ideally with engineers and operations working together. Datadog now markets the product under the broader name "Agent Observability". Open-source and LLM-specific alternatives include Langfuse and LangSmith. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what Datadog traces in an LLM application, and when it makes sense.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/datadog-llm-observability) (~1 min) — end-to-end traces of prompts and tool calls, and the advice on instrumentation and collaboration.
- [ ] **~10 min** · Skim: [LLM Observability](https://docs.datadoghq.com/llm_observability/) (Datadog docs) — what it captures, and how it connects to the rest of Datadog.

## Level 2 — Decide where your LLM traces belong (~30 min)

Weigh a general observability platform against an LLM-specific one.

- [ ] **~30 min** · **Do:** If your organization uses Datadog, follow its [quickstart](https://docs.datadoghq.com/llm_observability/quickstart/) to instrument a small LLM application, and find one slow or failing call in the traces. Otherwise, list what your team needs from LLM observability (prompt and response capture, cost per user, evaluations, links to the rest of the system) and compare how an all-in-one platform like Datadog and an LLM-specific tool like Langfuse would cover it. Done when you can say which you'd choose, and why.

## Wrap-up

This plan covers it. Its LLM-specific alternatives have their own plans: [[Langfuse]] and [[LangSmith]].

## Review the blip

- [ ] **~5 min** · Re-read [DataDog LLM Observability](https://www.thoughtworks.com/radar/platforms/datadog-llm-observability) now that you know the topic.

## Related blips

- **[[Standalone data engineering teams]]**: the blip warns against separating the engineers who build AI workloads from those who instrument them.
