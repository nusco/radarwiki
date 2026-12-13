- **Blip:** [AutoRound](https://www.thoughtworks.com/radar/languages-and-frameworks/autoround)
- **Time:** ~1 hour 40 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know what LLM weights are, and have run an open model. It's longer than a single quantization tool needs, because Level 1 covers quantization itself, which is broadly useful for anyone who self-hosts models.

---

## Current state (late 2026)

Quantization stores a model's weights with fewer bits, like 4 instead of 16, so it needs less memory and runs faster, at some cost in accuracy. It's how large models fit on a single GPU or a laptop. Methods differ in how they choose the rounded values: AutoRound, an open-source algorithm and library from Intel, tunes the rounding with a short optimization (signed gradient descent), reaching 2–4 bits with little accuracy loss, and quantizes a 7-billion-parameter model in minutes on one GPU. It exports to formats that inference engines like vLLM, SGLang and Transformers can load. The November 2025 Radar put it in Assess. It isn't in the 2026 Radars.

## Level 1 — Quantization (~50 min)

Explain what quantization does to a model, and what it costs.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/autoround) (~1 min) — ultra-low bit widths, mixed precision, speed, and integration with inference engines.
- [ ] **~45 min** · Read: [A Visual Guide to Quantization](https://www.maartengrootendorst.com/blog/quantization/) (Maarten Grootendorst, Jul 2024, ~20 min) — an illustrated walk from number formats to quantization methods like GPTQ and GGUF, which AutoRound competes with.

## Level 2 — Quantize a model (~50 min)

Use AutoRound, and compare the result with the original.

- [ ] **~15 min** · Read: [Introducing AutoRound](https://huggingface.co/blog/autoround) (Intel and Hugging Face, Apr 2025, ~5 min) — how AutoRound works, and how it compares with other methods.
- [ ] **~35 min** · **Do:** Following the [AutoRound README](https://github.com/intel/auto-round), quantize a small open model, of half a billion to a few billion parameters, to 4 bits, on a GPU or a recent Intel CPU. Compare the size of the files, then load both versions with Transformers or vLLM and ask them the same ten questions. Done when you can say how much smaller the model got, and whether you noticed any drop in quality.

## Wrap-up

This plan covers it for a generalist. Serving quantized models is covered in [[vLLM]].

## Review the blip

- [ ] **~5 min** · Re-read [AutoRound](https://www.thoughtworks.com/radar/languages-and-frameworks/autoround) now that you know the topic.

## Related blips

- **[[vLLM]]**: an inference engine that can serve models quantized with AutoRound.
