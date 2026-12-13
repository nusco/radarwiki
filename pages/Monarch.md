- **Blip:** [Monarch](https://www.thoughtworks.com/radar/platforms/monarch)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what PyTorch is. A generalist's plan: Monarch matters to people who train models on GPU clusters, so the goal is to understand its idea, not to run it.

---

## Current state (late 2026)

Large model training usually runs the same program on every GPU at once, each process deciding what to do from its own local view (the "multi-controller" model). That makes complex workflows, like reinforcement learning or recovering from failures, hard to write. In October 2025, Meta's PyTorch team released Monarch, which takes the opposite approach: a single Python script controls the whole cluster, through actors and *meshes* of processes, with failures that propagate up a supervision tree, as in Erlang. Its backend is written in Rust. The April 2026 Radar put it in Assess: early, but a powerful abstraction. It's the foundation of other PyTorch projects, like [[torchforge]]. It isn't in the November 2026 Radar.

## Level 1 — Why a single controller (~15 min)

Explain the problem with the usual multi-controller model, and what Monarch does instead.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/monarch) (~1 min) — actors, meshes, supervision trees, RDMA and distributed tensors.
- [ ] **~10 min** · Read: [Introducing PyTorch Monarch](https://pytorch.org/blog/introducing-pytorch-monarch/) (PyTorch team, Oct 2025, ~3 min for the opening) — the launch post. Read up to the start of the programming model: why workflows like reinforcement learning are hard when every node decides from its own local view.

## Level 2 — The programming model (~30 min)

See how a cluster of processes can be handled like a local Python object.

- [ ] **~30 min** · Read: [Introducing PyTorch Monarch](https://pytorch.org/blog/introducing-pytorch-monarch/) (PyTorch team, Oct 2025, ~10 min for the rest) — continue with the programming model: meshes of actors, messages broadcast to a whole mesh, and failures handled through supervision. Skim the code examples, and the section on projects built on Monarch.

## Wrap-up

This plan covers it for a generalist. If you train models at scale, the next step is the examples in the [Monarch repository](https://github.com/meta-pytorch/monarch). Its sibling projects in the PyTorch ecosystem have their own plans: [[torchforge]] for reinforcement learning and [[torchtitan]] for pretraining.

## Review the blip

- [ ] **~5 min** · Re-read [Monarch](https://www.thoughtworks.com/radar/platforms/monarch) now that you know the topic.

## Related blips

- **[[torchtitan]]**: a PyTorch platform for training large models at scale, the kind of workload Monarch aims to simplify.
