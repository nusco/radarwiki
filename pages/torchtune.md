- **Blip:** [torchtune](https://www.thoughtworks.com/radar/languages-and-frameworks/torchtune)
- **Time:** ~25 minutes
- **Radar edition:** April 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what fine-tuning an LLM means.

---

## Current state (late 2026)

torchtune was a PyTorch library, started by Meta's PyTorch team in late 2023, for fine-tuning and post-training LLMs: supervised fine-tuning, LoRA, reinforcement learning from human feedback and quantization-aware training, each as a short, readable "recipe" configured with YAML, on one GPU or many. It was praised for staying close to plain PyTorch, with few abstractions. In July 2025, three months after the blip, its team [stopped active development](https://github.com/meta-pytorch/torchtune/issues/2883) to build a new post-training product focused on scale, agents and reinforcement learning, and the library got only critical fixes until the end of 2025. So don't start new work on torchtune. For fine-tuning today, popular options include [[Unsloth]] for efficient fine-tuning on modest hardware, and Hugging Face's libraries.

## Level 1 — What it was (~20 min)

Know what torchtune offered, and why it was wound down.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/torchtune) (~1 min) — recipes, YAML configuration, distributed training, and simplicity over abstraction.
- [ ] **~15 min** · Read: [The future of torchtune](https://github.com/meta-pytorch/torchtune/issues/2883) (the torchtune team, GitHub, Jul 2025, ~3 min) — the announcement that ended active development, and the reasons: scale, agents and the "reinforcement learning renaissance". Skim the community's replies.

## Wrap-up

This plan covers it. For fine-tuning, see [[Unsloth]], and for large-scale training in native PyTorch, [[torchtitan]].

## Review the blip

- [ ] **~5 min** · Re-read [torchtune](https://www.thoughtworks.com/radar/languages-and-frameworks/torchtune) now that you know the topic.

## Related blips

- **[[PyTorch]]**: the deep learning framework that torchtune was a library for.
