- **Blip:** [New Relic beyond Rails](https://www.thoughtworks.com/radar/tools/new-relic-beyond-rails)
- **Time:** ~30 minutes
- **Radar edition:** July 2011
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

New Relic is still around, but the field changed a lot, so this is a quick plan.

---

## Current state (late 2026)

New Relic (2008) sold application performance monitoring (APM) as a service: install a small agent in your application, and a web dashboard shows slow requests, slow database queries and errors, with no servers to run. It started with Ruby on Rails, and by 2011 it covered Java and .NET too, which is the news in the blip. Its founder, Lew Cirne, had already created the APM category with Wily Technology in the late 1990s, and the company's name is an anagram of his. New Relic went public in 2014, and private again in 2023, when two investment firms bought it. The field moved from APM to "observability", with competitors like Datadog and Dynatrace, and an open standard for collecting telemetry, OpenTelemetry, which reduced the lock-in of proprietary agents.

## Level 1 — Monitoring as a service (~30 min)

What New Relic offered, and why a hosted service was new.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/new-relic-beyond-rails) (~1 min) — note what the Radar valued: fast setup and comprehensive reports.
- [ ] **~25 min** · Read: [Squeezing Performance Out Of Complex Software](https://www.nextplatform.com/code/2015/05/13/squeezing-performance-out-of-complex-software/1656378) (Timothy Prickett Morgan, The Next Platform, May 2015, ~9 min) — the story of New Relic up to its first year as a public company: why Cirne started with Rails, how the agents work, and how the product grew from monitoring into analytics.

## Wrap-up

This plan covers it. Later blips cover the wider practice of collecting data from running systems, such as [[Instrument all the things]].

## Review the blip

- [ ] **~5 min** · Re-read [New Relic beyond Rails](https://www.thoughtworks.com/radar/tools/new-relic-beyond-rails) now that you know the topic.

## Related blips

- **[[Instrument all the things]]**: a later blip that asks teams to measure everything in their systems, a practice that tools like New Relic made easy.
- **[[Splunk]]**: another tool of the time for finding out what production systems are doing, by searching their logs.
