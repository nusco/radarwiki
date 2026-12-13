- **Blip:** [Databricks Agent Bricks](https://www.thoughtworks.com/radar/platforms/databricks-agent-bricks)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: Agent Bricks matters mostly to teams already on Databricks.

---

## Current state (late 2026)

Databricks introduced Agent Bricks in June 2025: you describe a task in plain language, like answering questions from a set of documents or extracting fields from contracts, connect your data, and the platform builds the agent, generates an evaluation suite (with synthetic data if needed) and tunes the agent for quality and cost. The April 2026 Radar put it in Assess for teams already invested in Databricks. Since then, Databricks has widened the name: by late 2026 Agent Bricks is its whole agent developer platform, with a runtime for agents built in any framework, sandboxes, memory and tracing, next to the original prebuilt, auto-optimized agents. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Explain the declarative approach: describe the task, and let the platform evaluate and tune the agent.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/databricks-agent-bricks) (~1 min) — prebuilt components for common patterns, and the declarative approach.
- [ ] **~20 min** · Read: [Introducing Agent Bricks](https://www.databricks.com/blog/introducing-agent-bricks) (Databricks, Jun 2025, ~6 min) — the launch post: why agent projects stall in tuning, and how Agent Bricks generates task-specific evaluations and optimizes against them. It's a product announcement, so read it for the workflow.

## Level 2 — Would it fit? (~20 min)

See what the platform has become, and judge it for a real use case.

- [ ] **~5 min** · Skim: [Develop agents on Databricks](https://docs.databricks.com/aws/en/agents) (Databricks docs) — what Agent Bricks covers today, from deployment to tracing.
- [ ] **~15 min** · **Do:** Pick an agent use case you know, like a support chatbot over internal documents. Write down what you'd have to build yourself with a framework (retrieval, evaluation, tuning, hosting) and what Agent Bricks would take over. Then note what you'd give up: control, portability, and dependence on Databricks. Done when you can say for which kind of team it's a good fit.

## Wrap-up

This plan covers it for a generalist. If you're on Databricks, the next step is to try the knowledge assistant on a small set of your own documents.

## Review the blip

- [ ] **~5 min** · Re-read [Databricks Agent Bricks](https://www.thoughtworks.com/radar/platforms/databricks-agent-bricks) now that you know the topic.

## Related blips

- **[[GCP Vertex AI Agent Builder]]**: Google's comparable way to build agents inside its own data and AI platform.
- **[[Amazon Bedrock AgentCore]]**: AWS's platform for running agents, which, like Agent Bricks today, works with agents built in any framework.
