- **Blip:** [CrewAI](https://www.thoughtworks.com/radar/languages-and-frameworks/crewai)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[LLM-powered autonomous agents]], and assumes that you can write Python. The exercise needs an LLM API key.

---

## Current state (late 2026)

CrewAI is an open-source Python framework, started in late 2023 by João Moura, for multi-agent systems: you define agents with a role, a goal and tools, give them tasks, and let a "crew" of them collaborate. It became one of the most popular agent frameworks, and it added Flows, event-driven workflows that wrap crews in explicit, controllable steps, as production teams asked for more predictability than free collaboration between agents gives. The company behind it sells an enterprise platform for deploying and monitoring crews. It competes with LangGraph, Google's [[Agent Development Kit (ADK)]], Pydantic AI and the agent SDKs of the model providers. Its "team of specialists" metaphor is easy to start with, but whether you need several agents at all is a fair question for each problem.

## Level 1 — What it is (~20 min)

Know CrewAI's building blocks, and the difference between crews and flows.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/crewai) (~1 min) — the crew metaphor, the enterprise offering and the production uses.
- [ ] **~15 min** · Read: [Introduction](https://docs.crewai.com/en/introduction) (CrewAI docs, ~5 min) — agents, tasks, crews and flows, and when to use each.

## Level 2 — Build a crew (~55 min)

Build a small crew, and see how the agents work together.

- [ ] **~55 min** · **Do:** Follow the [Quickstart](https://docs.crewai.com/en/quickstart) (CrewAI docs) to create and run a crew with two agents, such as a researcher and a writer. Run it a few times on a topic you know, and read the agents' intermediate steps. Then solve the same problem with a single agent and one well-written prompt. Done when you can say what the crew gave you that the single agent didn't, and what it cost in time and tokens.

## Wrap-up

This plan covers it. Many alternatives have their own plans, such as [[Agent Development Kit (ADK)]], [[LangGraph]] and [[Pydantic AI]].

## Review the blip

- [ ] **~5 min** · Re-read [CrewAI](https://www.thoughtworks.com/radar/languages-and-frameworks/crewai) now that you know the topic.

## Related blips

- **[[LLM-powered autonomous agents]]**: the technique under which the Radar mentioned CrewAI before.
