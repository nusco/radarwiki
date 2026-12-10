- **Blip:** [Domain-specific PaaS](https://www.thoughtworks.com/radar/platforms/domain-specific-paas)
- **Time:** ~45 minutes
- **Radar edition:** March 2012 and October 2012
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

This plan assumes that you know what a platform as a service is, as covered in [[Heroku]].

---

## Current state (late 2026)

The blip noticed companies building their own internal clouds, where developers could create a set of environments, with the company's core systems already in place, at the press of a key. In effect, a platform as a service built for one company's needs. A few years later, this idea became one of the biggest trends in the industry under a new name: platform engineering. Companies build internal developer platforms, usually on top of Kubernetes and the public cloud, with self-service portals like Backstage, and dedicated platform teams, as described in the book *Team Topologies* (2019). The main lesson learned along the way is to treat the platform as a product, built for what developers actually need, instead of a mandate.

## Level 1 — A platform for your own developers (~45 min)

What a good internal platform contains, and how to start one.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/domain-specific-paas) (~1 min) — the October 2012 version. Note the word "self-service".
- [ ] **~40 min** · Read: [What I Talk About When I Talk About Platforms](https://martinfowler.com/articles/talk-about-platforms.html) (Evan Bottcher, martinfowler.com, Mar 2018, ~13 min) — a Thoughtworker's definition of a digital platform: self-service APIs, tools and knowledge, run as an internal product. Note his warnings about platforms built before the organization is ready for them.

## Wrap-up

This plan covers the idea. Building an internal platform step by step is the subject of a later blip, [[Incremental developer platform]].

## Review the blip

- [ ] **~5 min** · Re-read [Domain-specific PaaS](https://www.thoughtworks.com/radar/platforms/domain-specific-paas) now that you know the topic.

## Related blips

- **[[Private Clouds]]**: the internal infrastructure that the blip's platforms were built on.
- **[[Heroku]]**: the public platform as a service that internal platforms imitate.
- **[[Incremental developer platform]]**: a later blip on building internal platforms a piece at a time.
