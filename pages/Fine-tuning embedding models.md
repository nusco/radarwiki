- **Blip:** [Fine-tuning embedding models](https://www.thoughtworks.com/radar/techniques/fine-tuning-embedding-models)
- **Time:** ~1 hour 40 minutes
- **Radar edition:** October 2024
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan builds on [[Retrieval-augmented generation (RAG)]]. The exercise needs Python and a GPU, such as a free one on Google Colab.

---

## Current state (late 2026)

In a RAG system, an embedding model turns text into vectors so that similar meanings end up close together. General-purpose embedding models work well on everyday language, but can miss what counts as "similar" in a specialized domain, such as legal clauses, medical notes or a company's jargon, and then retrieval fails. Fine-tuning an embedding model on pairs of questions and the passages that answer them can fix that, cheaply: embedding models are small, so this takes minutes on one GPU, and the Sentence Transformers library made it routine in 2024. LLMs can even generate the training pairs from your documents. The Radar's caution still applies: first make sure the problem is the embeddings, and not chunking, hybrid search or reranking, which are cheaper to fix.

## Level 1 — Why and how (~35 min)

Know when fine-tuning embeddings helps, and what you need to do it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/fine-tuning-embedding-models) (~1 min) — embeddings' impact on retrieval, and the warning against rushing to fine-tune.
- [ ] **~30 min** · Read: [Training and Finetuning Embedding Models with Sentence Transformers](https://huggingface.co/blog/train-sentence-transformers) (Tom Aarsen, Hugging Face, May 2024, ~10 min for these sections) — by the maintainer of Sentence Transformers. Read the introduction, "Why Finetune?" and "Training Components", and skim the code: datasets, loss functions and evaluators.

## Level 2 — Fine-tune one (~1 hour)

Fine-tune an embedding model for a domain, and measure whether retrieval improved.

- [ ] **~1 hour** · **Do:** Follow [Fine-tune Embedding models for Retrieval Augmented Generation](https://www.philschmid.de/fine-tune-embedding-model-for-rag) (Philipp Schmid, Jun 2024, ~10 min to read), which fine-tunes a small open embedding model on financial question-passage pairs and compares it with the base model. Run it on a Colab GPU. Done when you have the before-and-after retrieval scores, and you can say what training data you'd need to do the same for your own documents.

## Wrap-up

This plan covers it. Before fine-tuning anything, read [[Rush to fine-tune LLMs]], which explains why other fixes usually come first.

## Review the blip

- [ ] **~5 min** · Re-read [Fine-tuning embedding models](https://www.thoughtworks.com/radar/techniques/fine-tuning-embedding-models) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: the applications whose retrieval and answers depend on the quality of embeddings.
- **[[Rush to fine-tune LLMs]]**: the trade-offs to consider before you fine-tune your embedding model.
