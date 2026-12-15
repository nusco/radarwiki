- **Blip:** [Dapr](https://www.thoughtworks.com/radar/platforms/dapr)
- **Time:** ~1 hour 20 minutes
- **Radar edition:** April 2023 and April 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you've built or worked on microservices. The exercise needs Docker.

---

## Current state (late 2026)

Dapr (Distributed Application Runtime) is an open-source runtime that Microsoft started in 2019. It runs as a sidecar next to each service and offers "building blocks" through plain HTTP or gRPC APIs: service calls, pub/sub messaging, state storage, secrets, actors, workflows and more. Each building block is backed by a pluggable component, so you can swap Redis for Kafka, or one cloud for another, without changing your code. It joined the CNCF and became a [graduated project](https://www.cncf.io/announcements/2024/11/12/cloud-native-computing-foundation-announces-dapr-graduation/) in November 2024. Since the blip it has leaned toward durable execution: its docs now put its workflow engine at the center, and Dapr Agents, a framework for durable AI agents built on it, reached version 1.0.

## Level 1 — What it is (~25 min)

Know what a building block is, and how Dapr differs from a service mesh.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/dapr) (~2 min) — read both versions: the sidecar, the building blocks, and the confusion with service meshes.
- [ ] **~20 min** · Read: [Building blocks](https://docs.dapr.io/concepts/building-blocks-concept/) (Dapr docs, ~4 min) — the list of building blocks, and how each one is backed by swappable components. Click through to two building blocks that you'd use, such as pub/sub and state management.

## Level 2 — Use it (~55 min)

Run two services that talk through Dapr, and swap the infrastructure behind them.

- [ ] **~55 min** · **Do:** Install the Dapr CLI and initialize Dapr locally, following [Install the Dapr CLI](https://docs.dapr.io/getting-started/install-dapr-cli/) (Dapr docs). Then work through [Quickstart: Publish and Subscribe](https://docs.dapr.io/getting-started/quickstarts/pubsub-quickstart/) (Dapr docs) in the language you know best. Look at the component YAML file that connects pub/sub to Redis. Done when the services exchange messages, and you can explain what you'd change, and what you wouldn't, to move from Redis to another broker.

## Wrap-up

This plan covers it for a generalist. If you build AI agents that must survive crashes and restarts, look at [Dapr Agents](https://docs.dapr.io/developing-ai/dapr-agents/) (Dapr docs).

## Review the blip

- [ ] **~5 min** · Re-read [Dapr](https://www.thoughtworks.com/radar/platforms/dapr) now that you know the topic.

## Related blips

- **[[Service mesh]]**: another sidecar-based technology that Dapr is often confused with, focused on the network rather than the application.
- **[[dotNET Aspire|.NET Aspire]]**: another tool for building distributed applications, which can run Dapr as part of its local setup.
