- **Blip:** [Vision language models for end-to-end document parsing](https://www.thoughtworks.com/radar/techniques/vision-language-models-for-end-to-end-document-parsing)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** April 2026
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

---

## Current state (late 2026)

Classic document parsing chains several steps: detect the layout, run OCR on each block, then glue the text back together with scripts. In late 2025, a wave of small open vision language models (VLMs) trained just for documents, such as olmOCR 2, DeepSeek-OCR and PaddleOCR-VL, started turning a page image straight into structured text, tables and formulas included. The April 2026 Radar put the technique in Assess. The catch is that these models generate text rather than read it, so they can hallucinate, especially when the page gives them little context. New models and benchmarks keep appearing, and no single model is best. It isn't in the November 2026 Radar.

## Level 1 — What it is (~10 min)

Explain how an end-to-end VLM differs from an OCR pipeline, and its main risk.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/vision-language-models-for-end-to-end-document-parsing) (~1 min) — one model instead of a pipeline, the models it names, and the warning about hallucinations in error-sensitive use cases.

## Level 2 — The models (~35 min)

Know what document VLMs can do, how they differ, and how they're evaluated.

- [ ] **~35 min** · Read: [Supercharge your OCR Pipelines with Open Models](https://huggingface.co/blog/ocr-open-models) (Merve Noyan and others, Hugging Face, Oct 2025, updated since, ~12 min for these sections) — a practical overview by people who work with these models. Read "Model Capabilities", "Comparing Latest Models" and "Evaluating Models", and skip the setup instructions.

## Level 3 — Try one (~30 min)

Test a document VLM on hard pages, and look for made-up content.

- [ ] **~30 min** · **Do:** Pick two or three difficult pages: a table, a page with formulas or two columns, a poor scan. Run them through a document VLM, for example in the [olmOCR playground](https://olmocr.allenai.org/) or a Hugging Face Space for one of the models above, and through a traditional OCR tool you have, like the one built into your operating system. Compare the outputs line by line with the original. Done when you've found at least one place where the VLM did better, and checked whether it added anything that isn't on the page.

## Wrap-up

This plan covers it for a generalist. For error-sensitive documents, the blip's advice stands: keep a hybrid approach or deterministic OCR, and measure on your own documents before replacing a pipeline.

## Review the blip

- [ ] **~5 min** · Re-read [Vision language models for end-to-end document parsing](https://www.thoughtworks.com/radar/techniques/vision-language-models-for-end-to-end-document-parsing) now that you know the topic.

## Related blips

- **[[Docling]]**: an open-source document parsing framework that offers both a classic pipeline and VLM-based parsing.
