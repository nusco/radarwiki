- **Blip:** [Production immune system](https://www.thoughtworks.com/radar/techniques/production-immune-system)
- **Time:** ~45 minutes
- **Radar edition:** March 2012
- **Quadrant:** Techniques
- **Ring:** Assess
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Continuous deployment]], which tells how IMVU deployed fifty times a day.

---

## Current state (late 2026)

A production immune system watches each change as it reaches production, and rolls it back automatically if key metrics get worse, including business metrics like revenue. IMVU built one around 2008, its "cluster immune system", and Eric Ries made it famous in his writing on continuous deployment and the lean startup. The idea became standard in large companies under other names: progressive delivery, canary releases with automated analysis (as in Netflix's open-source Kayenta), and deployment tools like Argo Rollouts that promote or roll back a release based on metrics. It's still hard for smaller teams, because it needs reliable metrics and enough traffic to tell a real regression from noise.

## Level 1 — Automatic rollback (~45 min)

Why an automatic safety net changes how a team ships.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/production-immune-system) (~1 min) — note the two prerequisites it lists: solid metrics, and automated A/B deployment.
- [ ] **~40 min** · Read: [Fear is the mind-killer](https://www.startuplessonslearned.com/2009/05/fear-is-mind-killer.html) (Eric Ries, May 2009, ~12 min) — how IMVU learned to deploy without fear, and why it chose to invest in its cluster immune system instead of slowing down. Note how the safety net changes the team's culture, not just its tooling. Skip the comments.

## Wrap-up

This plan covers it. Releasing a change to a small share of users first, which an immune system needs, is covered in later blips such as [[1% canary]].

## Review the blip

- [ ] **~5 min** · Re-read [Production immune system](https://www.thoughtworks.com/radar/techniques/production-immune-system) now that you know the topic.

## Related blips

- **[[Continuous deployment]]**: the immune system is what made IMVU's continuous deployment safe.
- **[[1% canary]]**: a later blip on releasing to a small share of users first, and watching the metrics.
- **[[Data visualizations of development and operations]]**: an immune system depends on the same production metrics that these visualizations show.
