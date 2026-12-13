- **Blip:** [OptScale](https://www.thoughtworks.com/radar/platforms/optscale)
- **Time:** ~45 minutes
- **Radar edition:** April 2026
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you know the basics of cloud billing.

---

## Current state (late 2026)

FinOps, the practice of making engineering teams accountable for their cloud spending, grew into a discipline with its own foundation in the late 2010s, and most of its tools are commercial suites. OptScale, from the company Hystax, is an open-source alternative that reads billing and usage data from AWS, Azure, Google Cloud, Alibaba Cloud and Kubernetes, and adds recommendations, budgets, anomaly detection and alerts. The April 2026 Radar put it in Assess, with a focus on AI and machine learning workloads, where GPU and experiment costs can spike fast. The catch is the operational effort: it's a platform to run, not a plug-and-play product. It isn't in the November 2026 Radar.

## Level 1 — FinOps and OptScale (~20 min)

Know what FinOps asks of engineering teams, and what OptScale offers.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/optscale) (~1 min) — the comparison with OpenCost and commercial suites, and the operational trade-offs.
- [ ] **~15 min** · Read: [What is FinOps?](https://www.finops.org/introduction/what-is-finops/) (FinOps Foundation, ~5 min) — the definition and principles of the practice that OptScale supports.

## Level 2 — Would you run it? (~25 min)

See what OptScale covers, and decide whether it's worth operating.

- [ ] **~10 min** · Skim: [OptScale](https://github.com/hystax/optscale) (README) — the features, the supported clouds, and the ML-specific parts like experiment and GPU cost tracking. Note what it takes to deploy it.
- [ ] **~15 min** · **Do:** For a cloud account or team you know, list the three cost questions you can't answer easily today, like "which experiments cost the most last month?" or "which team owns this spike?". For each, note whether OptScale would answer it, and whether your cloud provider's own tools already do. Done when you can say whether running OptScale is worth its operational cost for you.

## Wrap-up

This plan covers it for a generalist. For Kubernetes costs only, the lighter [[OpenCost]] may be enough.

## Review the blip

- [ ] **~5 min** · Re-read [OptScale](https://www.thoughtworks.com/radar/platforms/optscale) now that you know the topic.

## Related blips

- **[[OpenCost]]**: an open-source tool for Kubernetes cost monitoring, which OptScale goes beyond with non-Kubernetes FinOps.
