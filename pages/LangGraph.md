- **Blip:** [LangGraph](https://www.thoughtworks.com/radar/languages-and-frameworks/langgraph)
- **Time:** ~1 hour 55 minutes
- **Radar edition:** April 2025 to April 2026 (three editions)
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an LLM agent is, and that you can write Python.

---

## Current state (late 2026)

LangGraph, from the team behind LangChain, came out in 2024 as a lower-level framework for agents: you model an agent or a group of agents as a graph of nodes and edges over a shared state, with persistence, streaming and human-in-the-loop built in. The Radar put it in Trial in April 2025 and in Adopt in November 2025, then moved it back to Trial in April 2026: teams found that a rigid graph with a large shared state isn't always the best start, and that simpler agents that call each other in code, as in [[Pydantic AI]], are often leaner and easier to test. LangGraph is still widely used, including as the base of [[Deep Agents]], and many platforms support it. It isn't in the November 2026 Radar.

## Level 1 — Workflows and agents (~40 min)

Tell when a predefined graph helps, and when it gets in the way.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/langgraph) (~4 min for all versions) — read the 2025 versions for what LangGraph offers, then April 2026 for why it left Adopt.
- [ ] **~35 min** · Read: [Building effective AI agents](https://www.anthropic.com/engineering/building-effective-agents) (Erik Schluntz and Barry Zhang, Anthropic, Dec 2024, ~11 min) — the widely cited distinction between *workflows*, with predefined paths, and *agents* that direct themselves, with the common patterns of each and the advice to start simple. Some tool details are dated, but the patterns aren't. Keep the Radar's point in mind: which of these patterns need a graph?

## Level 2 — Build with it (~1 hour 10 min)

Build a small agent as a LangGraph graph, and see what the framework gives you.

- [ ] **~10 min** · Skim: [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) (LangChain docs) — the core benefits it claims: durable execution, streaming, human-in-the-loop and memory.
- [ ] **~1 hour** · **Do:** Follow the [Quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart) (LangChain docs) to build an agent with tools as a graph. Then add a step that pauses for human approval before a tool runs. Finally, sketch how you'd write the same agent without a graph, as plain functions calling each other. Done when you can say which version you'd rather test and debug.

## Wrap-up

This plan covers it. Making a LangGraph agent survive crashes is covered in [[Ignoring durability in agent workflows]], and a ready-made agent built on it in [[Deep Agents]].

## Review the blip

- [ ] **~5 min** · Re-read [LangGraph](https://www.thoughtworks.com/radar/languages-and-frameworks/langgraph) now that you know the topic.

## Related blips

- **[[Pydantic AI]]**: the simpler, code-first approach that the April 2026 blip compares LangGraph with.
