- **Blip:** [LMCache](https://www.thoughtworks.com/radar/languages-and-frameworks/lmcache)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know what the KV cache is and how a serving engine uses it, as covered in [[vLLM]].

---

## Current state (late 2026)

Before an LLM can generate a reply, it has to process the whole prompt (the "prefill"), and with long chat histories, documents or agent contexts that's the main cause of slow first tokens. Serving engines keep the resulting KV cache only briefly in GPU memory. LMCache, an open-source project that began in academic research, turns it into a reusable layer: it stores KV cache entries in CPU memory, on disk or in remote storage, and shares them across a pool of engines, so text seen before doesn't need recomputing. It integrates with vLLM, SGLang and NVIDIA Dynamo. The November 2025 Radar put it in Assess for RAG, multi-turn chat and agentic workloads. LMCache joined the PyTorch Foundation in late 2025, with a startup, Tensormesh, supporting it. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Explain how caching the KV cache outside the GPU cuts time to first token.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/lmcache) (~1 min) — the caching layer, offloading prefill, and the workloads that benefit.
- [ ] **~10 min** · Read: [Welcome to LMCache!](https://docs.lmcache.ai/) (LMCache docs, ~5 min) — what it stores, where, and which engines it works with.

## Level 2 — Measure it (~45 min)

See the effect on a repeated long prompt.

- [ ] **~45 min** · **Do:** On a machine with a GPU, follow the [Quickstart](https://docs.lmcache.ai/getting_started/quickstart.html) (LMCache docs) to run vLLM with LMCache. Send a long prompt, like a document followed by a question, then send the same document with a different question, and compare the time to first token. Restart vLLM and try again, to see the cache survive. Done when you can say which of your workloads repeat enough context to benefit.

## Wrap-up

This plan covers it for a generalist. Reusing shared prefixes inside a single engine is also SGLang's key idea, covered in [[SGLang]].

## Review the blip

- [ ] **~5 min** · Re-read [LMCache](https://www.thoughtworks.com/radar/languages-and-frameworks/lmcache) now that you know the topic.

## Related blips

- **[[vLLM]]**: the serving engine LMCache most commonly plugs into.
