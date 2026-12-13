- **Blip:** [Neutree](https://www.thoughtworks.com/radar/platforms/neutree)
- **Time:** ~35 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

A short plan: Neutree is a young project, so a generalist mostly needs to know what problem it addresses.

---

## Current state (late 2026)

As organizations move from hosted model APIs to running open models on their own hardware, they need more than an inference engine: a way to give many teams access to shared models, with authentication, quotas, usage accounting and routing across clusters. Neutree, an open-source project started in 2025, aims to be that "model-as-a-service" layer: an OpenAI-compatible gateway in front of models deployed on Kubernetes or on plain machines (with Ray and Docker), across NVIDIA, AMD and Intel accelerators. The April 2026 Radar put it in Assess, noting that it's still new and its ecosystem and maturity are evolving. Its community is small. It isn't in the November 2026 Radar.

## Level 1 — What it is (~15 min)

Know what a private model-as-a-service platform adds on top of an inference engine.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/neutree) (~1 min) — the gap it fills: multi-tenancy, access control, usage accounting and hardware abstraction for self-hosted models.
- [ ] **~10 min** · Skim: [Neutree](https://github.com/neutree-ai/neutree) (README) — the features, the supported environments, and the roadmap. Notice what's still on the roadmap.

## Level 2 — What would you need? (~20 min)

Work out the requirements for serving models to many teams, and compare the options.

- [ ] **~20 min** · **Do:** Imagine your organization runs a few open models for several internal teams. List what you'd need beyond the inference engine: per-team API keys, quotas, cost reporting, routing to the right cluster, support for different GPUs. Mark which of these Neutree covers today. Then compare it with building the same on Kubernetes tools like [[KServe]] or [[llm-d]]. Done when you can say which option you'd evaluate first, and why.

## Wrap-up

This plan covers it for a generalist. If you evaluate it, check the project's activity and community before investing, as the blip advises.

## Review the blip

- [ ] **~5 min** · Re-read [Neutree](https://www.thoughtworks.com/radar/platforms/neutree) now that you know the topic.

## Related blips

- **[[KServe]]**: a Kubernetes platform for serving models, which covers the serving side of the same problem.
- **[[llm-d]]**: another Kubernetes-native way to serve LLMs at scale.
