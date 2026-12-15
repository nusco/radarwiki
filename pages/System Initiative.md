- **Blip:** [System Initiative](https://www.thoughtworks.com/radar/tools/system-initiative)
- **Time:** ~30 minutes
- **Radar edition:** April 2024 and April 2025
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know infrastructure as code, for example with Terraform.

---

## Current state (late 2026)

System Initiative was an open-source DevOps tool from Adam Jacob, the co-founder of Chef. Instead of writing infrastructure as code, you worked on a live model of your infrastructure, a kind of digital twin, through a visual interface: changes to the model became change sets applied to the real infrastructure, and changes to the infrastructure showed up in the model. The Radar liked it as a radical break from infrastructure as code. It didn't last: the team turned to AI agents and built a new tool, the company became Swamp Club, and in February 2026 it archived System Initiative's code. Its successor, [[Swamp]], keeps the idea of modeling external systems, but has coding agents write the automation instead of a GUI.

## Level 1 — What it was (~25 min)

Know what System Initiative tried to replace, and how.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/system-initiative) (~3 min) — read both versions. The 2024 one explains the digital-twin idea.
- [ ] **~20 min** · Read: [System Initiative Launches DevOps Platform to Address Cloud Stack Drift](https://www.infoq.com/news/2024/09/system-initiative/) (Matt Saunders, InfoQ, Sep 2024, ~5 min) — the launch: why Jacob thought infrastructure as code had hit its limits, and how the digital twin and the collaborative interface worked.

## Wrap-up

This plan covers it: the tool is gone, and its ideas live on in [[Swamp]]. The broader practice it challenged is [[Infrastructure as code]].

## Review the blip

- [ ] **~5 min** · Re-read [System Initiative](https://www.thoughtworks.com/radar/tools/system-initiative) now that you know the topic.

## Related blips

- **[[Swamp]]**: the newer tool from the same team, which replaces System Initiative.
- **[[Terraform]]**: the dominant infrastructure-as-code tool that System Initiative tried to move beyond.
