- **Blip:** [AnythingLLM](https://www.thoughtworks.com/radar/tools/anythingllm)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what [[Retrieval-augmented generation (RAG)]] is. For a fully local setup, the exercise needs [[Ollama]] with a model downloaded.

---

## Current state (late 2026)

AnythingLLM is an open-source (MIT) application from Mintplex Labs, started in 2023, for chatting with your own documents. It bundles everything a basic RAG setup needs: document parsing, an embedder, a vector database and a choice of LLMs, from cloud providers to local models through Ollama. It runs as a desktop app for one person, or as a Docker-based web app for a team. It's one of the most popular projects of its kind, and has moved with the field: it now calls itself a "local-first agent experience", with agents, skills and MCP support next to document chat. Similar tools include [[Open WebUI]] and [[LibreChat]], which are more focused on chat than on documents.

## Level 1 — What it is (~15 min)

Know what AnythingLLM bundles, and how it organizes your documents.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/anythingllm) (~1 min) — RAG, agents, workspaces, and the multi-user web version.
- [ ] **~10 min** · Skim: [What is AnythingLLM](https://docs.anythingllm.com/introduction) (AnythingLLM docs) — the main concepts, such as workspaces, and the desktop and Docker versions.

## Level 2 — Chat with your documents (~35 min)

Set up a local assistant over your own documents, and check its answers.

- [ ] **~35 min** · **Do:** Install the AnythingLLM desktop app, and connect it to a local model through Ollama, or to a cloud provider. Create a workspace and add a few documents you know well, such as a project's docs or a long report. Ask five questions, including one whose answer spans two documents and one that the documents don't answer. Check the cited sources for each answer. Done when you can say how often it answered correctly, and whether you'd trust it as a personal assistant for this material.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [AnythingLLM](https://www.thoughtworks.com/radar/tools/anythingllm) now that you know the topic.

## Related blips

- **[[Ollama]]**: runs the open-weight models that AnythingLLM can use, for a fully local setup.
- **[[Retrieval-augmented generation (RAG)]]**: the technique AnythingLLM uses to chat with documents.
