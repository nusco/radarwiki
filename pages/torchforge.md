- **Blip:** [torchforge](https://www.thoughtworks.com/radar/platforms/torchforge)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what reinforcement learning post-training is, as covered in [[Agentic reinforcement learning environments]], and the idea behind [[Monarch]]. A generalist's plan: the goal is to understand what torchforge abstracts away, not to run it.

---

## Current state (late 2026)

Reinforcement learning has become the main way to improve language models after pretraining, but large-scale RL is hard to engineer: generation, reward scoring and training run on different machines at different speeds, and all have to stay in sync. Meta's PyTorch team announced torchforge at the PyTorch Conference in October 2025, together with Monarch: a library where researchers write the RL loop almost like pseudocode, while Monarch coordinates the cluster, vLLM generates the samples and [[torchtitan]] trains the model. The April 2026 Radar put it in Assess. Its own authors call it experimental, with APIs that may change. It isn't in the November 2026 Radar.

## Level 1 — What it is (~10 min)

Know what torchforge separates: the algorithm from the infrastructure.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/torchforge) (~1 min) — the components it orchestrates, and the separation of the "what" from the "how".
- [ ] **~5 min** · Skim: [torchforge](https://github.com/meta-pytorch/torchforge) (README) — the stated goals and the current status.

## Level 2 — RL as pseudocode (~35 min)

See how torchforge expresses an RL training loop, and what it hides.

- [ ] **~35 min** · Read: [Introducing torchforge](https://pytorch.org/blog/introducing-torchforge/) (PyTorch team, Oct 2025, ~12 min for these sections) — the launch post. Read the motivation and "RL as Pseudocode", and skim how *services* built on Monarch handle scaling and failures. Notice how much infrastructure a few lines of the loop stand for.

## Wrap-up

This plan covers it for a generalist. If you do RL post-training at scale, the next step is the examples in the repository. The other building blocks have their own plans: [[Monarch]], [[vLLM]] and [[torchtitan]].

## Review the blip

- [ ] **~5 min** · Re-read [torchforge](https://www.thoughtworks.com/radar/platforms/torchforge) now that you know the topic.

## Related blips

- **[[Monarch]]**: the distributed framework that coordinates torchforge's components.
- **[[vLLM]]**: the inference engine torchforge uses to generate samples during training.
- **[[torchtitan]]**: the distributed training platform torchforge uses for the training step.
