- **Blip:** [SpinKube](https://www.thoughtworks.com/radar/platforms/spinkube)
- **Time:** ~1 hour
- **Radar edition:** October 2024
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-16
- **Status:** #undone

This plan assumes that you know the basics of [[Kubernetes]], and what [[WebAssembly]] is. The exercise needs Docker and a local Kubernetes tool such as k3d.

---

## Current state (late 2026)

SpinKube runs WebAssembly applications on Kubernetes, alongside or instead of containers. Its apps are built with Spin, Fermyon's framework for serverless WebAssembly functions, and start in about a millisecond, compared with seconds for a container, so they can scale to zero and back on demand without keeping capacity in reserve. It adds a Kubernetes operator, a runtime shim for containerd, and tools to package and deploy apps as Kubernetes resources. It joined the CNCF in January 2025, as Spin had before. In December 2025, Akamai acquired Fermyon to power serverless functions on its edge network, and said that Spin and SpinKube would stay open source. WebAssembly on the server is still a niche next to containers, but serverless and edge computing are where it fits best.

## Level 1 — What it is (~20 min)

Know why WebAssembly suits serverless workloads on Kubernetes.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/spinkube) (~1 min) — container cold starts, millisecond startup, and serverless on Kubernetes.
- [ ] **~15 min** · Read: [SpinKube](https://www.spinkube.dev/) and its [Overview](https://www.spinkube.dev/docs/overview/) (SpinKube docs, ~3 min) — the parts of SpinKube and how they fit into a cluster.

## Level 2 — Run a Wasm app on Kubernetes (~35 min)

Deploy a Spin app to a local cluster, and see how fast it starts.

- [ ] **~35 min** · **Do:** Follow the [Quickstart](https://www.spinkube.dev/docs/install/quickstart/) (SpinKube docs) to create a local cluster with k3d, install SpinKube, and deploy a sample Spin app. Call it, scale it, and look at the resources Kubernetes created. Done when the app responds, and you can say which of your workloads would benefit from starting in milliseconds.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [SpinKube](https://www.thoughtworks.com/radar/platforms/spinkube) now that you know the topic.

## Related blips

- **[[WebAssembly]]**: the technology whose millisecond startup time makes SpinKube's serverless approach possible.
- **[[Spinnaker]]**: the Radar lists it as related, but neither blip mentions the other, and they have little in common beyond the name. It's probably a mistake on the Radar's site.
