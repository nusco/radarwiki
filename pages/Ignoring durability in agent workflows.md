- **Blip:** [Ignoring durability in agent workflows](https://www.thoughtworks.com/radar/techniques/ignoring-durability-in-agent-workflows)
- **Time:** ~1 hour 50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Caution
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what durable execution is, as covered in [[Temporal]], and that you've built a simple LLM agent.

---

## Current state (late 2026)

Agents built in 2024–2025 often ran as a single process: if an LLM call timed out or the server restarted halfway through, the whole task was lost. That's fine for a demo, and painful for a workflow that runs for hours, costs money in tokens, or waits days for a human approval. The April 2026 Radar called ignoring this an anti-pattern. The fix is durable execution, which is now built into agent frameworks such as LangGraph and Pydantic AI, with platforms such as Temporal, Restate and Golem for heavier needs. It isn't in the November 2026 Radar.

## Level 1 — The anti-pattern (~10 min)

Say why agents need durability more than most code, and where to start.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/ignoring-durability-in-agent-workflows) (~2 min) — why agents fail in production, what durable execution gives them, and the advice: start with your framework's built-in support, and move to a platform when workflows get critical.

## Level 2 — Durable agents (~1 hour 10 min)

Hear how a framework author thinks about durability for agents.

- [ ] **~1 hour 10 min** · Listen: [Episode 71: Durable Agents](https://hugobowne.substack.com/p/episode-71-durable-agents-how-to) (Hugo Bowne-Anderson with Samuel Colvin, Vanishing Gradients, Feb 2026, 51 min) — cited by the blip. The creator of Pydantic AI on why agents still need good engineering practice, where durability matters and where it doesn't, and how durable execution fits into an agent framework.

## Level 3 — Make an agent durable (~30 min)

Crash an agent mid-task, and resume it.

- [ ] **~30 min** · **Do:** Take a small multi-step agent, or write one with a few tool calls. Add durable execution with your framework's built-in support, such as [LangGraph's persistence](https://docs.langchain.com/oss/python/langgraph/persistence) or [Pydantic AI with DBOS](https://pydantic.dev/docs/ai/capabilities/durable_execution/dbos/). Start a run, kill the process halfway, and restart it. Done when the agent resumes where it stopped, without repeating the LLM and tool calls it had already made.

## Wrap-up

This plan covers it. The durable computing platforms the blip mentions have their own plans: [[Temporal]], [[Restate]] and [[Golem]]. Thoughtworks also has a podcast episode on [durable computing in general](https://www.thoughtworks.com/en-us/insights/podcasts/technology-podcasts/durable-computing-what-why-now) (Mar 2026).

## Review the blip

- [ ] **~5 min** · Re-read [Ignoring durability in agent workflows](https://www.thoughtworks.com/radar/techniques/ignoring-durability-in-agent-workflows) now that you know the topic.

## Related blips

- **[[LangGraph]]**: an agent framework with built-in durable execution.
- **[[Pydantic AI]]**: an agent framework that supports durable execution through integrations such as DBOS.
- **[[Temporal]]**: a durable execution platform that also supports agents.
- **[[Restate]]**: another durable execution platform the blip names.
- **[[Golem]]**: a durable computing platform with support for agents.
