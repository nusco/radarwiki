- **Blip:** [RunPod](https://www.thoughtworks.com/radar/platforms/runpod)
- **Time:** ~40 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: RunPod is a place to rent GPUs, and the main thing to learn is when it beats a hyperscaler.

---

## Current state (late 2026)

Training or fine-tuning a model needs GPUs, and the big clouds often have them in short supply, at high prices, with commitments attached. RunPod is one of several "GPU clouds" that rent GPUs by the second, from data center cards like the H100 to consumer cards like the RTX 4090, partly through a marketplace of third-party hosts. It offers dedicated machines (*Pods*) and serverless endpoints that scale automatically. The April 2026 Radar put it in Assess as a flexible, cheaper option for experiments and training without long-term commitments. The trade-offs are the usual ones for a smaller provider: fewer compliance guarantees and enterprise features than a hyperscaler, and hosts of varying reliability. It isn't in the November 2026 Radar.

## Level 1 — What it is (~10 min)

Know what RunPod offers, and for which workloads.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/runpod) (~1 min) — a GPU marketplace for training, fine-tuning and inference without long-term commitments.
- [ ] **~5 min** · Skim: [Welcome to Runpod](https://docs.runpod.io/overview) (Runpod docs) — the main products: Pods, Serverless and model endpoints.

## Level 2 — Compare it (~30 min)

Work out what a real job would cost, and what you'd trade for the savings.

- [ ] **~30 min** · **Do:** Pick a realistic job, like fine-tuning a small open model for a few hours, or serving one for a month. Using [Runpod's pricing page](https://www.runpod.io/pricing) and your usual cloud provider's prices, estimate the cost of the same GPU on each. Then list what you'd give up by leaving the hyperscaler: data residency, security certifications, integration with your other services. Done when you can say for which kind of workload you'd use RunPod, and for which you wouldn't.

## Wrap-up

This plan covers it for a generalist. If you want to try it, rent the smallest GPU that fits your model for an hour, and fine-tune it with a library like [[Unsloth]].

## Review the blip

- [ ] **~5 min** · Re-read [RunPod](https://www.thoughtworks.com/radar/platforms/runpod) now that you know the topic.

## Related blips

- **[[Unsloth]]**: a library for fast, memory-efficient fine-tuning, a typical job to run on rented GPUs.
