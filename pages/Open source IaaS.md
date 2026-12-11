- **Blip:** [Open source IaaS](https://www.thoughtworks.com/radar/platforms/open-source-iaas)
- **Time:** ~20 minutes
- **Radar edition:** October 2012
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan. It builds on [[OpenStack]] and [[Deltacloud]], which cover the main tools that the blip names.

---

## Current state (late 2026)

In 2012, open-source IaaS platforms promised a private cloud that worked like a public one, and a way to move between providers. The main contenders were OpenStack, backed by Rackspace and NASA, and CloudStack, which Citrix had just given to the Apache Software Foundation after leaving OpenStack. Apache's Deltacloud tried to hide the differences between cloud APIs. OpenStack won that contest by a wide margin, while CloudStack stayed a smaller but active project. The hope of moving freely between clouds faded, though: most companies settled on the big public clouds, Deltacloud was retired, and today's portability layers are higher up, in Kubernetes and in tools like Terraform. Interest in running your own cloud came back recently, with the costs of public clouds and the changes in VMware's licensing.

## Level 1 — The stack wars (~20 min)

The open-source cloud platforms of 2012, and how they competed.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/open-source-iaas) (~1 min).
- [ ] **~15 min** · Read: [Roundup: CloudStack, OpenStack and Stack Wars](https://www.datacenterknowledge.com/cloud/roundup-cloudstack-openstack-and-stack-wars) (Data Center Knowledge, Apr 2012, ~5 min) — commentary from the week that Citrix moved CloudStack to Apache. Note the arguments about which platform would win, and compare them with what happened.

## Wrap-up

This plan covers it. The winner has its own plan, [[OpenStack]], and the API abstraction layer is in [[Deltacloud]].

## Review the blip

- [ ] **~5 min** · Re-read [Open source IaaS](https://www.thoughtworks.com/radar/platforms/open-source-iaas) now that you know the topic.

## Related blips

- **[[OpenStack]]**: the open-source IaaS platform that the blip names first, and that won the contest.
- **[[Deltacloud]]**: the Apache project that the blip mentions for abstracting cloud provider APIs.
- **[[Private Clouds]]**: the blip suggests open-source IaaS as a way to run a private cloud consistent with public ones.
