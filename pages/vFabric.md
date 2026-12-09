- **Blip:** [vFabric](https://www.thoughtworks.com/radar/platforms/vfabric)
- **Time:** ~20 minutes
- **Radar edition:** January 2011 to March 2012 (three editions)
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-09
- **Status:** #undone

vFabric no longer exists, so this is a quick historical plan. It assumes that you know what a platform as a service is, for example from [[Heroku]].

---

## Current state (late 2026)

In 2010, VMware wanted to move from virtual machines up to the applications that ran on them. It had bought SpringSource, the company behind the Spring framework, and it bundled Spring with a set of open-source servers and its own products under the name vFabric: tc Server (a version of Tomcat), RabbitMQ for messaging, GemFire for in-memory data, and Hyperic for monitoring. The brand didn't last. In 2013, VMware and EMC moved Spring, GemFire and Cloud Foundry into a new company, Pivotal, and the platform-as-a-service role went to Cloud Foundry. VMware bought Pivotal back in 2019, and Broadcom bought VMware in 2023. The pieces are still around: Spring is the most popular Java framework, RabbitMQ is a widely used message broker, and GemFire is still sold under VMware's Tanzu brand.

## Level 1 — VMware's Java cloud (~20 min)

What vFabric bundled, and where its pieces went.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/vfabric) (~1 min) — the March 2012 version. Note the list of products, and which ones you still hear about.
- [ ] **~15 min** · Read: [EMC-VMware Spinoff Combines Spring, Gemfire, Cloud Foundry under Maritz](https://adtmag.com/articles/2012/12/05/vmware-spinoff-pivotal.aspx) (John K. Waters, ADTmag, Dec 2012, ~5 min) — the announcement of Pivotal, which took vFabric's pieces and ended the brand.

## Wrap-up

This plan covers it. Cloud Foundry, the platform that took over vFabric's cloud ambitions, has its own blip, [[Cloud Foundry]].

## Review the blip

- [ ] **~5 min** · Re-read [vFabric](https://www.thoughtworks.com/radar/platforms/vfabric) now that you know the topic.

## Related blips

- **[[Cloud Foundry]]**: VMware's open-source platform as a service, which took over vFabric's role.
- **[[Google App Engine]]**: one of the platforms that the blip says vFabric could run on.
- **[[EC2 & S3]]**: Amazon EC2 was another of the platforms that the blip lists.
