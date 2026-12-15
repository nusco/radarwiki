- **Blip:** [MarkItDown](https://www.thoughtworks.com/radar/languages-and-frameworks/markitdown)
- **Time:** ~50 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know how [[Retrieval-augmented generation (RAG)]] works. The exercise needs Python.

---

## Current state (late 2026)

MarkItDown is an open-source Python tool from Microsoft, released in late 2024, that converts PDFs, Word and PowerPoint files, spreadsheets, HTML and more into Markdown, keeping headings, lists, tables and links. It's meant for LLMs rather than people: Markdown is compact, and models understand its structure well. It became hugely popular almost overnight, with one of the fastest-growing star counts on GitHub, and it now also comes as an MCP server for AI assistants. It's simple and fast, but it extracts text rather than understanding the layout, so it struggles with complex PDFs, scans and multi-column layouts, where vision-based tools like [[Docling]] do better.

## Level 1 — What it is (~15 min)

Know what MarkItDown does, and why Markdown helps LLMs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/markitdown) (~1 min) — preserving structure for LLMs, and structure-aware chunking for RAG.
- [ ] **~10 min** · Read: [MarkItDown](https://github.com/microsoft/markitdown) (README, ~4 min for the first sections) — the supported formats, "Why Markdown?", and the security note about running it on untrusted input.

## Level 2 — Convert your documents (~35 min)

Find out how well MarkItDown handles the documents you work with.

- [ ] **~35 min** · **Do:** Install MarkItDown with `pip install 'markitdown[all]'`, and convert four documents of different kinds from your work: a Word document with headings, a slide deck, a spreadsheet, and a PDF with a table. Read each output, and note where the structure survived and where it broke. Then split one output into chunks by its headings, as you would for RAG. Done when you can say which of your document types MarkItDown handles well enough, and which need a layout-aware tool.

## Wrap-up

This plan covers it. For complex PDFs and scans, see [[Docling]].

## Review the blip

- [ ] **~5 min** · Re-read [MarkItDown](https://www.thoughtworks.com/radar/languages-and-frameworks/markitdown) now that you know the topic.

## Related blips

- **[[Retrieval-augmented generation (RAG)]]**: MarkItDown pre-processes documents into Markdown before chunking and embedding for RAG.
