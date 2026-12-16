- **Blip:** [Retrieval-augmented generation (RAG)](https://www.thoughtworks.com/radar/techniques/retrieval-augmented-generation-rag)
- **Time:** ~3 hours
- **Radar edition:** September 2023, April 2024 and October 2024
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've used LLMs through an API, and that you can write a little Python.

---

## Current state (late 2026)

Retrieval-augmented generation (RAG) gives an LLM the knowledge it lacks by looking up relevant documents at query time and putting them in the prompt. The name comes from a 2020 research paper, but it became the standard way to build LLM applications over private data in 2023, usually with embeddings stored in a vector database. The practice matured fast: hybrid search that mixes keyword and vector search, reranking, query rewriting, and graph-based variants like [[GraphRAG]]. Two trends have changed it since the blip. Context windows grew to hundreds of thousands of tokens, so some problems no longer need retrieval at all. And with agents, retrieval often became a tool that the model calls when it decides to, sometimes plain text search rather than vectors, as coding agents do on codebases. The core idea, give the model the right context and not all of it, is now part of [[Context engineering]].

## Level 1 — What it is (~35 min)

Know how RAG works, and why embeddings make it possible.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/retrieval-augmented-generation-rag) (~4 min for all versions) — from the 2020 paper, to chunking and reranking, to hybrid search and GraphRAG.
- [ ] **~30 min** · Read: the sections "Embeddings" and "Retrieval Augmented Generation (RAG)" of [Emerging Patterns in Building GenAI Products](https://martinfowler.com/articles/gen-ai-patterns/) (Bharani Subramaniam and Martin Fowler, martinfowler.com, Feb 2025, ~10 min for these sections) — a clear explanation of embeddings and of the basic RAG pattern, with a worked example.

## Level 2 — Build one from scratch (~1 hour 15 min)

Build the simplest RAG system that works, to see every moving part.

- [ ] **~1 hour 15 min** · **Do:** In Python, without a RAG framework, build a question-answering tool over a dozen documents you know well, such as a project's docs or your notes. Split them into chunks of a few paragraphs, compute embeddings with an embeddings API, and store them in a list. For each question, embed it, take the five closest chunks by cosine similarity, and put them in a prompt that tells the model to answer only from them and cite them. Ask ten questions, including some whose answer isn't in the documents. Done when you can say, for each wrong answer, whether retrieval or generation failed.

## Level 3 — Make it work in practice (~1 hour)

Know the techniques that fix the failures of naive RAG.

- [ ] **~35 min** · Read: the sections from "RAG in Practice" to "Reranker" of [Emerging Patterns in Building GenAI Products](https://martinfowler.com/articles/gen-ai-patterns/) (~12 min) — the problems of the basic pattern, and three fixes: hybrid retrieval, query rewriting and reranking.
- [ ] **~25 min** · Read: [Contextual retrieval](https://www.anthropic.com/research/contextual-retrieval) (Anthropic, Sep 2024, ~8 min) — why chunks lose meaning when they're cut out of their document, and how adding context to each chunk, keyword search and reranking reduce retrieval failures. Check which of your Level 2 failures they'd fix.

## If you have extra time

- [ ] **~30 min** · Read: [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) (Patrick Lewis et al., Facebook AI Research, May 2020, ~10 min for these sections) — the paper that named the technique. Read the abstract and the introduction of the PDF.

## Wrap-up

This plan covers the core for a generalist. Many neighboring topics have their own plans: [[GraphRAG]] for retrieval with knowledge graphs, [[Ragas]] for evaluating RAG systems, [[Role-based contextual isolation in RAG]] for permissions, [[Docling]] and [[MarkItDown]] for preparing documents, and [[pgvector]] and [[Qdrant]] for storing embeddings.

The blip mentions the Jugalbandi AI platform, one of Thoughtworks' RAG projects. I left it out: it's a case study, not a way to learn the technique.

## Review the blip

- [ ] **~5 min** · Re-read [Retrieval-augmented generation (RAG)](https://www.thoughtworks.com/radar/techniques/retrieval-augmented-generation-rag) now that you know the topic.

## Related blips

- **[[Elasticsearch Relevance Engine]]**: a search tool that supports the hybrid search and reranking that modern RAG uses.
- **[[Using GenAI to understand legacy codebases]]**: where a graph-based approach to RAG has worked particularly well.
