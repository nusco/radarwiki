- **Blip:** [Unsloth](https://www.thoughtworks.com/radar/languages-and-frameworks/unsloth)
- **Time:** ~1 hour 40 minutes
- **Radar edition:** April 2026
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what fine-tuning a language model means, and that you can read Python.

---

## Current state (late 2026)

Fine-tuning a language model used to need expensive data center GPUs. Unsloth, an open-source library started by the brothers Daniel and Michael Han in 2023, rewrites the heavy parts of training as custom GPU kernels, so fine-tuning runs faster and in much less memory, on a free Colab GPU or a consumer card. It supports LoRA and full fine-tuning, long contexts and reinforcement learning, for most popular open models, and its free notebooks are a common starting point. The April 2026 Radar put it in Assess, as fine-tuning becomes more common for domain-specific applications. Unsloth has since grown beyond a library, with a local desktop app to run and train models. It isn't in the November 2026 Radar.

## Level 1 — When and how to fine-tune (~35 min)

Decide when fine-tuning is worth it, and know the basic choices.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/unsloth) (~1 min) — custom kernels, consumer GPUs, and the supported methods and models.
- [ ] **~30 min** · Read: [Fine-tuning LLMs Guide](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide) (Unsloth docs, ~10 min) — a practical guide for beginners: what fine-tuning is good for, how to choose a model and a method (LoRA or full fine-tuning), how to prepare data, and which settings matter.

## Level 2 — Fine-tune a model (~1 hour 5 min)

Fine-tune a small model on your own examples, and compare it with the original.

- [ ] **~1 hour 5 min** · **Do:** Pick a beginner notebook from [Unsloth Notebooks](https://docs.unsloth.ai/get-started/unsloth-notebooks) (Unsloth docs) for a small model, and run it on a free Colab GPU. Then replace the dataset with a few dozen examples of your own, like answers in your team's style or a narrow classification task, and train again. Ask the original and the fine-tuned model the same questions. Done when you can say what fine-tuning changed, and whether prompting could have done the same.

## Wrap-up

This plan covers it for a generalist. Training models with reinforcement learning, which Unsloth also supports, is covered in [[Agentic reinforcement learning environments]], and renting GPUs for larger jobs in [[RunPod]].

## Review the blip

- [ ] **~5 min** · Re-read [Unsloth](https://www.thoughtworks.com/radar/languages-and-frameworks/unsloth) now that you know the topic.

## Related blips

- **[[Domain-specific LLMs]]**: fine-tuning for a domain is the main use case that Unsloth makes cheaper.
