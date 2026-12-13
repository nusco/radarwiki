- **Blip:** [Agent Development Kit (ADK)](https://www.thoughtworks.com/radar/languages-and-frameworks/agent-development-kit-adk)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** November 2025 and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what an LLM agent is, and that you can write Python.

---

## Current state (late 2026)

Google released the Agent Development Kit (ADK) as open source in April 2025: a framework for building agents with familiar software abstractions (agents as classes, tools as functions, workflows as composable patterns), plus a CLI, a local web UI for debugging, and evaluation tools. It's model-agnostic, but it's most at home on Google Cloud, and it supports the [[Agent-to-Agent (A2A) Protocol]] for agents that talk to each other. The Radar put it in Assess in November 2025 and in Trial in April 2026, as its ecosystem matured and it gained more languages. Every big vendor now has a framework like this (Microsoft, Amazon, OpenAI, Anthropic), and open-source options like [[LangGraph]] and [[CrewAI]] remain strong. Parts of ADK are still pre-GA. It isn't in the November 2026 Radar.

## Level 1 — What it is (~25 min)

Know what ADK offers, and how it compares with other agent frameworks.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/agent-development-kit-adk) (~3 min for both versions) — read November 2025 for what it is, and April 2026 for the crowded field of vendor frameworks.
- [ ] **~20 min** · Read: [Agent Development Kit: Making it easy to build multi-agent applications](https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/) (Google Developers Blog, Apr 2025, ~8 min) — the launch post: the building blocks, multi-agent composition, and the tools for running, debugging and evaluating agents. It's a vendor announcement, so read it for the design.

## Level 2 — Build an agent (~50 min)

Build a small agent with a tool, and debug it in ADK's web UI.

- [ ] **~50 min** · **Do:** Follow the [Python quickstart](https://adk.dev/get-started/python/) (ADK docs) to create an agent with one tool, and run it with `adk web`. Then add a second tool and a second agent that the first one delegates to, and watch the events in the web UI. Done when you can say what ADK gave you for free, and what you'd miss compared with a framework you know.

## Wrap-up

This plan covers it for a generalist. If you're on Google Cloud, the next step is deploying an ADK agent to its managed runtime. Other ways to run agents in production are covered in [[Amazon Bedrock AgentCore]] and [[Managed agents runtime]].

## Review the blip

- [ ] **~5 min** · Re-read [Agent Development Kit (ADK)](https://www.thoughtworks.com/radar/languages-and-frameworks/agent-development-kit-adk) now that you know the topic.

## Related blips

- **[[LangGraph]]**: an open-source agent framework, one of the portable alternatives the blip names.
- **[[CrewAI]]**: another open-source framework for multi-agent systems, also compared with ADK.
