- **Blip:** [Kueue](https://www.thoughtworks.com/radar/tools/kueue)
- **Time:** ~1 hour
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know Kubernetes, including Jobs.

---

## Current state (late 2026)

Kubernetes schedules pods one at a time, as soon as there's room, which suits web services but not batch work like ML training, where a job should wait its turn until all the resources it needs are free, within a team's quota. Kueue, a project of Kubernetes' own Special Interest Groups, adds that layer: it queues jobs and decides when to admit them, by priority, quota and fair sharing, while the normal scheduler still places the pods. It supports Kubeflow training jobs, Ray and plain Jobs, and placement by hardware topology. The November 2025 Radar put it in Assess, especially for ML workloads. It isn't in the 2026 Radars.

## Level 1 — What it is (~15 min)

Explain what job queueing adds to the Kubernetes scheduler.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/kueue) (~1 min) — job-level admission by order, quota, priority and topology.
- [ ] **~10 min** · Read: [Overview](https://kueue.sigs.k8s.io/docs/overview/) and skim [Concepts](https://kueue.sigs.k8s.io/docs/concepts/) (Kueue docs, ~5 min together) — the resource model: cluster queues with quotas, local queues per namespace, and workloads.

## Level 2 — Queue some jobs (~45 min)

Set up quotas, and watch jobs wait for their turn.

- [ ] **~45 min** · **Do:** On a local cluster, like kind, install Kueue and follow [Run A Kubernetes Job](https://kueue.sigs.k8s.io/docs/tasks/run/jobs/) (Kueue docs). Give the queue a small CPU quota, then submit more jobs than it allows at once, and watch them stay suspended until earlier ones finish. Add a second queue with a higher priority, and see who goes first. Done when you can explain to someone why a pending job is waiting.

## Wrap-up

This plan covers it. Placing jobs according to how GPUs are connected is covered in [[Topology-aware scheduling]].

## Review the blip

- [ ] **~5 min** · Re-read [Kueue](https://www.thoughtworks.com/radar/tools/kueue) now that you know the topic.

## Related blips

- **[[Topology-aware scheduling]]**: Kueue can admit jobs based on the topology of the hardware they'll run on.
