- **Blip:** [LlamaIndex](https://www.thoughtworks.com/radar/languages-and-frameworks/llamaindex)
- **Time:** ~1 hour
- **Radar edition:** September 2023 and October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Retrieval-augmented generation (RAG)]], including its exercise where you build RAG without a framework. The exercise needs Python and an LLM API key.

---

## Current state (late 2026)

LlamaIndex, created by Jerry Liu in late 2022 (first as GPT Index), is an open-source framework, in Python and TypeScript, for connecting LLMs to your data. It covers the whole RAG pipeline: loading documents from hundreds of sources through LlamaHub connectors, splitting and indexing them, retrieving and answering, with many advanced retrieval strategies built in. It grew into agents and event-driven workflows too, and competes with LangChain for the same developers. The company behind it has shifted its emphasis toward document processing: its commercial LlamaParse and LlamaCloud services turn complex documents like PDFs into clean, LLM-ready context, and its site now says "Turn documents into AI-ready context".

## Level 1 — What it is (~15 min)

Know what LlamaIndex provides for building RAG applications.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/llamaindex) (~2 min) — read both versions: ingestion, indexing and querying, and LlamaHub's connectors.
- [ ] **~10 min** · Skim: [LlamaIndex Framework](https://developers.llamaindex.ai/python/framework/) (LlamaIndex docs) — the main concepts, from loading and indexing to querying, agents and workflows.

## Level 2 — Rebuild your RAG with it (~40 min)

See what a framework does for you, compared with building RAG by hand.

- [ ] **~40 min** · **Do:** Follow the [Starter Tutorial](https://developers.llamaindex.ai/python/framework/getting_started/starter_example/) (LlamaIndex docs) on the documents you used in the [[Retrieval-augmented generation (RAG)]] exercise, and ask the same questions. Then change one part, such as the chunk size or the number of retrieved chunks, and check the effect. Done when you can say what the framework saved you, and what it now hides that you'd want to see.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [LlamaIndex](https://www.thoughtworks.com/radar/languages-and-frameworks/llamaindex) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: the pipelines that LlamaIndex helps build, from ingestion to querying.
