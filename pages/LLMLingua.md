- **Blip:** [LLMLingua](https://www.thoughtworks.com/radar/languages-and-frameworks/llmlingua)
- **Time:** ~50 minutes
- **Radar edition:** October 2024
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you've used LLMs through an API, and know that you pay by the token. The exercise needs Python and an LLM API key.

---

## Current state (late 2026)

LLMLingua is a family of prompt compression methods from Microsoft Research, released as an open-source library in 2023 and 2024. A small language model scores the tokens of a long prompt, such as retrieved documents in a RAG system, and drops the ones that matter least, often shrinking it several times with little loss in answer quality. Later versions, LongLLMLingua and LLMLingua-2, improved speed and handled long contexts better. Since then, the economics have shifted: context windows grew, and providers added prompt caching, which makes repeated context cheap without changing it. Compression is now one tool among several for managing context, and the broader discipline of choosing what to put in front of a model is [[Context engineering]].

## Level 1 — What it is (~15 min)

Know how prompt compression works, and what it saves.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/llmlingua) (~1 min) — removing nonessential tokens with a small model, and the trade-offs it addresses.
- [ ] **~10 min** · Read: [LLMLingua: Innovating LLM efficiency with prompt compression](https://www.microsoft.com/en-us/research/blog/llmlingua-innovating-llm-efficiency-with-prompt-compression/) (Microsoft Research, ~5 min) — the researchers' explanation of the method, with examples of compressed prompts.

## Level 2 — Compress a prompt (~30 min)

Compress a real prompt, and check what's lost.

- [ ] **~30 min** · **Do:** Following the [LLMLingua README](https://github.com/microsoft/LLMLingua) (GitHub), compress a long prompt of yours, such as a question with several retrieved documents, with LLMLingua-2. Read the compressed version, then send both to a model and compare the answers and the token counts. Done when you can say how much it saved, and whether prompt caching would have been a better fit for your case.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [LLMLingua](https://www.thoughtworks.com/radar/languages-and-frameworks/llmlingua) now that you know the topic.

## Related blips

- **[[LlamaIndex]]**: one of the frameworks that LLMLingua integrates with, for compressing retrieved context.
