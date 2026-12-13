- **Blip:** [Uncloud](https://www.thoughtworks.com/radar/platforms/uncloud)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you know Docker Compose.

---

## Current state (late 2026)

Many teams run applications that are too big for one server but too small to justify Kubernetes. Uncloud, an open-source tool by Pasha Sviderski started in 2024, takes Docker Compose files to production across several machines: it links cloud VMs and bare-metal servers into a private WireGuard network, and uses the Caddy reverse proxy for automatic HTTPS and load balancing, with zero-downtime rolling deployments. It has no central control plane: the machines share state among themselves, so the cluster keeps working if one goes offline. The November 2025 Radar put it in Assess. It's a young project with a small team, so weigh that against the simplicity it offers. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Explain what Uncloud gives you between Docker Compose and Kubernetes.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/uncloud) (~1 min) — WireGuard, Caddy, and the decentralized design.
- [ ] **~10 min** · Read: [Overview](https://uncloud.run/docs/) (Uncloud docs, ~5 min) — the features, the use cases, and how it differs from Kubernetes and Swarm.

## Level 2 — Deploy across machines (~45 min)

Run a multi-machine cluster, and deploy an app to it.

- [ ] **~45 min** · **Do:** Get two small VMs from any cloud provider, or two machines at home. Follow [Deploy a demo app](https://uncloud.run/docs/getting-started/deploy-demo-app/) (Uncloud docs) to create a cluster and deploy the demo app with HTTPS. Then deploy a Compose file of your own, scale a service to both machines, and stop one machine to see what keeps working. Done when you can say whether it would cover the apps you'd otherwise put on Kubernetes, and delete the VMs afterwards.

## Wrap-up

This plan covers it for a generalist.

## Review the blip

- [ ] **~5 min** · Re-read [Uncloud](https://www.thoughtworks.com/radar/platforms/uncloud) now that you know the topic.

## Related blips

- **[[Kubernetes]]**: the container orchestrator whose operational overhead Uncloud aims to avoid.
- **[[Nomad]]**: another lighter alternative to Kubernetes for running workloads across machines.
