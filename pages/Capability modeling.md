- **Blip:** [Capability modeling](https://www.thoughtworks.com/radar/techniques/capability-modeling)
- **Time:** ~1 hour 5 minutes
- **Radar edition:** August 2010 to July 2011 (three editions)
- **Quadrant:** Techniques
- **Ring:** Trial
- **Updated:** 2026-12-09
- **Status:** #undone

This plan assumes that you've worked in, or with, an organization large enough to have several teams and systems.

---

## Current state (late 2026)

A business capability is something an organization does, like "manage customer accounts" or "price products", described independently of the people, processes and systems that do it today. A capability map arranges them in a hierarchy, usually two or three levels deep. Because capabilities change much more slowly than org charts or software, the map is a stable base for planning. The technique comes from enterprise architecture, and Thoughtworks adopted it as a lightweight alternative to heavier models. It became mainstream, and found new uses: drawing service boundaries in microservices, organizing long-lived teams around capabilities rather than projects, and planning the replacement of legacy systems piece by piece. Its main risk hasn't changed: a map maintained by a separate architecture team, far from the delivery teams, quickly goes stale.

## Level 1 — What it is (~5 min)

The Radar's case for capability models.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/capability-modeling) (~2 min) — note why it says capability models are more stable than models based on people, processes or technology.

## Level 2 — A map in action (~20 min)

How a capability map can rescue a troubled program.

- [ ] **~20 min** · Read: [How to keep large projects on track with business capability mapping](https://www.thoughtworks.com/insights/blog/legacy-modernization/keeping-large-projects-on-track-with-business-capability-mapping) (Jen Wallace, Thoughtworks, Mar 2026, ~6 min) — a modernization program in trouble, and how mapping capabilities exposed duplicated work and capabilities that no team owned.

## Level 3 — Capabilities and teams (~40 min)

Organize teams around what the business does.

- [ ] **~15 min** · Read: [Business Capability Centric](https://martinfowler.com/bliki/BusinessCapabilityCentric.html) (Sriram Narayan, martinfowler.com, Jun 2016, ~4 min) — teams aligned long-term to a business capability, compared to teams aligned to activities or technologies.
- [ ] **~25 min** · **Do:** Sketch a two-level capability map for an organization you know: five to eight top-level capabilities, each with a few sub-capabilities. Use verbs and nouns about what the business does, not names of systems or departments. Then mark which team owns each capability. Done when you've found at least one capability with no owner, or with more than one.

## Wrap-up

This plan covers it. Using team structure to shape architecture is in [[Inverse Conway Maneuver]].

## Review the blip

- [ ] **~5 min** · Re-read [Capability modeling](https://www.thoughtworks.com/radar/techniques/capability-modeling) now that you know the topic.

## Related blips

- **[[Evolutionary architecture]]**: the blip presents capability modeling as part of an evolutionary approach to enterprise architecture.
- **[[Platform roadmaps]]**: another planning technique from the same editions, for initiatives that span several projects.
- **[[Inverse Conway Maneuver]]**: a later technique that shapes teams to get the architecture you want, often along capabilities.
