- **Blip:** [Oxide](https://www.thoughtworks.com/radar/platforms/oxide)
- **Time:** ~45 minutes
- **Radar edition:** November 2025
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-13
- **Status:** #undone

A short plan: Oxide sells rack-scale hardware, so the plan is about the idea, not hands-on practice.

---

## Current state (late 2026)

Organizations that need their own data centers, for cost, regulation or data sovereignty, usually assemble servers, switches and software from many vendors, and never get the experience of a public cloud. Oxide, founded in 2019 by Steve Tuck and Bryan Cantrill, sells a "cloud computer" instead: a rack with compute, networking and storage, designed together from the circuit boards and firmware up, with cloud-style APIs for provisioning, and no software license fees. Much of its software, written in Rust, is open source, including Hubris, a small kernel for the rack's microcontrollers. The November 2025 Radar put it in Assess for those who need private infrastructure. Oxide has grown since, raising a large funding round in 2026. It isn't in the 2026 Radars.

## Level 1 — What it is (~20 min)

Explain what makes Oxide different from assembling your own servers or buying hyper-converged infrastructure.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/oxide) (~2 min) — on-premises elastic infrastructure, the comparison with hyper-converged products, and Hubris.
- [ ] **~15 min** · Read: [The Cloud Computer](https://oxide.computer/blog/the-cloud-computer) (Bryan Cantrill, Oxide, Oct 2023, ~7 min) — the launch post: why the founders thought on-premises computing needed to be redesigned from scratch. It's from the company, so read it for the reasoning.

## Level 2 — Cloud or your own rack? (~25 min)

Weigh the cases for public cloud and for on-premises cloud.

- [ ] **~25 min** · **Do:** Pick a workload you know that runs in a public cloud. List what would push it on-premises (steady load, data rules, cost at scale, latency) and what keeps it in the cloud (elastic demand, managed services, no hardware team). Then note which of the cloud's advantages an integrated rack with cloud APIs would keep, and which it wouldn't. Done when you can say whether that workload would be a candidate.

## If you have extra time

- [ ] **~15 min** · Skim: [Hubris](https://hubris.oxide.computer/) (Oxide) — the open-source kernel for microcontrollers mentioned in the blip, an example of how far down the stack Oxide builds its own software.

## Wrap-up

This plan covers it for a generalist. Oxide offers remote trials on a real rack, for organizations that are seriously evaluating it.

## Review the blip

- [ ] **~5 min** · Re-read [Oxide](https://www.thoughtworks.com/radar/platforms/oxide) now that you know the topic.

## Related blips

- **[[Rust]]**: the language Oxide writes most of its software in, from firmware to the control plane.
