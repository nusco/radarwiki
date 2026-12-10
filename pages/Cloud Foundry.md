- **Blip:** [Cloud Foundry](https://www.thoughtworks.com/radar/platforms/cloud-foundry)
- **Time:** ~35 minutes
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Platforms
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

Cloud Foundry still exists, but Kubernetes took over most of its role, so this is a quick plan. It assumes that you know what a platform as a service is, as covered in [[Heroku]].

---

## Current state (late 2026)

VMware built Cloud Foundry around 2009 and open-sourced it in 2011: a platform as a service in the style of Heroku, but one that companies could run in their own data centers. Its promise is summed up by its command `cf push`: hand over your code, and the platform builds, runs and scales it. In 2013, it moved to Pivotal, a VMware spin-off, and in 2015 to the vendor-neutral Cloud Foundry Foundation. It was popular in large enterprises, especially banks, in the late 2010s. Then Kubernetes took over as the standard platform for running applications, and the attempts to rebuild Cloud Foundry on top of Kubernetes stalled. VMware bought Pivotal back in 2019, and Broadcom bought VMware in 2023, and they still sell a commercial version under the Tanzu brand. Cloud Foundry's developer experience, though, inspired the internal developer platforms that teams now build on top of Kubernetes.

## Level 1 — Push your code, get an app (~35 min)

What Cloud Foundry offered, and how Kubernetes overtook it.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/cloud-foundry) (~1 min) — the March 2012 version. Note its open question about how Cloud Foundry relates to vFabric.
- [ ] **~10 min** · Skim: [Pushing your app with Cloud Foundry CLI (cf push)](https://docs.cloudfoundry.org/devguide/deploy-apps/deploy-app.html) (Cloud Foundry docs) — read the overview of what happens when you push an app. Compare it with what you'd have to write to deploy the same app to Kubernetes.
- [ ] **~20 min** · Read: [Cloud Foundry insists its Kubernetes transition will go on](https://www.theregister.com/2021/10/07/cloud_foundry_vmware_kubernetes/) (Tim Anderson, The Register, Oct 2021, ~7 min) — the moment the main sponsor gave up on running Cloud Foundry on Kubernetes, with some of the platform's history and community.

## Wrap-up

This plan covers it. VMware's other application platform of the time is in [[vFabric]], and the platform that overtook it is in [[Kubernetes]].

## Review the blip

- [ ] **~5 min** · Re-read [Cloud Foundry](https://www.thoughtworks.com/radar/platforms/cloud-foundry) now that you know the topic.

## Related blips

- **[[vFabric]]**: VMware's application platform, whose relation to Cloud Foundry the blip found unclear.
- **[[Heroku]]**: the hosted platform as a service that inspired Cloud Foundry.
- **[[Pivotal Cloud Foundry]]**: a later blip on the commercial distribution of Cloud Foundry.
- **[[Kubernetes]]**: the platform that took over Cloud Foundry's role.
