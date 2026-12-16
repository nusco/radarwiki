- **Blip:** [1% canary](https://www.thoughtworks.com/radar/techniques/1-canary)
- **Time:** ~1 hour 15 minutes
- **Radar edition:** November 2018 and October 2024
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know how your software gets to production, and what monitoring it has.

---

## Current state (late 2026)

A canary release sends a new version to a small subset of users first, watches how it behaves, and only then rolls it out to everyone, or rolls it back. The name comes from the canaries miners took underground to detect gas. The 1% canary is the Radar's insistence on starting really small, with users chosen across different categories, so that a bad release hurts few people while still giving real feedback. The idea is old, but the Radar moved it to Adopt in 2024 because it matters more for software that's hard to roll back, like mobile apps, device fleets and software-defined cars. Today, feature flag platforms, service meshes and progressive delivery tools such as Argo Rollouts and Flagger automate the rollout and the comparison of metrics.

## Level 1 — What it is (~15 min)

Know what a canary release is, and why it starts with 1%.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/1-canary) (~2 min) — read both versions: the 2018 one on culture, and the 2024 one on mobile apps and device fleets.
- [ ] **~10 min** · Read: [Canary Release](https://martinfowler.com/bliki/CanaryRelease.html) (Danilo Sato, martinfowler.com, Jun 2014, ~4 min) — the classic description that the blip links: routing a small share of users to the new version, and the ways to choose them.

## Level 2 — How to do it well (~1 hour)

Know how to pick the canary population and the metrics that decide its fate.

- [ ] **~35 min** · Read: [Canarying Releases](https://sre.google/workbook/canarying-releases/) (Google SRE Workbook, ~12 min for these sections) — how Google does it. Read "What Is Canarying?", "Canary Implementation" and "Selecting and Evaluating Metrics": the size and duration of a canary, and how to compare it with the rest of the fleet.
- [ ] **~25 min** · **Do:** For a system you work on, design a 1% canary: how you'd select the 1% so that it covers your main user categories, which three metrics would decide whether to continue, what thresholds would trigger a rollback, and how long you'd wait before widening the rollout. Done when you have a plan short enough to fit on one page, and you know which part your current tooling can't do yet.

## Wrap-up

This plan covers it. Deploying code without exposing it to users, which canaries build on, is covered in [[Decoupling deployment from release]].

## Review the blip

- [ ] **~5 min** · Re-read [1% canary](https://www.thoughtworks.com/radar/techniques/1-canary) now that you know the topic.

## Related blips

- **[[Decoupling deployment from release]]**: lets you deploy a version to everyone and release it to 1% of users.
- **[[QA in production]]**: canaries are one way of testing in production with real users.
- **[[Production immune system]]**: an earlier idea of watching production metrics after each deployment and reacting automatically.
