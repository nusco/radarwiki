- **Blip:** [Mastra](https://www.thoughtworks.com/radar/languages-and-frameworks/mastra)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you write TypeScript, and that you know what an LLM agent is.

---

## Current state (late 2026)

Most agent frameworks started in Python, so web teams building AI features in TypeScript often had to run a separate Python service. Mastra, an open-source TypeScript framework first released in 2024, offers the same building blocks natively: agents, a graph-based workflow engine that can pause for a human and resume, access to many model providers, RAG and memory, MCP servers, and built-in evaluation and tracing, with a local playground for development. It grew quickly into one of the most popular agent frameworks on GitHub. The April 2026 Radar put it in Assess for teams already invested in TypeScript, Node.js or Next.js. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Know what Mastra offers, and who it's for.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/mastra) (~1 min) — the building blocks, and the case for keeping the AI layer in TypeScript.
- [ ] **~10 min** · Skim: [Mastra](https://github.com/mastra-ai/mastra) (README) — the features, and how agents, workflows and tools fit together.

## Level 2 — Build an agent (~50 min)

Build a small agent and a workflow in TypeScript.

- [ ] **~50 min** · **Do:** Follow [Get started with Mastra](https://mastra.ai/docs) (Mastra docs) to create a project with `npm create mastra@latest`, and open the local playground. Give the example agent a tool of your own, like a lookup in a JSON file. Then build a two-step workflow that calls the agent and checks its answer. Done when you can say how it compares with a Python agent framework you know, or with calling a model API directly.

## Wrap-up

This plan covers it for a generalist. If your web application already runs on Node.js, the next step is to move one AI feature into Mastra, and look at its tracing and evaluation tools.

## Review the blip

- [ ] **~5 min** · Re-read [Mastra](https://www.thoughtworks.com/radar/languages-and-frameworks/mastra) now that you know the topic.

## Related blips

- **[[Node.js]]**: the runtime that Mastra lets teams keep for their AI layer.
- **[[Next.js]]**: a web framework that Mastra integrates with, so AI features can live in the same application.
