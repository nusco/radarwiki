- **Blip:** [DeepSpeed](https://www.thoughtworks.com/radar/languages-and-frameworks/deepspeed)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know how a neural network is trained, and have used [[PyTorch]].

---

## Current state (late 2026)

Training a large model needs more memory than one GPU has: not just the weights, but gradients and optimizer state too. DeepSpeed, an open-source library that Microsoft released in 2020, attacks that problem. Its Zero Redundancy Optimizer (ZeRO) splits all three across GPUs instead of copying them to each, and it combines data, pipeline and tensor parallelism to scale to thousands of GPUs, with similar techniques for fast inference. It trained some of the largest models of its time, like BLOOM, and plugs into Hugging Face Transformers, Accelerate and PyTorch Lightning. The November 2025 Radar put it in Assess for large-scale or resource-limited deep learning. PyTorch's own FSDP now offers similar sharding, and the choice between them is often a matter of ecosystem. It isn't in the 2026 Radars.

## Level 1 — What ZeRO does (~30 min)

Explain why training large models runs out of memory, and how ZeRO helps.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/deepspeed) (~1 min) — ZeRO, 3D parallelism, inference, and integrations.
- [ ] **~25 min** · Read: [ZeRO & DeepSpeed](https://www.microsoft.com/en-us/research/blog/zero-deepspeed-new-system-optimizations-enable-training-models-with-over-100-billion-parameters/) (Microsoft Research, Feb 2020, ~9 min) — the announcement, with clear diagrams of where training memory goes and how ZeRO's stages split it.

## Level 2 — Train with DeepSpeed (~45 min)

Fit a larger model on your hardware with ZeRO.

- [ ] **~45 min** · **Do:** Following [DeepSpeed ZeRO](https://huggingface.co/docs/transformers/main/deepspeed) (Hugging Face docs), fine-tune a small model with the Transformers Trainer on one or two GPUs, first without DeepSpeed, then with ZeRO stage 2, then stage 3 with offloading to CPU memory. Note the GPU memory use and speed of each run. Done when you can explain the trade-off between memory and speed in each stage.

## If you have extra time

- [ ] **~3 hours** · Read: [The Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) (Hugging Face) — a long, interactive guide to every kind of parallelism used to train large models, for those who want the full picture.

## Wrap-up

This plan covers it for a generalist.

## Review the blip

- [ ] **~5 min** · Re-read [DeepSpeed](https://www.thoughtworks.com/radar/languages-and-frameworks/deepspeed) now that you know the topic.

## Related blips

- **[[PyTorch]]**: the framework DeepSpeed extends for distributed training and inference.
- **[[Ray]]**: another way to distribute ML workloads across many machines.
