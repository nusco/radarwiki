- **Blip:** [ABsmartly](https://www.thoughtworks.com/radar/platforms/absmartly)
- **Time:** ~45 minutes
- **Radar edition:** April 2025
- **Quadrant:** Platforms
- **Ring:** Trial
- **Updated:** 2026-12-15
- **Status:** #undone

This plan assumes that you know what an A/B test is.

---

## Current state (late 2026)

ABsmartly is a commercial experimentation platform, founded by people who ran A/B testing at Booking.com, for teams that run many experiments across web, mobile, backend services and ML models. Its selling point is its statistics: Group Sequential Testing (GST), which lets you look at an experiment's results at planned points and stop early when the result is clear, without the false positives that come from "peeking" at a classic A/B test. That can make decisions much faster. It's one of several platforms in this space, next to tools like Optimizely, Statsig, Eppo and GrowthBook, several of which also offer sequential testing.

## Level 1 — The problem it solves (~25 min)

Know why peeking at an A/B test gives wrong answers.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/absmartly) (~2 min) — Group Sequential Testing, real-time reporting and full-stack experiments.
- [ ] **~20 min** · Read: [How Not To Run an A/B Test](https://www.evanmiller.org/how-not-to-run-an-ab-test.html) (Evan Miller, Apr 2010, ~7 min) — a classic, short explanation of why checking an experiment repeatedly and stopping at the first "significant" result produces false positives. It's the problem that sequential testing solves.

## Level 2 — How ABsmartly solves it (~15 min)

Know what Group Sequential Testing changes in practice.

- [ ] **~15 min** · Read: [Group Sequential Testing](https://absmartly.com/group-sequential-testing) (ABsmartly, ~3 min) — the vendor's explanation of GST, developed with Georgi Georgiev, the author of *Statistical Methods in Online A/B Testing*. Look for how planned looks at the data allow stopping early without the problem Evan Miller describes, so that you could explain it to a product manager.

## Wrap-up

This plan covers it. If you choose an experimentation platform, compare how each one handles peeking: most now offer sequential or Bayesian methods.

## Review the blip

- [ ] **~5 min** · Re-read [ABsmartly](https://www.thoughtworks.com/radar/platforms/absmartly) now that you know the topic.

## Related blips

- **[[Switchback experimentation]]**: another way to run controlled experiments, for cases where classic A/B tests don't work.
- **[[Simplest possible feature toggle]]**: the toggles that experiments are built on, kept as simple as possible.
