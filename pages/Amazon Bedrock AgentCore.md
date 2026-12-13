- **Blip:** [Amazon Bedrock AgentCore](https://www.thoughtworks.com/radar/platforms/aws-bedrock-agentcore)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an LLM agent is, and the basics of AWS.

---

## Current state (late 2026)

AWS launched Bedrock AgentCore in preview in July 2025, and made it generally available that autumn: a set of managed services for running agents in production, like a runtime that isolates each session in its own microVM, memory, a gateway for tools, identity and observability. It works with agents built in any framework and with any model. Google and Microsoft offer similar platforms. The April 2026 Radar put it in Trial with specific advice: use AgentCore for production concerns, like isolation, security and observability, but keep the orchestration logic in your own framework, such as [[LangGraph]], so you're not locked into a vendor's way of building agents. The November 2026 Radar took the broader view in [[Managed agents runtime]]. AgentCore itself isn't in it.

## Level 1 — What it is (~25 min)

Name AgentCore's services, and what each one takes off your hands.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/aws-bedrock-agentcore) (~1 min) — the advice to use the runtime first and keep orchestration in your own framework.
- [ ] **~20 min** · Read: [Overview](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html) (AgentCore docs, ~6 min) — the services (Runtime, Memory, Gateway, Identity, Observability and others), and what each one is for.

## Level 2 — Runtime first (~50 min)

See how an agent built with an open framework runs on AgentCore, and decide what belongs where.

- [ ] **~30 min** · Read: [Building Production-Ready AI Agents with LangGraph and Amazon Bedrock AgentCore](https://dev.to/aws/building-production-ready-ai-agents-with-langgraph-and-amazon-bedrock-agentcore-4h5k) (Danilo Poccia, AWS, Sep 2025, ~10 min) — an AWS developer advocate takes a LangGraph agent to AgentCore: the code stays in LangGraph, and AgentCore adds the runtime, memory and tools. It's from AWS, so read it for the architecture.
- [ ] **~20 min** · **Do:** Take an agent you've built or used, and list its production concerns: session isolation, credentials for tools, memory across sessions, tracing, scaling. Next to each, write whether you'd hand it to a managed runtime like AgentCore or keep it in your code, and why. Then mark the parts you'd never move to a vendor, like the orchestration logic. If you have an AWS account, deploy a small agent to AgentCore Runtime to check your assumptions.

## Wrap-up

This plan covers it for a generalist. Running agents on managed infrastructure, whoever provides it, is covered in [[Managed agents runtime]], and Anthropic's comparable service in [[Claude Managed Agents]].

## Review the blip

- [ ] **~5 min** · Re-read [Amazon Bedrock AgentCore](https://www.thoughtworks.com/radar/platforms/aws-bedrock-agentcore) now that you know the topic.

## Related blips

- **[[GCP Vertex AI Agent Builder]]**: Google's comparable platform for building and running agents.
- **[[LangGraph]]**: the framework the blip recommends for keeping orchestration logic outside the platform.
