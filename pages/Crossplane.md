- **Blip:** [Crossplane](https://www.thoughtworks.com/radar/languages-and-frameworks/crossplane)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** October 2021 and November 2025
- **Quadrant:** Languages & Frameworks
- **Ring:** Trial
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know Kubernetes, what an operator is, as covered in [[Kubernetes Operators]], and an infrastructure-as-code tool like [[Terraform]].

---

## Current state (late 2026)

Crossplane, a Cloud Native Computing Foundation project, uses the Kubernetes control plane to manage things outside the cluster, like databases, buckets and load balancers in the cloud: you declare them as Kubernetes resources, and Crossplane creates them and corrects any drift. With "compositions", platform teams define their own higher-level APIs, like "a database for my service", that bundle several resources. The Radar put it in Assess in 2021 and in Trial in November 2025, with clear advice: it works best for targeted uses next to workloads in Kubernetes, layered on top of a foundation built with an infrastructure-as-code tool, and teams that went all-in on it as a Terraform replacement often struggled. Crossplane 2, released in 2025, now presents itself as a control plane framework for platform engineering. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Explain how Crossplane manages infrastructure from Kubernetes, and where it fits.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/languages-and-frameworks/crossplane) (~3 min for both versions) — the 2021 version explains the idea, and the 2025 version says where it works and where it doesn't.
- [ ] **~15 min** · Read: [What's Crossplane?](https://docs.crossplane.io/latest/whats-crossplane/) (Crossplane docs, ~5 min) — control planes, managed resources and compositions.

## Level 2 — Build a composition (~55 min)

Define your own API for a bundle of resources.

- [ ] **~55 min** · **Do:** On a local cluster, like kind, follow [Get Started With Composition](https://docs.crossplane.io/latest/get-started/get-started-with-composition/) (Crossplane docs) to define a custom API and a composition behind it, then create an instance and watch Crossplane create the resources. Delete a resource by hand and watch it come back. Done when you can name one resource in your own setup you'd manage with Crossplane, and one you'd keep in Terraform, with a reason for each.

## Wrap-up

This plan covers it for a generalist. Before adopting it, follow the blip's advice: start with a narrow use case, not a full migration from your infrastructure-as-code tool.

## Review the blip

- [ ] **~5 min** · Re-read [Crossplane](https://www.thoughtworks.com/radar/languages-and-frameworks/crossplane) now that you know the topic.

## Related blips

- **[[Kubernetes Operators]]**: Crossplane is built on the operator pattern, with side effects outside the cluster.
- **[[Kube-managed cloud services]]**: the technique that Crossplane implements, managing cloud services from Kubernetes.
- **[[Terraform]]**: the infrastructure-as-code tool that the Radar advises keeping as the foundation, with Crossplane on top.
