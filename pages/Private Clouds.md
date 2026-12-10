- **Blip:** [Private Clouds](https://www.thoughtworks.com/radar/platforms/private-clouds)
- **Time:** ~25 minutes
- **Radar edition:** March 2012 to July 2014 (four editions)
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[OpenStack]], the main open-source tool for building private clouds.

---

## Current state (late 2026)

A private cloud offers the self-service and elasticity of a public cloud on hardware that one organization owns or controls. In 2012, companies built them for privacy, security, or to reuse hardware they had already bought, with OpenStack, VMware or Cloud Foundry. Many projects disappointed, because, as the blip warns, compute and storage are only the start: the public clouds offer hundreds of services that a private cloud must build itself. The public cloud won most new workloads. Private clouds came back for new reasons in the 2020s, though: the cost of large, stable workloads in the public cloud, data sovereignty rules, AI hardware, and Broadcom's price rises for VMware, which pushed many companies to rethink their infrastructure.

## Level 1 — Why some companies leave the public cloud (~25 min)

The case for owning your infrastructure, from a company that went back.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/private-clouds) (~3 min) — read the October 2012 and July 2014 versions. Note the warning about the services that a private cloud must build itself.
- [ ] **~20 min** · Read: [Why we're leaving the cloud](https://world.hey.com/dhh/why-we-re-leaving-the-cloud-654b47e0) (David Heinemeier Hansson, Oct 2022, ~4 min) — the creator of Ruby on Rails explains why 37signals moved its applications off AWS, onto its own servers. Note which kinds of companies he thinks should stay in the cloud.

## Wrap-up

This plan covers it. The open-source software for private clouds is covered in [[OpenStack]], and mixing private and public clouds in [[Hybrid clouds]].

## Review the blip

- [ ] **~5 min** · Re-read [Private Clouds](https://www.thoughtworks.com/radar/platforms/private-clouds) now that you know the topic.

## Related blips

- **[[OpenStack]]**: the July 2014 version names OpenStack-based private clouds.
- **[[Cloud Foundry]]**: the July 2014 version names it as a platform-as-a-service option for private clouds.
- **[[Hybrid clouds]]**: a blip from the same editions that combines private data centers with public clouds.
