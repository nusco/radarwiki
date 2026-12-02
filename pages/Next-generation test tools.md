- **Blip:** [Next-generation test tools](https://www.thoughtworks.com/radar/tools/next-generation-test-tools)
- **Time:** ~1 hour
- **Radar edition:** January 2010 to July 2011 (five editions)
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-02
- **Status:** #undone

This plan assumes that you've written unit tests.

---

## Current state (late 2026)

The "next generation" of 2010 came from the Ruby community: RSpec, which described tests as specifications of behavior, and Cucumber, which wrote acceptance tests in plain-language scenarios ("Given... When... Then...") that non-developers could read. Both grew out of behavior-driven development (BDD), which Dan North introduced in 2006. Today, RSpec-style test names are everywhere, and Cucumber has ports for most languages. Thoughtworks' own commercial tool, Twist, is gone, and Thoughtworks later built the open-source Gauge in the same spirit. The plain-language scenarios are less popular than they were, because in many teams nobody but developers read them. The idea of writing specs before code is back, though, as a way to guide coding agents.

## Level 1 — What it is (~30 min)

Tests that describe behavior, in language that the business can read.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/next-generation-test-tools) (~1 min) — the July 2011 version.
- [ ] **~25 min** · Read: [Introducing BDD](https://dannorth.net/blog/introducing-bdd/) (Dan North, Sep 2006, ~13 min) — the article that started BDD, and with it the tools in the blip. Follow how he gets from naming test methods to "Given/When/Then" scenarios.

## Level 2 — Try it (~30 min)

Write and run a plain-language scenario.

- [ ] **~30 min** · **Do:** Follow Cucumber's [10-minute tutorial](https://cucumber.io/docs/guides/10-minute-tutorial/) (Cucumber docs) in the language you prefer. Then write one more scenario of your own for the tutorial's example, and make it pass. Done when you can say who, on a real team, would read your scenario.

## Wrap-up

This plan covers it. Plain-language test scripts are a kind of [[Domain-Specific Languages]], and [[Gauge]] is Thoughtworks' later tool in this space.

**Left out from the blip:** Twist, Thoughtworks' commercial tool. It's discontinued.

## Review the blip

- [ ] **~5 min** · Re-read [Next-generation test tools](https://www.thoughtworks.com/radar/tools/next-generation-test-tools) now that you know the topic.

## Related blips

- **[[Gauge]]**: a later, open-source tool from Thoughtworks, for tests written in plain language.
- **[[Domain-Specific Languages]]**: the scenarios in these tools are a small language for describing the domain.
