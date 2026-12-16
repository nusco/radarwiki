- **Blip:** [LinearB](https://www.thoughtworks.com/radar/tools/linearb)
- **Time:** ~30 minutes
- **Radar edition:** April 2024 and October 2024
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-16
- **Status:** #undone

This plan builds on [[DORA metrics]], including its exercise where you estimate the metrics by hand.

---

## Current state (late 2026)

LinearB is a commercial "software engineering intelligence" platform: it connects to Git hosts, issue trackers and CI/CD tools, and computes engineering metrics automatically, with a strong focus on the DORA metrics, which teams otherwise gather with custom dashboards or by hand. It also benchmarks teams and automates parts of the workflow, such as routing pull requests. Since the blip, LinearB has followed the AI wave: it now presents itself as a "context layer" for engineering data, measuring the return on AI coding tools and exposing its data to coding agents through an MCP server. It competes with platforms like Jellyfish, Swarmia and DX. The usual caution applies to all of them: metrics help teams improve, but turn harmful when they're used to judge individuals.

## Level 1 — What it is (~10 min)

Know what an engineering intelligence platform measures.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/linearb) (~2 min for both versions) — benchmarking, workflow automation, and automatic collection of the DORA metrics.
- [ ] **~5 min** · Skim: [LinearB](https://linearb.io/) (LinearB's site) — how the product presents itself today, including its focus on AI tools and agents.

## Level 2 — Is it worth it? (~15 min)

Decide whether automated metrics would help your team.

- [ ] **~15 min** · **Do:** Look back at how you estimated the DORA metrics by hand in the [[DORA metrics]] exercise. Write down which numbers were hard to get, and which decisions you'd make differently with them updated every day. Then list the data sources a platform like LinearB would need access to. Done when you can say whether automating the metrics would change how your team works, or just produce more dashboards.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [LinearB](https://www.thoughtworks.com/radar/tools/linearb) now that you know the topic.

## Related blips

- **[[DORA metrics]]**: the software delivery metrics that LinearB tracks automatically.
