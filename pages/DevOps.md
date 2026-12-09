- **Blip:** [DevOps](https://www.thoughtworks.com/radar/techniques/devops)
- **Time:** ~3 hours
- **Radar edition:** August 2010 to March 2012 (four editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-09
- **Status:** #undone

DevOps changed how most teams ship and run software, so this plan gives it real time, mostly for the talk that started the movement.

---

## Current state (late 2026)

The word "DevOps" comes from the first DevOpsDays conference, organized by Patrick Debois in Ghent in 2009, a few months after the Flickr talk in this plan. When the blip appeared, it was a new movement. Within a decade it was mainstream: developers and operations share responsibility for running systems, infrastructure is automated, and "you build it, you run it" is a common rule. The DORA research program, later described in the book *Accelerate*, showed that these practices go together with better business results, and its metrics became the standard way to measure delivery. Success also brought confusion: "DevOps" became a job title and a team name, which is the very silo the movement set out to remove, and a label for tools rather than culture. Site reliability engineering and platform engineering are its main descendants today.

## Level 1 — What it is (~25 min)

DevOps is a culture of shared responsibility, more than a set of tools.

- [ ] **~10 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/devops) (~3 min) — read the August 2010 and March 2012 versions. Note how the Radar's confidence grows, until it "cannot see any situation" where DevOps wouldn't help.
- [ ] **~15 min** · Read: [DevOps Culture](https://martinfowler.com/bliki/DevOpsCulture.html) (Rouan Wilsenach, martinfowler.com, Jul 2015, ~4 min) — a Thoughtworker's short definition: shared responsibility, autonomous teams, feedback and automation. Note the anti-pattern of the "DevOps team".

## Level 2 — The talk that started it (~2.5 hours)

How developers and operations at Flickr stopped fighting and started deploying many times a day.

- [ ] **~2 hours 20 min** · Watch: [10+ Deploys Per Day: Dev and Ops Cooperation at Flickr](https://www.youtube.com/watch?v=LdOe18KhtT4) (John Allspaw and Paul Hammond, Velocity 2009, 46 min) — the talk that inspired the DevOps movement. The first half is about tools (automated infrastructure, one-step builds, feature flags, shared metrics), the second about culture (respect, trust, no finger-pointing). Note how each tool supports the culture.
- [ ] **~20 min** · **Do:** List the handoffs between the people who write your team's software and the people who run it: deployments, configuration changes, alerts, incident fixes. For each, note who waits for whom. Done when you've picked the one handoff that costs the most, and the practice from the Flickr talk that would remove it.

## Wrap-up

This plan covers the idea. The practices that make it work have their own plans: [[Infrastructure as code]], [[Continuous deployment]] and [[Build pipelines]]. How to measure the results is in [[DORA metrics]].

## Review the blip

- [ ] **~5 min** · Re-read [DevOps](https://www.thoughtworks.com/radar/techniques/devops) now that you know the topic.

## Related blips

- **[[Infrastructure as code]]**: the blip for that technique opens with the DevOps movement, and calls it the way to solve the "software last mile".
- **[[Continuous deployment]]**: the January 2011 version of this blip calls DevOps a key underpinning of continuous delivery.
- **[[Separate DevOps team]]**: a later blip that warns against the anti-pattern of a team called "DevOps".
- **[[DORA metrics]]**: the measures of delivery performance that came out of research on DevOps.
