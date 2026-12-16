- **Blip:** [Microsoft Autogen](https://www.thoughtworks.com/radar/languages-and-frameworks/microsoft-autogen)
- **Time:** ~30 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[LLM-powered autonomous agents]].

---

## Current state (late 2026)

AutoGen was an open-source framework from Microsoft Research, released in 2023, that made multi-agent systems popular: several LLM agents, each with a role, talking to each other and to humans to solve a task. It went through a turbulent history. In late 2024 some of its original creators forked it as AG2, which continues as a community project, while Microsoft rewrote AutoGen as version 0.4. Then, in October 2025, Microsoft announced the [Microsoft Agent Framework](https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/), which merges AutoGen's ideas with Semantic Kernel, its enterprise framework, and published guides to migrate from both. AutoGen's repository was archived in November 2026. So don't start new projects on AutoGen: use Agent Framework, AG2, or one of the many other agent frameworks.

## Level 1 — What happened (~25 min)

Know what AutoGen introduced, and what replaced it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/microsoft-autogen) (~1 min) — multi-agent collaboration, and agents that each represent a skill.
- [ ] **~20 min** · Read: [Introducing Microsoft Agent Framework](https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/) (Microsoft Foundry blog, Oct 2025, ~8 min for the first sections) — how the successor combines AutoGen's multi-agent patterns with Semantic Kernel's enterprise features. Read it as a vendor's announcement, and skim the code.

## Wrap-up

This plan covers it: the framework is archived. Other agent frameworks have their own plans, such as [[CrewAI]], [[LangGraph]] and [[Agent Development Kit (ADK)]].

## Review the blip

- [ ] **~5 min** · Re-read [Microsoft Autogen](https://www.thoughtworks.com/radar/languages-and-frameworks/microsoft-autogen) now that you know the topic.

## Related blips

- **[[LlamaIndex]]**: the Radar lists it as related, as another framework for building LLM applications, with agents of its own.
