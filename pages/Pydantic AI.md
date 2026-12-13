- **Blip:** [Pydantic AI](https://www.thoughtworks.com/radar/languages-and-frameworks/pydantic-ai)
- **Time:** ~1 hour 25 minutes
- **Radar edition:** April 2025 and November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know [[Pydantic]], and have called an LLM from Python.

---

## Current state (late 2026)

Many agent frameworks grew fast and piled up abstractions that teams found hard to debug. Pydantic AI, from the team behind Pydantic, takes a lighter approach: an agent is a typed Python object with a model, instructions, tools and a structured output described by a Pydantic model, so mistakes surface as type or validation errors. It works with all major model providers, traces through OpenTelemetry, and has built-in evaluation tools. It reached version 1.0 in September 2025, with a promise of API stability. The Radar put it in Assess in April 2025 and in Trial in November 2025, noting easier MCP support and the newer AG-UI and A2A protocols. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Know what Pydantic AI offers, and what its 1.0 release promised.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/pydantic-ai) (~2 min for both versions) — the 2025 Assess version for its design goals, the November version for its maturity and protocol support.
- [ ] **~15 min** · Read: [Pydantic AI v1](https://pydantic.dev/articles/pydantic-ai-v1) (Samuel Colvin, Sep 2025, ~4 min) — what the framework is for, and what stability promises came with 1.0.

## Level 2 — Build an agent (~65 min)

Write a typed agent with tools, and watch it run.

- [ ] **~15 min** · Skim: [Pydantic AI](https://ai.pydantic.dev/) (Pydantic docs) — the overview and its examples of agents, tools, dependencies and structured output.
- [ ] **~50 min** · **Do:** Build an agent that answers questions about some data of yours, like a CSV of expenses. Give it one tool to query the data, a dependency that passes in the data source, and a Pydantic model for its answer. Send its traces to an OpenTelemetry backend, or to Logfire as the [docs](https://ai.pydantic.dev/logfire/) describe, and follow one run step by step. Then connect it to an MCP server you already use, as a second source of tools. Done when the agent returns a validated answer, and you can explain each step of its trace.

## Wrap-up

This plan covers it for a generalist. A heavier framework for stateful, graph-based agent workflows is covered in [[LangGraph]].

## Review the blip

- [ ] **~5 min** · Re-read [Pydantic AI](https://www.thoughtworks.com/radar/languages-and-frameworks/pydantic-ai) now that you know the topic.

## Related blips

- **[[Pydantic]]**: the validation library that Pydantic AI is built on, used to type tools and outputs.
- **[[AG-UI Protocol]]**: a protocol for connecting agents to user interfaces, which Pydantic AI supports.
- **[[OpenTelemetry]]**: the standard Pydantic AI uses for observability.
- **[[Model Context Protocol (MCP)]]**: Pydantic AI makes it easy to build MCP servers and clients.
