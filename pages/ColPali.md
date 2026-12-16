- **Blip:** [ColPali](https://www.thoughtworks.com/radar/tools/colpali)
- **Time:** ~1 hour 10 minutes
- **Radar edition:** October 2024
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[Retrieval-augmented generation (RAG)]]. The exercise needs Python and a GPU, such as a free one on Google Colab.

---

## Current state (late 2026)

RAG over PDFs usually starts by extracting their text, which loses tables, charts, diagrams and layout. ColPali, published in June 2024 by researchers at Illuin Technology and CentraleSupélec, skips that step: a vision language model looks at each page as an image and turns it into many small embeddings, one per patch of the page, and a query is matched against them with "late interaction", as in the ColBERT text retrieval model. It retrieves visually rich pages much better than text pipelines. The idea spread quickly into a family of "ColVision" models, such as ColQwen, and into vector databases that support multi-vector search. The trade-off is storage and compute: many vectors per page instead of one. Layout-aware text conversion, like [[Docling]], is the main alternative.

## Level 1 — What it is (~30 min)

Know how ColPali retrieves pages without extracting text.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/colpali) (~1 min) — vision language models for PDF retrieval, and why it helps with images, diagrams and tables.
- [ ] **~25 min** · Read: [ColPali: Efficient Document Retrieval with Vision Language Models](https://huggingface.co/blog/manu/colpali) (Manuel Faysse, Hugging Face blog, Jul 2024, ~6 min) — the authors' explanation: the problem with text pipelines, the architecture with late interaction, and the results.

## Level 2 — Search page images (~35 min)

Retrieve pages of a visually rich PDF with ColPali.

- [ ] **~35 min** · **Do:** Using the usage example in the [ColPali repository](https://github.com/illuin-tech/colpali) (README), on a Colab GPU, index the pages of a PDF full of tables and charts, such as an annual report. Ask five questions whose answers are in a table or a chart, and check which pages come back first. If you did the [[Retrieval-augmented generation (RAG)]] exercise, compare with text retrieval on the same document. Done when you can say for which kinds of documents ColPali is worth its extra storage.

## Wrap-up

This plan covers it. The text-based alternative for complex documents is covered in [[Docling]].

## Review the blip

- [ ] **~5 min** · Re-read [ColPali](https://www.thoughtworks.com/radar/tools/colpali) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: ColPali improves RAG on PDFs rich in images, diagrams and tables.
