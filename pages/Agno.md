- **Blip:** [Agno](https://www.thoughtworks.com/radar/languages-and-frameworks/agno)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you've built an agent with a Python framework, as in [[Pydantic AI]].

---

## Current state (late 2026)

Agno, an open-source Python framework, started in 2022 as Phidata and was renamed in early 2025. It builds agents, teams of agents and step-by-step workflows, with built-in memory, knowledge, session storage and human-in-the-loop, and it's known for very fast agent startup and low memory use. Its runtime, AgentOS, serves agents as a FastAPI application, with a control plane for testing, monitoring and managing them. The November 2025 Radar put it in Assess. Since then, Agno has moved further toward a platform: it now calls itself a "self-managing agent platform" that runs agents as durable services, can host agents built with other SDKs, and is set up mostly through coding agents. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what Agno and AgentOS add to building agents.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/agno) (~1 min) — autonomous agents and workflows, efficiency, and AgentOS.
- [ ] **~10 min** · Skim: [Agno](https://github.com/agno-agi/agno) (README) — how the project describes itself today, and what's included.

## Level 2 — Serve an agent (~40 min)

Run an agent as a service, and manage it from the control plane.

- [ ] **~40 min** · **Do:** Following [What is AgentOS?](https://docs.agno.com/agent-os/introduction) (Agno docs), serve a simple agent with session storage through AgentOS on your machine, and connect it to the control plane. Chat with it, look at its sessions and traces, then call the same agent through the API. Done when you can say what AgentOS gives you that you'd otherwise build yourself around an agent framework.

## Wrap-up

This plan covers it for a generalist. Agno changes fast, so check its current docs before relying on any feature.

## Review the blip

- [ ] **~5 min** · Re-read [Agno](https://www.thoughtworks.com/radar/languages-and-frameworks/agno) now that you know the topic.

## Related blips

- **[[Pydantic AI]]**: another lightweight Python framework for production agents, focused on type safety.
- **[[LangGraph]]**: a framework for stateful, multi-step agent workflows, an alternative to Agno's workflows.
