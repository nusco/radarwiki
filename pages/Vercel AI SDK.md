- **Blip:** [Vercel AI SDK](https://www.thoughtworks.com/radar/languages-and-frameworks/vercel-ai-sdk)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know TypeScript and React, and have called an LLM API.

---

## Current state (late 2026)

Every model provider has its own API and SDK, and streaming responses into a web interface takes plumbing. The AI SDK, an open-source TypeScript toolkit from Vercel, addresses both: AI SDK Core gives one API for text generation, structured output and tool calling across providers, and AI SDK UI handles streaming and chat state in React, Vue, Svelte and Next.js. The November 2025 Radar put it in Assess for teams already in the TypeScript and Next.js ecosystem. It has grown fast since, into one of the most downloaded AI libraries: version 6 (December 2025) added agents, tool approvals and full MCP support, and version 7 (June 2026) focused on production agents, with durability, sandboxes, observability and integration with agent harnesses like Claude Code and Codex. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what the two halves of the SDK do.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/vercel-ai-sdk) (~1 min) — Core for model calls, UI for streaming interfaces.
- [ ] **~10 min** · Read: [AI SDK](https://ai-sdk.dev/docs/introduction) (AI SDK docs, ~4 min) — the unified provider API, and the libraries for each part of an app.

## Level 2 — Build a chat app with a tool (~45 min)

Stream answers into a web interface, and let the model call a tool.

- [ ] **~45 min** · **Do:** Follow [Next.js App Router](https://ai-sdk.dev/docs/getting-started/nextjs-app-router) (AI SDK docs) to build a streaming chatbot with a tool. Then switch to a different model provider by changing one line, and ask for a structured answer validated by a schema. Done when the app works with both providers, and you can say what you'd have written yourself without the SDK.

## Wrap-up

This plan covers it for a generalist. A library for building richer chat interfaces on top of it is covered in [[assistant-ui]].

## Review the blip

- [ ] **~5 min** · Re-read [Vercel AI SDK](https://www.thoughtworks.com/radar/languages-and-frameworks/vercel-ai-sdk) now that you know the topic.

## Related blips

- **[[assistant-ui]]**: a React library for chat interfaces, similar to AI SDK UI, which can use the AI SDK as its runtime.
