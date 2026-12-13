- **Blip:** [Karmada](https://www.thoughtworks.com/radar/platforms/karmada)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know Kubernetes well, and GitOps tools like Argo CD or Flux.

---

## Current state (late 2026)

Organizations often run many Kubernetes clusters, across clouds, regions and data centers, and deploying to all of them usually means GitOps tools plus custom scripts. Karmada ("Kubernetes Armada") is a control plane for multiple clusters: you submit ordinary Kubernetes resources to it, plus policies saying where they should run, and it schedules them across clusters, with failover between them. It continues the ideas of Kubernetes' own retired federation projects (KubeFed). The November 2025 Radar put it in Assess, advising teams to check the maturity of the features they need, and noting that networking, state and storage across clusters are outside its scope, so most teams still need a service mesh. It has since graduated in the Cloud Native Computing Foundation, a sign of maturity. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Explain what a multi-cluster control plane adds to GitOps.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/karmada) (~2 min) — orchestration across clusters with Kubernetes-native APIs, and what's out of scope.
- [ ] **~10 min** · Read: [What is Karmada?](https://karmada.io/docs/) and [Concepts](https://karmada.io/docs/core-concepts/concepts/) (Karmada docs, ~3 min together) — the control plane, resource templates, and the propagation policies that decide where resources go.

## Level 2 — Propagate a deployment (~45 min)

Run Karmada locally, and spread one deployment over several clusters.

- [ ] **~45 min** · **Do:** Following the [Installation](https://karmada.io/docs/installation/) docs, start the local setup script that creates a Karmada control plane and member clusters with kind. Then follow [Propagate a deployment by Karmada](https://karmada.io/docs/get-started/nginx-example/) and change the policy to split the replicas between two clusters. Done when you can say how this compares with deploying to each cluster separately through GitOps.

## Wrap-up

This plan covers it for a generalist. Plan separately for traffic between clusters, usually with a service mesh, and for stateful workloads.

## Review the blip

- [ ] **~5 min** · Re-read [Karmada](https://www.thoughtworks.com/radar/platforms/karmada) now that you know the topic.

## Related blips

- **[[GitOps]]**: the usual way to deploy to multiple clusters today, which Karmada can replace or complement.
- **[[Argo CD]]**: a GitOps tool that many teams combine with custom scripts for multi-cluster deployments.
- **[[Istio]]**: a service mesh, still needed for traffic handling across the clusters Karmada manages.
- **[[Service mesh]]**: the technique that covers the cross-cluster networking Karmada leaves out.
