- **Blip:** [SkyPilot](https://www.thoughtworks.com/radar/platforms/skypilot)
- **Time:** ~1 hour 25 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

This plan assumes that you've run workloads on at least one cloud provider, and know the basics of Kubernetes.

---

## Current state (late 2026)

GPUs are scarce and priced differently across clouds and regions, so AI teams spend a lot of effort finding capacity and moving jobs to wherever it is. SkyPilot, an open-source project from UC Berkeley's Sky Computing Lab, acts as a broker: you describe a job and the resources it needs, and SkyPilot finds the cheapest available place to run it, across clouds and Kubernetes clusters, then provisions it, with spot instances and automatic recovery. For infrastructure teams, it brings the ease of HPC schedulers like Slurm to Kubernetes, with gang scheduling and direct SSH into pods. The November 2025 Radar put it in Assess. The project now has a company behind it and positions itself as a platform for AI compute. It isn't in the 2026 Radars.

## Level 1 — The idea of an intercloud broker (~50 min)

Explain why a broker across clouds makes sense for AI workloads.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/skypilot) (~1 min) — finding the cheapest available GPUs, and the Slurm-like experience on Kubernetes.
- [ ] **~45 min** · Watch: [SkyPilot: An Intercloud Broker for Sky Computing](https://www.usenix.org/conference/nsdi23/presentation/yang-zongheng) (Zongheng Yang et al., NSDI 2023, 17 min talk) — the research behind SkyPilot: why moving workloads between clouds matters, and how a broker picks where to run them.

## Level 2 — Launch a job (~35 min)

Run a task through SkyPilot, and see how it picks resources.

- [ ] **~35 min** · **Do:** Follow the [Quickstart](https://docs.skypilot.co/en/latest/getting-started/quickstart.html) (SkyPilot docs) with a cloud account you have, or with a local Kubernetes cluster as described in [Using Kubernetes](https://docs.skypilot.co/en/latest/reference/kubernetes/index.html). Write a task file, look at the resource options SkyPilot considers and their prices, launch the task, SSH into it, and tear it down. Done when you can say how much your team could save, or simplify, by not tying jobs to one cloud.

## Wrap-up

This plan covers it for a generalist. Serving models efficiently on the GPUs it finds is covered in [[vLLM]].

## Review the blip

- [ ] **~5 min** · Re-read [SkyPilot](https://www.thoughtworks.com/radar/platforms/skypilot) now that you know the topic.

## Related blips

- **[[vLLM]]**: an inference engine commonly deployed on GPUs that SkyPilot provisions.
