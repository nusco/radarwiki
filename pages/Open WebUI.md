- **Blip:** [Open WebUI](https://www.thoughtworks.com/radar/platforms/open-webui)
- **Time:** ~1 hour
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've used a chat assistant like ChatGPT or Claude. For a fully local setup, the exercise needs Docker and [[Ollama]] with a model downloaded.

---

## Current state (late 2026)

Open WebUI started in 2023 as "Ollama WebUI", a chat interface for local models, and grew into a self-hosted AI platform: a ChatGPT-like web app that connects to local models through Ollama and to any OpenAI-compatible API, with document chat (RAG), web search, tools, user groups with permissions, and a model arena for comparing answers side by side. It's one of the most popular open-source AI projects, used by individuals and by organizations that want their own internal assistant. One thing changed since the blip: from version 0.6.6 (April 2025), its [license](https://docs.openwebui.com/license/) forbids removing Open WebUI's branding in deployments with more than 50 users, unless you buy an enterprise license, so it's no longer a plain permissive open-source license. [[LibreChat]] is the main open-source alternative.

## Level 1 — What it is (~15 min)

Know what Open WebUI offers, and how it's deployed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/open-webui) (~2 min) — providers, offline use, RAG, permissions, Functions and the model arena.
- [ ] **~10 min** · Skim: [Open WebUI](https://docs.openwebui.com/) (Open WebUI docs) — the features overview, and the ways it can be deployed.

## Level 2 — Run your own (~45 min)

Run Open WebUI with local and cloud models, and compare them on your tasks.

- [ ] **~45 min** · **Do:** Start Open WebUI with Docker, following [Quick Start](https://docs.openwebui.com/getting-started/quick-start/) (Open WebUI docs), and connect it to a local model through Ollama, and to a cloud model through an API key or [[OpenRouter]]. Upload a few documents and ask questions about them. Then use the arena to compare the two models on three prompts from your own work. Done when you can say whether the local model would be good enough for those tasks, and whether you'd give this setup to a small team.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Open WebUI](https://www.thoughtworks.com/radar/platforms/open-webui) now that you know the topic.

## Related blips

- **[[OpenRouter]]**: one of the providers Open WebUI integrates with.
- **[[Self-hosted LLMs]]**: Open WebUI can run entirely offline with self-hosted models.
- **[[Ollama]]**: the runtime that connects Open WebUI to local models.
- **[[Retrieval-augmented generation (RAG)]]**: built into Open WebUI, to chat with local and web-based documents.
- **[[AI team assistants]]**: one of the ways Open WebUI can be deployed.
