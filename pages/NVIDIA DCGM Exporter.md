- **Blip:** [NVIDIA DCGM Exporter](https://www.thoughtworks.com/radar/tools/nvidia-dcgm-exporter)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know [[Prometheus]] and the basics of monitoring. A short plan: the tool matters to teams that run their own GPUs.

---

## Current state (late 2026)

NVIDIA's Data Center GPU Manager (DCGM) collects detailed health and performance data from GPUs, in NVIDIA's own format. The DCGM Exporter, an open-source companion, publishes those metrics (utilization, temperature, power, memory errors and more) for Prometheus, so they show up in standard dashboards and alerts, usually on Kubernetes. The November 2025 Radar put it in Trial for teams that train or fine-tune models on their own clusters, where one slow GPU, a *straggler*, can hold back a whole synchronous training job. It's the standard way to get GPU metrics into a Prometheus stack. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Know which GPU metrics matter, and how the exporter gets them to your monitoring.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/nvidia-dcgm-exporter) (~1 min) — the metrics it exposes, and the straggler problem.
- [ ] **~15 min** · Read: [DCGM Exporter](https://docs.nvidia.com/datacenter/cloud-native/gpu-telemetry/latest/dcgm-exporter.html) (NVIDIA docs, ~5 min) — how it runs (as a container or on Kubernetes), which metrics it collects by default, and how to choose your own.

## Level 2 — See the metrics (~30 min)

Get GPU metrics into a dashboard, or plan how you would.

- [ ] **~30 min** · **Do:** If you have a machine with an NVIDIA GPU, run the exporter in Docker as shown in the [README](https://github.com/NVIDIA/dcgm-exporter), scrape it with Prometheus, and import the [NVIDIA DCGM Exporter Dashboard](https://grafana.com/grafana/dashboards/12239-nvidia-dcgm-exporter-dashboard/) into Grafana. Put the GPU under load and watch utilization, power and temperature. If you don't have a GPU, use the docs to pick the five metrics you'd alert on for a multi-GPU training job, and write the alert rules. Done when you can say how you'd spot a straggler.

## Wrap-up

This plan covers it for a generalist. Placing jobs on GPUs well in the first place is covered in [[Topology-aware scheduling]]. The research on stragglers that the blip cites is [Understanding Stragglers in Large Model Training Using What-if Analysis](https://arxiv.org/abs/2505.05713) (May 2025).

## Review the blip

- [ ] **~5 min** · Re-read [NVIDIA DCGM Exporter](https://www.thoughtworks.com/radar/tools/nvidia-dcgm-exporter) now that you know the topic.

## Related blips

- **[[Prometheus]]**: the monitoring system that the exporter publishes GPU metrics to.
- **[[Grafana Alloy]]**: Grafana's telemetry collector, which can scrape the exporter's metrics.
