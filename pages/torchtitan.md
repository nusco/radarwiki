- **Blip:** [torchtitan](https://www.thoughtworks.com/radar/platforms/torchtitan)
- **Time:** ~1 hour
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what PyTorch is. A generalist's plan: torchtitan matters to teams that pretrain large models, so the goal is to understand the problem it solves.

---

## Current state (late 2026)

Training a large language model means splitting the work across thousands of GPUs in several ways at once: splitting the data, the layers' matrices, the layers themselves and long sequences. Each of these "parallelisms" was available in PyTorch, but combining them meant writing your own framework. Meta's PyTorch team released torchtitan in 2024, and described it in a paper, as a clean, modular reference implementation that combines them, which the blip calls 4D parallelism. The April 2026 Radar put it in Assess for teams building their own pretraining infrastructure. It's also the training engine behind [[torchforge]]. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Know what torchtitan provides, and who needs it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/torchtitan) (~1 min) — 4D parallelism, and a modular foundation for large training workloads.
- [ ] **~10 min** · Read: [TorchTitan: One-stop PyTorch native solution for production ready LLM pre-training](https://arxiv.org/abs/2410.06511) (Wanchao Liang and others, Meta, 2024, ~3 min for the abstract) — the paper's abstract: why combining parallelism techniques was hard, and what torchtitan unifies.

## Level 2 — The parallelisms (~45 min)

Explain the main ways to split training across GPUs, which torchtitan combines.

- [ ] **~45 min** · Read: [The Ultra-Scale Playbook](https://nanotron-ultrascale-playbook.static.hf.space/index.html) (Nouamane Tazi and others, Hugging Face, Feb 2025, ~15 min for these sections) — a long, illustrated guide to training models on GPU clusters. Read "High-Level Overview" and "5D Parallelism in a Nutshell", and dip into the section of any parallelism that isn't clear. It's not about torchtitan, but it's the clearest explanation of what torchtitan does.

## Wrap-up

This plan covers it for a generalist. If you build pretraining infrastructure, the next step is the [torchtitan repository](https://github.com/pytorch/torchtitan), and its guides to each parallelism.

## Review the blip

- [ ] **~5 min** · Re-read [torchtitan](https://www.thoughtworks.com/radar/platforms/torchtitan) now that you know the topic.

## Related blips

- **[[torchforge]]**: a PyTorch library for reinforcement learning post-training, which uses torchtitan for training.
- **[[Monarch]]**: a PyTorch framework that makes a GPU cluster programmable from a single script.
