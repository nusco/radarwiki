- **Blip:** [Service mesh without sidecar](https://www.thoughtworks.com/radar/techniques/service-mesh-without-sidecar)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** March 2022 and November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know what a service mesh is, and the basics of Kubernetes.

---

## Current state (late 2026)

Service meshes like Istio traditionally run a proxy, a *sidecar*, next to every service instance, which adds memory, latency and operational work with every pod. In 2022 the Radar noted a first alternative, eBPF-based meshes like Cilium's, which push networking into the Linux kernel. In November 2025 it highlighted Istio's ambient mode, generally available since 2024: a shared proxy on each node (ztunnel) handles encryption and basic traffic, and an optional per-namespace proxy (waypoint) adds the richer features only where they're needed. Thoughtworks teams had good results on small clusters, with less experience at large scale. The blip isn't in the 2026 Radars.

## Level 1 — Why drop the sidecar (~35 min)

Explain the cost of sidecars, and how ambient mode splits the mesh into layers.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/service-mesh-without-sidecar) (~3 min for both versions) — read March 2022 for the eBPF approach, then November 2025 for ambient mode.
- [ ] **~30 min** · Read: [Introducing Ambient Mesh](https://istio.io/latest/blog/2022/introducing-ambient-mesh/) (John Howard and others, Istio blog, Sep 2022, ~8 min) — the announcement by its designers: the problems with sidecars, and why the mesh was split into a secure L4 layer and an optional L7 layer.

## Level 2 — Try it (~40 min)

Run Istio in ambient mode, and add L7 features where you need them.

- [ ] **~40 min** · **Do:** Follow the [Getting Started](https://istio.io/latest/docs/ambient/getting-started/) guide (Istio docs) on a local cluster, like kind. Add a namespace to the ambient mesh, check that traffic between services is encrypted without any sidecar, and then deploy a waypoint proxy to apply an L7 policy. Look at the pods: count the proxies compared with a sidecar mesh. Done when you can say what you'd gain and lose by moving a mesh you know to ambient mode.

## Wrap-up

This plan covers it. The mesh itself has its own plan, [[Istio]], and the general idea in [[Service mesh]].

## Review the blip

- [ ] **~5 min** · Re-read [Service mesh without sidecar](https://www.thoughtworks.com/radar/techniques/service-mesh-without-sidecar) now that you know the topic.

## Related blips

- **[[Istio]]**: the service mesh whose ambient mode the November 2025 blip describes.
