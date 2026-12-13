- **Blip:** [Docling](https://www.thoughtworks.com/radar/languages-and-frameworks/docling)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** November 2025 and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know how [[Retrieval-augmented generation (RAG)]] works.

---

## Current state (late 2026)

Before an LLM can use a document, someone has to turn a PDF, a scan or a slide deck into clean text, without scrambling its tables, columns and headings. Docling, started by IBM Research in Zurich and released as open source in 2024, does this with computer vision models that understand the layout, and outputs Markdown or JSON. It can also use small vision language models for the whole conversion, such as IBM's GraniteDocling. The Radar put it in Assess in November 2025 and in Trial in April 2026, after production use on large, mixed documents, as a self-hosted alternative to cloud services like Azure AI Document Intelligence and Amazon Textract. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Know what Docling does, and where it fits in an AI pipeline.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/docling) (~3 min for both versions) — the "last mile" of document processing, and the comparison with cloud services and ColPali.
- [ ] **~10 min** · Skim: [Docling](https://github.com/docling-project/docling) (README) — the supported formats, the features, and the command-line examples you'll use next.

## Level 2 — Convert real documents (~50 min)

Run Docling on hard documents, and judge its output for a RAG pipeline.

- [ ] **~50 min** · **Do:** Install Docling, and convert three difficult documents with the CLI: a PDF with tables, a scanned page, and a slide deck or a long report. Read the Markdown output against the originals: are the tables intact, is the reading order right, are the headings preserved? Then convert the scanned page again with a vision language model (`docling --vlm-model granite_docling <file>`), and compare. Done when you can say which pipeline you'd use for your own documents, and what you'd still have to check by hand.

## Wrap-up

This plan covers it. Replacing a pipeline with a single vision language model is covered in [[Vision language models for end-to-end document parsing]], and turning the text into structured data in [[Structured output from LLMs]] and [[LangExtract]].

## Review the blip

- [ ] **~5 min** · Re-read [Docling](https://www.thoughtworks.com/radar/languages-and-frameworks/docling) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: Docling's clean, structured output is what RAG pipelines need from documents.
- **[[Structured output from LLMs]]**: Docling's JSON and Markdown feed techniques that produce structured data.
- **[[ColPali]]**: a vision-first alternative that retrieves page images directly, instead of converting them to text.
- **[[Azure AI Document Intelligence]]**: a proprietary cloud service that Docling offers a self-hosted alternative to.
- **[[LangGraph]]**: an agent framework that Docling integrates with.
