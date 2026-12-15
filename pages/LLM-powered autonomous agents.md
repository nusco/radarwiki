- **Blip:** [LLM-powered autonomous agents](https://www.thoughtworks.com/radar/techniques/llm-powered-autonomous-agents)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** September 2023 to October 2024 (three editions)
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-14
- **Status:** #undone

A short plan for a foundational topic, because its early tools are gone, but the idea behind them is the base of every coding agent in this wiki.

---

## Current state (late 2026)

In 2023, AutoGPT, BabyAGI and GPT-Engineer went viral by letting an LLM pursue a goal on its own: plan, act, check the result, repeat. They were unreliable and expensive, and the Radar kept the technique in *Assess* for three editions, while the focus moved to multi-agent frameworks like AutoGen and CrewAI. The early demos faded: GPT-Engineer's team went on to build the commercial Lovable, and Microsoft put AutoGen in maintenance mode in October 2025, replacing it with Microsoft Agent Framework. But the idea won. By 2025, "agent" had settled on a simple meaning, an LLM that calls tools in a loop to reach a goal, and it's the design of today's coding agents. The Radar dropped this broad blip after October 2024, and now covers agents through many narrower blips.

## Level 1 — What an agent is (~25 min)

Define an LLM agent, and tell how the idea grew from 2023 to today.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/llm-powered-autonomous-agents) (~5 min for all versions) — read all three, oldest first: single agents in 2023, multi-agent frameworks in 2024, and the warnings about loops and runaway behavior.
- [ ] **~15 min** · Read: [I think "agent" may finally have a widely enough agreed upon definition to be useful jargon now](https://simonwillison.net/2025/Sep/18/agents/) (Simon Willison, Sep 2025, ~5 min) — why "agent" was a confusing word for years, and the definition that won: "an LLM agent runs tools in a loop to achieve a goal." Keep it in mind when you read the older material below.

## Level 2 — How agents are built (~45 min)

Name the parts of an agent, planning, memory and tools, and see them in the 2023 demos the blip cites.

- [ ] **~45 min** · Read: [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) (Lilian Weng, Jun 2023, ~31 min in full) — the article that gave the technique its name, and still the clearest map of how an agent works. Read the introduction, "Agent System Overview", "Component One: Planning" (where ReAct and self-reflection come in), "Component Three: Tool Use" and "Challenges". In "Proof-of-Concept Examples", skim the AutoGPT and GPT-Engineer prompts, the tools the blip names. Skip "Component Two: Memory" and the other case studies, which are research-level.

## Wrap-up

This plan covers the topic as background. When to use a predefined workflow and when to let an agent direct itself is covered in [[LangGraph]], and coding agents, the agents that matter most to a developer today, start in [[Software engineering agents]].

The multi-agent frameworks that the blip names, AutoGen and CrewAI, are left out: AutoGen is in maintenance mode, and building your own agents deserves a path of its own.

## Review the blip

- [ ] **~5 min** · Re-read [LLM-powered autonomous agents](https://www.thoughtworks.com/radar/techniques/llm-powered-autonomous-agents) now that you know the topic.

## Related blips

- **[[ReAct prompting]]**: the reason-then-act pattern behind the loop that these agents run.
- **[[LangGraph]]**: the library the October 2024 blip suggests for more control over how agents interact.
- **[[CrewAI]]**: a framework for building teams of agents that collaborate on a task.
- **[[Arize Phoenix]]**: an observability platform for tracing and evaluating agentic applications.
