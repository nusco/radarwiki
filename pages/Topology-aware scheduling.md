- **Blip:** [Topology-aware scheduling](https://www.thoughtworks.com/radar/techniques/topology-aware-scheduling)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the basics of Kubernetes scheduling. A generalist's plan: the technique matters to teams that run large AI workloads on their own GPU clusters.

---

## Current state (late 2026)

Modern AI accelerators work as networks: in a rack-scale system like NVIDIA's GB200 NVL72, 72 GPUs are linked so tightly that they act almost as one, but a job that spills across switches or racks slows down sharply. Standard schedulers, Kubernetes' included, treat GPUs as interchangeable and scatter a job's pods wherever there's room. Topology-aware scheduling places them according to the hardware layout: training jobs on contiguous, high-bandwidth groups of GPUs, inference spread for availability but kept close to its data. The November 2025 Radar put it in Assess, expecting it to become essential, and Thoughtworks teams were assessing Kueue for it. It isn't in the 2026 Radars.

## Level 1 — Why placement matters (~15 min)

Explain why where a job lands can matter as much as how many GPUs it gets.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/topology-aware-scheduling) (~2 min) — the NVL72 and Groq examples, and the different needs of training and inference.
- [ ] **~10 min** · Skim: [GB200 NVL72](https://www.nvidia.com/en-us/data-center/gb200-nvl72/) (NVIDIA) — a vendor page, but the quickest way to see what a rack-scale system is: 72 GPUs connected by NVLink into a single domain.

## Level 2 — How a scheduler does it (~30 min)

See how Kueue lets a job ask for GPUs that are close together.

- [ ] **~15 min** · Read: [Topology-Aware Scheduling](https://kueue.sigs.k8s.io/docs/concepts/topology_aware_scheduling/) (Kueue docs, ~5 min for the introduction and motivation) — how a cluster's topology (blocks, racks, hosts) is described, and how a workload asks to be placed within one level. Skip the configuration details.
- [ ] **~15 min** · **Do:** Imagine a cluster of 8 racks with 8 GPUs per host. Write down how you'd place two jobs: a training job that needs 32 GPUs and synchronizes after every step, and an inference service with 8 replicas that must survive a rack failure. For each, note what a scheduler that ignored topology would do instead, and what it would cost. Done when you can explain the difference to someone who runs Kubernetes but not AI workloads.

## Wrap-up

This plan covers it for a generalist. The scheduler the blip mentions has its own plan, [[Kueue]].

## Review the blip

- [ ] **~5 min** · Re-read [Topology-aware scheduling](https://www.thoughtworks.com/radar/techniques/topology-aware-scheduling) now that you know the topic.

## Related blips

- **[[Kueue]]**: a Kubernetes job queueing system with topology-aware scheduling, which Thoughtworks teams are assessing.
