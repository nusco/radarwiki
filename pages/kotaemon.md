- **Blip:** [kotaemon](https://www.thoughtworks.com/radar/languages-and-frameworks/kotaemon)
- **Time:** ~45 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Retrieval-augmented generation (RAG)]]. The exercise needs Docker, and an LLM API key or [[Ollama]].

---

## Current state (late 2026)

kotaemon is an open-source RAG application from Cinnamon AI, a Japanese company, for chatting with your documents: upload PDFs and other files, ask questions, and get answers with citations, inline previews of the source passages and relevance scores. It has a web interface built with [[Gradio]], works with cloud or local models, and offers more advanced retrieval options, such as hybrid search and [[GraphRAG]]. It was hugely popular when it came out in 2024, and it's still maintained, though less actively since 2025. It's both a ready-to-use tool and a template for building your own document Q&A. Similar tools include [[AnythingLLM]] and [[Open WebUI]].

## Level 1 — What it is (~10 min)

Know what kotaemon offers for document Q&A.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/kotaemon) (~1 min) — document types, the web UI, citations with previews and relevance scores.
- [ ] **~5 min** · Skim: [kotaemon](https://github.com/Cinnamon/kotaemon) (README) — the key features, and the options for retrieval and models.

## Level 2 — Ask your documents (~30 min)

Run kotaemon, and check how well it cites its sources.

- [ ] **~30 min** · **Do:** Run kotaemon with Docker, following the README's installation section, with a cloud model or a local one through Ollama. Upload a few long documents you know well, and ask five questions. For each answer, open the cited passages and check that they support it. Done when you can say how often the citations were right, and whether you'd give this to colleagues as is.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [kotaemon](https://www.thoughtworks.com/radar/languages-and-frameworks/kotaemon) now that you know the topic.

## Related blips

- **[[Gradio]]**: the Python library that kotaemon's web interface is built with.
