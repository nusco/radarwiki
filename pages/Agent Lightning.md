- **Blip:** [Agent Lightning](https://www.thoughtworks.com/radar/languages-and-frameworks/agent-lightning)
- **Time:** ~50 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan builds on [[Agentic reinforcement learning environments]]. A generalist's plan: the goal is to understand how Agent Lightning improves existing agents, not to train one.

---

## Current state (late 2026)

Most agent frameworks help you build an agent, not improve it once it's running. Microsoft Research released Agent Lightning in August 2025 to fill that gap: it collects traces from an agent built with almost any framework, and uses them to improve it, through prompt optimization, supervised fine-tuning or reinforcement learning, without rewriting the agent. The key idea, *training-agent disaggregation*, puts a server that manages training between the training system and a client that runs alongside the agent and reports its traces. The April 2026 Radar put it in Assess for teams with established agent deployments. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Explain how Agent Lightning separates training from the agent.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/agent-lightning) (~1 min) — the three ways it improves agents, and the server and client that make it framework-agnostic.
- [ ] **~20 min** · Read: [Agent Lightning: Adding reinforcement learning to AI agents without code rewrites](https://www.microsoft.com/en-us/research/blog/agent-lightning-adding-reinforcement-learning-to-ai-agents-without-code-rewrites/) (Microsoft Research, Dec 2025, ~7 min) — the research team's explanation: how an agent's run is turned into training data, and why the agent's code doesn't have to change.

## Level 2 — Would it help your agent? (~25 min)

Judge whether an agent you know could be improved this way.

- [ ] **~10 min** · Skim: [Agent Lightning](https://github.com/microsoft/agent-lightning) (README) — the supported frameworks and algorithms, and the examples.
- [ ] **~15 min** · **Do:** Pick an agent you've built or used. Write down what a "good run" means for it, and whether you could score runs automatically. Then decide which of the three methods would fit: prompt optimization (cheap, no model training), fine-tuning, or reinforcement learning (needs a reward and a model you can train). Done when you can say whether it's worth trying, and what you'd need first.

## Wrap-up

This plan covers it for a generalist. The research paper behind it is [Agent Lightning: Train ANY AI Agents with Reinforcement Learning](https://arxiv.org/abs/2508.03680) (Aug 2025).

## Review the blip

- [ ] **~5 min** · Re-read [Agent Lightning](https://www.thoughtworks.com/radar/languages-and-frameworks/agent-lightning) now that you know the topic.

## Related blips

- **[[Agentic reinforcement learning environments]]**: the training approach that Agent Lightning makes available to existing agents.
- **[[Microsoft Autogen]]**: one of the agent frameworks Agent Lightning supports without code changes.
- **[[CrewAI]]**: another supported framework.
