- **Blip:** [GCP Vertex AI Agent Builder](https://www.thoughtworks.com/radar/platforms/gcp-vertex-ai-agent-builder)
- **Time:** ~40 minutes
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Agent Development Kit (ADK)]], Google's framework for writing agents in code.

---

## Current state (late 2026)

Vertex AI Agent Builder was Google Cloud's set of services for building and running AI agents: a no-code builder for simple agents, search and grounding over enterprise data through connectors, and later a managed runtime, Agent Engine, for agents written in code with frameworks like ADK. In April 2026, Google folded Vertex AI into a new brand, [Gemini Enterprise Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform), and Agent Builder became part of it, with some features renamed. The idea is the same as competitors like [[Amazon Bedrock AgentCore]] and [[Databricks Agent Bricks]]: a cloud provider's managed platform to build, deploy, connect and govern agents near your data.

## Level 1 — What it is (~25 min)

Know what Google's agent platform offers, under its current name.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/gcp-vertex-ai-agent-builder) (~1 min) — natural-language and code-first agents, enterprise connectors, and quick prototyping.
- [ ] **~20 min** · Read: [Introducing Gemini Enterprise Agent Platform](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform) (Google Cloud, Apr 2026, ~9 min) — what Vertex AI and Agent Builder became: the components for building, running and governing agents. Read it as a vendor's announcement, and note which parts are managed infrastructure and which are frameworks.

## Level 2 — Compare the clouds (~10 min)

Know how cloud agent platforms differ, and what they lock you into.

- [ ] **~10 min** · **Do:** For an agent you'd like to build, such as a support assistant over your company's documents, list what you'd need from a platform: model access, a runtime, connectors to your data, memory, evaluation and access control. Mark which of these Google's platform provides, and which you could take with you to another cloud, like ADK code. Done when you can say how locked in you'd be.

## Wrap-up

This plan covers it. Writing the agents themselves is covered in [[Agent Development Kit (ADK)]].

## Review the blip

- [ ] **~5 min** · Re-read [GCP Vertex AI Agent Builder](https://www.thoughtworks.com/radar/platforms/gcp-vertex-ai-agent-builder) now that you know the topic.

## Related blips

- **[[Agent Development Kit (ADK)]]**: Google's framework for code-first agents, which run on its agent platform.
- **[[Amazon Bedrock AgentCore]]**: AWS's comparable platform for running agents.
