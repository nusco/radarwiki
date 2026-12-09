- **Blip:** [Deltacloud](https://www.thoughtworks.com/radar/tools/deltacloud)
- **Time:** ~15 minutes
- **Radar edition:** January 2011 and July 2011
- **Quadrant:** Tools
- **Ring:** Assess
- **Updated:** 2026-12-09
- **Status:** #undone

Deltacloud was retired in 2015, so this is a quick historical plan.

---

## Current state (late 2026)

Red Hat started Deltacloud in 2009, and gave it to the Apache Software Foundation in 2010. It was a server with one REST API in front of many clouds, such as EC2, Rackspace and vCloud, so that you could manage virtual machines the same way everywhere and move between providers. Few people adopted it, and Apache retired it in 2015. The problem it addressed didn't go away, but other answers won. Amazon's APIs became a de facto standard that other providers copied, especially S3's. Terraform describes resources in many clouds with one language, though each cloud still has its own resource types, and Kubernetes gives applications the same platform on every cloud. Truly portable infrastructure is still rare: most teams pick one main cloud.

## Level 1 — One API for every cloud (~15 min)

What Deltacloud tried to do, and why that turned out to be the wrong layer.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/deltacloud) (~1 min).
- [ ] **~5 min** · Read: [About Deltacloud](https://deltacloud.apache.org/about) (Apache Deltacloud, ~1 min) — the project's own description, still online. Note that it could even speak the EC2 API to other clouds: Amazon's API was already becoming the standard.
- [ ] **~5 min** · Read: [Apache Deltacloud](https://attic.apache.org/projects/deltacloud.html) (The Apache Attic, ~1 min) — the project's end, in two sentences.

## Wrap-up

This plan covers it. How Terraform describes many clouds in one language is in [[Terraform]].

## Review the blip

- [ ] **~5 min** · Re-read [Deltacloud](https://www.thoughtworks.com/radar/tools/deltacloud) now that you know the topic.

## Related blips

- **[[OpenStack]]**: another project from the same editions that tried to free users from a single cloud vendor.
- **[[EC2 & S3]]**: the cloud whose API Deltacloud wrapped, and that others ended up copying.
- **[[Terraform]]**: the tool that brought many clouds under one language, which is where portability ended up.
