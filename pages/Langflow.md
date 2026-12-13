- **Blip:** [Langflow](https://www.thoughtworks.com/radar/languages-and-frameworks/langflow)
- **Time:** ~55 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know what an LLM workflow or agent is, with prompts, tools and retrieval.

---

## Current state (late 2026)

Langflow is an open-source, low-code platform for building LLM workflows and agents by dragging components onto a canvas, like prompts, models, tools, vector stores and memory, with custom Python where needed. It started on top of LangChain, and its flows can be exported and versioned as code. It changed hands twice: DataStax acquired its creator in 2024, and IBM acquired DataStax in 2025. The November 2025 Radar put it in Assess for prototyping agentic applications, with its usual caution about low-code platforms. Since then, Langflow has had several critical security flaws that let attackers run code on exposed servers without logging in, some of them actively exploited, so any deployment needs prompt patching and should not be reachable from the internet. It isn't in the 2026 Radars.

## Level 1 — What it is, and its risks (~20 min)

Know what Langflow is for, and why deploying it needs care.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/langflow) (~1 min) — visual workflows, prototyping, and the low-code caution.
- [ ] **~15 min** · Read: [IBM's agentic AI platform is under active attack](https://theregister.com/security/2026/08/05/ibms-agentic-ai-platform-is-under-active-attack-patch-now/5283535) (Brandon Vigliarolo, The Register, Aug 2026, ~5 min) — one of Langflow's critical vulnerabilities, and the history of earlier ones. A tool that runs arbitrary code by design is a valuable target.

## Level 2 — Prototype a flow (~35 min)

Build an agent visually, and look at what it turns into as code.

- [ ] **~35 min** · **Do:** Install the latest version of Langflow on your machine, bound to localhost only, and follow the [Quickstart](https://docs.langflow.org/get-started-quickstart) (Langflow docs) to build a simple agent with a tool. Export the flow as JSON and look at it. Done when you can say whether you'd use it to prototype with non-developers, and what you'd need before putting a flow into production.

## Wrap-up

This plan covers it for a generalist. A similar visual tool, focused on automation across services, is covered in [[n8n]].

## Review the blip

- [ ] **~5 min** · Re-read [Langflow](https://www.thoughtworks.com/radar/languages-and-frameworks/langflow) now that you know the topic.

## Related blips

- **[[Bounded low-code platforms]]**: the Radar's advice to use low-code platforms only within clear limits, which applies to Langflow.
