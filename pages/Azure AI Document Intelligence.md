- **Blip:** [Azure AI Document Intelligence](https://www.thoughtworks.com/radar/tools/azure-ai-document-intelligence)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: this is a managed cloud service, and the main question is when it beats the alternatives.

---

## Current state (late 2026)

Azure AI Document Intelligence, formerly Form Recognizer, is Microsoft's cloud service for turning documents into structured data: text, tables, key-value pairs and layout, with pre-trained models for common documents like invoices and IDs, and custom models you train without code. It competes with Amazon Textract and Google Document AI, and with open-source options like [[Docling]] and document-parsing vision language models. The November 2025 Radar put it in Assess, after a team used it to cut manual data entry, with a caveat about latency in synchronous workflows. Microsoft has since folded it into its Foundry tools, next to a newer service called Content Understanding, so names in the docs keep shifting. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Know what the service extracts, and its main models.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/azure-ai-document-intelligence) (~1 min) — structure and relationships beyond OCR, and the advice to use it asynchronously.
- [ ] **~10 min** · Skim: [What is Azure Document Intelligence?](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/overview) (Microsoft Learn) — the kinds of models: read, layout, prebuilt and custom.

## Level 2 — Try it on real documents (~30 min)

Run the layout model on documents you know, and compare it with an open-source tool.

- [ ] **~30 min** · **Do:** With an Azure account, open the [Document Intelligence Studio](https://documentintelligence.ai.azure.com/studio) and run the layout model on two or three of your own documents, like an invoice and a multi-column report. Look at the tables and key-value pairs it found. If you did the exercise in [[Docling]], compare the results on the same files. Done when you can say which you'd use for your documents, and why.

## Wrap-up

This plan covers it for a generalist. A single model that does the whole conversion is covered in [[Vision language models for end-to-end document parsing]].

## Review the blip

- [ ] **~5 min** · Re-read [Azure AI Document Intelligence](https://www.thoughtworks.com/radar/tools/azure-ai-document-intelligence) now that you know the topic.

## Related blips

- **[[Docling]]**: an open-source, code-centric alternative for structured extraction from documents.
