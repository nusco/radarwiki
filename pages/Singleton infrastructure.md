- **Blip:** [Singleton infrastructure](https://www.thoughtworks.com/radar/platforms/singleton-infrastructure)
- **Time:** ~20 minutes
- **Radar edition:** October 2012 and May 2013
- **Quadrant:** Platforms
- **Ring:** Caution
- **Updated:** 2026-12-11
- **Status:** #undone

This is a quick plan. It builds on [[Buying solutions you can only afford one of]], an earlier blip on the same problem, which covers why production can't be copied exactly.

---

## Current state (late 2026)

This blip puts on Hold (currently Caution) the problem that the earlier [[Buying solutions you can only afford one of]] described: infrastructure so expensive, such as mainframes or search appliances, that you can only have one, so you can't test or deploy flexibly around it. The cloud made most of these singletons unnecessary, because managed databases, search engines and queues can be created in every environment and paid for by the hour. The problem remains for mainframes, specialized hardware and some licensed software, and in a new form: a single shared cloud account or cluster that every team depends on, which nobody dares to change.

## Level 1 — Infrastructure you can set up and tear down (~20 min)

Keep every environment as close to production as you can afford.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/platforms/singleton-infrastructure) (~1 min) — the May 2013 version.
- [ ] **~10 min** · Read: [Dev/prod parity](https://12factor.net/dev-prod-parity) (Adam Wiggins, The Twelve-Factor App, ~3 min) — the principle behind the blip, as Heroku stated it: keep development, staging and production as similar as possible.
- [ ] **~5 min** · **Do:** List the infrastructure that a system you know depends on. Mark anything that exists only once, or only in production. Done when you know which one you'd most want a second copy of, and what stops you.

## Wrap-up

This plan covers it.

## Review the blip

- [ ] **~5 min** · Re-read [Singleton infrastructure](https://www.thoughtworks.com/radar/platforms/singleton-infrastructure) now that you know the topic.

## Related blips

- **[[Buying solutions you can only afford one of]]**: the earlier blip on the same problem.
- **[[Infrastructure as code]]**: the technique that makes infrastructure easy to set up and tear down, as the blip asks.
