- **Blip:** [Buying solutions you can only afford one of](https://www.thoughtworks.com/radar/platforms/buying-solutions-you-can-only-afford-one-of)
- **Time:** ~45 minutes
- **Radar edition:** March 2012
- **Quadrant:** Platforms
- **Ring:** Caution
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

The blip warns against buying infrastructure so expensive, such as storage networks, firewalls or load balancers, that only production gets one. Then nothing can be tested realistically anywhere else. The cloud softened the problem: the same managed services can be created in every environment, and paid for by the hour. It didn't solve it, though. Production still has a scale, traffic and data that no test environment can match, and some systems still depend on unique hardware, such as mainframes or large AI clusters. Two responses grew from that: emulating the expensive pieces in testing, and testing safely in production itself, with feature flags, canary releases and good observability.

## Level 1 — When production is the only realistic environment (~45 min)

What to do when you can't copy production.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/buying-solutions-you-can-only-afford-one-of) (~1 min) — note that it asks for every component in pre-production, not for the same scale.
- [ ] **~40 min** · Read: [I test in prod](https://increment.com/testing/i-test-in-production/) (Charity Majors, Increment, 2019, ~12 min) — the co-founder of Honeycomb argues that staging environments can never match production, and that teams should learn to test in production safely. Compare her view with the blip's: both start from the same problem.

## Wrap-up

This plan covers it. Releasing changes to a small share of production traffic first is covered in later blips such as [[1% canary]].

## Review the blip

- [ ] **~5 min** · Re-read [Buying solutions you can only afford one of](https://www.thoughtworks.com/radar/platforms/buying-solutions-you-can-only-afford-one-of) now that you know the topic.

## Related blips

- **[[Communication between those responsible for hardware and software]]**: buying hardware without asking how the software will be tested is a symptom of the gap this blip describes.
- **[[1% canary]]**: a later technique for testing changes on a small share of real production traffic.
