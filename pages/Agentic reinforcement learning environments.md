- **Blip:** [Agentic reinforcement learning environments](https://www.thoughtworks.com/radar/techniques/agentic-reinforcement-learning-environments)
- **Time:** ~1 hour 25 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know, roughly, how LLMs are trained: pretraining, then fine-tuning.

A generalist's plan: it explains the idea and the vocabulary, not how to train a model.

---

## Current state (late 2026)

In 2025, reinforcement learning from verifiable rewards (RLVR) became the main way AI labs improved their models: instead of learning from human ratings, a model practices on tasks whose results can be checked automatically, like code that must pass tests. For agents, the practice ground is an *environment*: a task, the tools the agent can use, and a way to score each attempt. The labs build most of these environments, but companies outside them, like Cursor with its Composer model, have trained their own models in their own product environments. Open frameworks and environment hubs keep appearing. The technique isn't in the November 2026 Radar, and it's still a specialist's topic.

## Level 1 — What it is (~25 min)

Explain what an RL environment is, and why verifiable rewards changed how models are trained.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/agentic-reinforcement-learning-environments) (~2 min) — what an environment provides (context, tools, feedback), and the frameworks emerging around it.
- [ ] **~10 min** · Read: [2025 LLM Year in Review](https://karpathy.bearblog.dev/year-in-review-2025/) (Andrej Karpathy, ~3 min for this section) — read only section 1, "Reinforcement Learning from Verifiable Rewards (RLVR)", linked by the blip. It explains how RLVR became the stage of training that soaked up the labs' compute, and why its rewards are hard to game.
- [ ] **~10 min** · Read: [Composer: Building a fast frontier model with RL](https://cursor.com/blog/composer) (Cursor, Oct 2025, ~4 min) — cited by the blip. A product team trained its own coding model with RL inside its own tools and codebases, which is the blip's example of the technique outside the labs.

## Level 2 — How environments are built (~40 min)

Name the parts of an agentic RL workflow, and how an environment scores an agent.

- [ ] **~40 min** · Read: [What are RL environments and how to build them](https://unsloth.ai/blog/rl-environments) (Unsloth and NVIDIA, Mar 2026, ~13 min) — cited by the blip. It compares RL with supervised fine-tuning, then shows the pieces of an environment: actions, state, success criteria and verifiers. Skip the code if you don't plan to train a model.

## Level 3 — Design one on paper (~20 min)

Think through what an environment for your own domain would need.

- [ ] **~20 min** · **Do:** Pick a multi-step task from your work that an agent could do, like triaging a bug report or reconciling two spreadsheets. Write down the environment: what the agent sees, which tools it can call, and how you'd check the result automatically. Then try to break your reward: how could an agent score well without doing the task right? Done when you have at least one way to make the reward harder to game.

## Wrap-up

This plan covers it for a generalist. Building real environments takes ML infrastructure and expertise. If your organization wants to try, start from a framework such as [[Agent Lightning]], NVIDIA's [NeMo Gym](https://github.com/NVIDIA-NeMo/Gym), or Prime Intellect's [environments hub](https://docs.primeintellect.ai/tutorials-environments/environments). For the research landscape, the blip links a [survey of agentic RL](https://arxiv.org/abs/2509.02547) (Sep 2025), which is long and academic.

## Review the blip

- [ ] **~5 min** · Re-read [Agentic reinforcement learning environments](https://www.thoughtworks.com/radar/techniques/agentic-reinforcement-learning-environments) now that you know the topic.

## Related blips

- **[[Agent Lightning]]**: a framework that adds reinforcement learning to existing agents, one of the tools the blip lists for building environments.
