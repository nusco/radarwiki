- **Blip:** [LangExtract](https://www.thoughtworks.com/radar/languages-and-frameworks/langextract)
- **Time:** ~55 minutes
- **Radar edition:** November 2025 and April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what [[Structured output from LLMs]] is, and that you can write Python.

---

## Current state (late 2026)

Extracting facts from long, messy text, like clinical notes or contracts, was an early use of LLMs, but the results were hard to trust: you couldn't tell where in the text a value came from. Google open-sourced LangExtract in July 2025: you describe what to extract and give a few examples, and it returns entities with their exact location in the source, splitting long documents into chunks and checking them in several passes. It can also produce an interactive HTML page to review the results. It works best with Gemini, but supports other models. The Radar put it in Assess in November 2025 and in Trial in April 2026, as the better fit for long, unstructured sources, while schema-first tools like [[Pydantic AI]] suit shorter, predictable inputs. It isn't in the November 2026 Radar.

## Level 1 — What it is (~20 min)

Explain what source grounding adds to LLM extraction.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/langextract) (~3 min for both versions) — source traceability, the review interface, and the comparison with schema-enforcement tools.
- [ ] **~15 min** · Read: [Introducing LangExtract](https://developers.googleblog.com/en/introducing-langextract-a-gemini-powered-information-extraction-library/) (Google Developers Blog, Jul 2025, ~5 min) — the launch post: few-shot definitions, grounding each result in the source text, and handling long documents.

## Level 2 — Extract from your own text (~35 min)

Pull structured facts out of a long document, and check them against the source.

- [ ] **~35 min** · **Do:** Following the [README](https://github.com/google/langextract)'s quick start, pick a long text you know, like a meeting transcript, a contract or a public report. Define two or three kinds of entities to extract, with one or two examples each, run the extraction, and open the HTML visualization. Check ten results against the text. Done when you can say how often it was right, and whether the grounding helped you catch the mistakes.

## Wrap-up

This plan covers it. Getting clean text out of PDFs before extraction is covered in [[Docling]].

## Review the blip

- [ ] **~5 min** · Re-read [LangExtract](https://www.thoughtworks.com/radar/languages-and-frameworks/langextract) now that you know the topic.

## Related blips

- **[[Structured output from LLMs]]**: the technique LangExtract applies to long documents, with grounding in the source.
- **[[Pydantic AI]]**: a schema-first alternative, better for short, predictable inputs.
