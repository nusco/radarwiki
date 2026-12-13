- **Blip:** [groundcover](https://www.thoughtworks.com/radar/platforms/groundcover)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know Kubernetes and the basics of observability: logs, metrics and traces.

---

## Current state (late 2026)

Most observability tools need instrumentation: an SDK or agent in each application, which takes work and misses whatever isn't instrumented. eBPF, a Linux kernel technology for running small, safe programs inside the kernel, lets a tool observe network calls and system activity of every process from outside. groundcover, a commercial platform, builds on it: one sensor per cluster collects logs, traces, metrics and Kubernetes events with no code changes. It also offers a bring-your-own-cloud (BYOC) setup, where the data stays in your own cloud account, and pricing that doesn't depend on data volume. The November 2025 Radar put it in Assess. Other eBPF-based tools exist, including open-source ones like Pixie and Coroot. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Explain what zero-instrumentation observability gives you, and what BYOC means.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/groundcover) (~1 min) — the eBPF sensor, BYOC and pricing.
- [ ] **~15 min** · Read: [Introduction](https://docs.groundcover.com/) and [BYOC](https://docs.groundcover.com/architecture/byoc) (groundcover docs, ~8 min together) — how the sensor collects data from the kernel, and which parts run in your cloud account rather than the vendor's.

## Level 2 — Observe without instrumenting (~30 min)

Connect a cluster, and see what you get without touching the code.

- [ ] **~30 min** · **Do:** Sign up for groundcover's free plan and [connect a Kubernetes cluster](https://docs.groundcover.com/getting-started/installation-and-updating/connect-kubernetes-cluster), like a local kind cluster running a couple of services that call each other. Without changing any code, find the calls between the services, their latency, and the logs of one request. Done when you can say what you'd still need to instrument by hand, if anything.

## Wrap-up

This plan covers it for a generalist. The kernel technology behind it is covered in [[eBPF]].

## Review the blip

- [ ] **~5 min** · Re-read [groundcover](https://www.thoughtworks.com/radar/platforms/groundcover) now that you know the topic.

## Related blips

- **[[eBPF]]**: the kernel technology that lets groundcover observe applications without instrumenting them.
