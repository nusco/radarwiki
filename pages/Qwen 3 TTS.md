- **Blip:** [Qwen 3 TTS](https://www.thoughtworks.com/radar/tools/qwen-3-tts)
- **Time:** ~40 minutes
- **Radar edition:** April 2026
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: a generalist mostly needs to know what open text-to-speech models can do now, and to hear one.

---

## Current state (late 2026)

For years, natural-sounding text-to-speech (TTS) mostly meant paid cloud APIs. In January 2026, Alibaba's Qwen team released Qwen3-TTS under the Apache 2.0 license: small models (0.6 and 1.7 billion parameters) that speak several languages, clone a voice from a short sample, design new voices from a text description, and can be fine-tuned. The April 2026 Radar put it in Assess as an option for teams that need brand-specific voices or on-premises control, while warning that it was recent and should be checked for stability, safety and licensing before production use. Voice cloning also raises obvious misuse concerns. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Know what Qwen3-TTS can do, and what you'd need to run it yourself.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/qwen-3-tts) (~1 min) — voice cloning from 10–15 seconds of audio, fine-tuning, and the cautions.
- [ ] **~10 min** · Skim: [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) (README) — the released models and what each one does (generation, voice design, voice cloning), the supported languages, and how to run them.

## Level 2 — Hear it (~25 min)

Try the model, and judge whether it's good enough for a real use.

- [ ] **~25 min** · **Do:** In the [Qwen3-TTS demo](https://huggingface.co/spaces/Qwen/Qwen3-TTS) on Hugging Face, generate the same short paragraph in two languages you know. Then design a voice from a text description, and clone your own voice from a 15-second recording (only ever clone voices you have permission to use). Compare the results with a commercial TTS service or your phone's built-in voice. Done when you can say for which use (a prototype, an internal tool, a customer-facing product) you'd consider it.

## Wrap-up

This plan covers it for a generalist. Building voice agents that use models like this is covered in [[Pipecat]].

## Review the blip

- [ ] **~5 min** · Re-read [Qwen 3 TTS](https://www.thoughtworks.com/radar/tools/qwen-3-tts) now that you know the topic.

## Related blips

- **[[Pipecat]]**: a framework for building real-time voice agents, which needs a text-to-speech model like this one.
