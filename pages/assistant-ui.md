- **Blip:** [assistant-ui](https://www.thoughtworks.com/radar/languages-and-frameworks/assistant-ui)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know React, and have built an app that calls an LLM.

---

## Current state (late 2026)

A good AI chat interface is harder than it looks: streaming responses, editing a message and switching between alternative branches, tool calls, attachments and thread history. assistant-ui, an open-source TypeScript and React library, handles those parts and leaves the look to you: its components are primitives, built on Radix, that you own and edit. A "runtime" connects them to your backend, with ready-made integrations for the Vercel AI SDK, LangGraph and others, including newer protocols like AG-UI. The November 2025 Radar put it in Assess, after a team built a chat interface with it and liked the results. It has since grown beyond React for the web, to React Native, terminal apps and Vue. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what a chat UI library handles for you.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/assistant-ui) (~1 min) — streaming, message editing and branching, Radix primitives, and runtimes.
- [ ] **~10 min** · Skim: [Overview](https://www.assistant-ui.com/docs) (assistant-ui docs) — the components, the runtimes for each backend, and the guides for features like branching and persistence.

## Level 2 — Build a chat (~35 min)

Add a chat interface to a React app, and connect it to a model.

- [ ] **~35 min** · **Do:** Following [Installation](https://www.assistant-ui.com/docs/installation) (assistant-ui docs), set up assistant-ui in a React app with the runtime for a backend you use, like the Vercel AI SDK. Chat with a model, edit an earlier message to create a branch and switch between branches, then restyle one component. Done when you can say how long the same features would take to build yourself.

## Wrap-up

This plan covers it for a generalist. The Vercel AI SDK, one of its main backends, is covered in [[Vercel AI SDK]].

## Review the blip

- [ ] **~5 min** · Re-read [assistant-ui](https://www.thoughtworks.com/radar/languages-and-frameworks/assistant-ui) now that you know the topic.

## Related blips

- **[[LangGraph]]**: an agent framework that assistant-ui supports as a runtime.
- **[[Vercel AI SDK]]**: a toolkit for AI apps in TypeScript, the other runtime the blip mentions.
