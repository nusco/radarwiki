- **Blip:** [Azure AI Search](https://www.thoughtworks.com/radar/platforms/azure-ai-search)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Retrieval-augmented generation (RAG)]]. The exercise needs an Azure subscription, and costs a little.

---

## Current state (late 2026)

Azure AI Search is Microsoft's managed search service, formerly Azure Cognitive Search. It indexes structured and unstructured content, ingesting documents like PDFs and Office files directly, and supports keyword, vector and hybrid search, with a semantic reranker on top. It's the usual retrieval layer for RAG applications on [[Azure]], wired to Azure OpenAI and the rest of Microsoft's AI services. Since the blip, Microsoft has folded it into its Foundry AI platform, and its documentation now calls it "Foundry IQ (Azure AI Search)", with new features for agents, such as retrieval that plans several queries for one question. Its counterparts on other clouds include Amazon Bedrock Knowledge Bases and Google's Vertex AI Search.

## Level 1 — What it is (~20 min)

Know what Azure AI Search does, and how hybrid search works there.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/azure-ai-search) (~1 min) — keyword, vector and hybrid search, document ingestion, and integration with Azure OpenAI.
- [ ] **~15 min** · Read: [Hybrid Search Overview](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview) (Microsoft Learn, ~5 min) — how keyword and vector results are merged with reciprocal rank fusion, and why hybrid usually beats either alone.

## Level 2 — Index your documents (~35 min)

Build a searchable index of your own documents.

- [ ] **~35 min** · **Do:** Follow [Quickstart: Vector Search in the Azure portal](https://learn.microsoft.com/en-us/azure/search/search-get-started-portal-import-vectors) (Microsoft Learn) to index a few documents of yours from blob storage, with embeddings generated during import. Run the same three queries as keyword, vector and hybrid searches in the search explorer, and compare the results. Delete the resources afterwards to stop the costs. Done when you can say which kind of search worked best on your documents.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Azure AI Search](https://www.thoughtworks.com/radar/platforms/azure-ai-search) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: the setups that Azure AI Search is particularly designed to support.
- **[[Azure OpenAI Service]]**: the Azure service that Azure AI Search integrates with to build applications.
