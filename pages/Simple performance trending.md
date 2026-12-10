- **Blip:** [Simple performance trending](https://www.thoughtworks.com/radar/techniques/simple-performance-trending)
- **Time:** ~40 minutes
- **Radar edition:** July 2011 and March 2012
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

---

## Current state (late 2026)

The blip's advice is still sound: don't wait for a big performance test at the end of the project, but run a few cheap tests on every build and watch the trend. What changed is the tooling. In 2011, teams graphed their numbers by hand. Today, CI systems can store benchmark results, and tools such as Bencher or Apache Otava flag regressions automatically. The hard part turned out to be noise: shared CI machines give results that vary by tens of percent from run to run, so a naive threshold either cries wolf or misses real slowdowns. Teams like MongoDB's answered with statistics that look for lasting shifts in the trend, rather than single bad runs.

## Level 1 — Small tests, watched over time (~40 min)

Why a trend of cheap measurements beats one expensive test, and what it takes to read the trend.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/simple-performance-trending) (~1 min) — the March 2012 version.
- [ ] **~35 min** · Read: [Using Change Point Detection to Find Performance Regressions](https://www.mongodb.com/company/blog/engineering/using-change-point-detection-find-performance-regressions) (David Daly, MongoDB, Jan 2023, ~10 min) — what happened when MongoDB ran performance tests on every commit: the graphs were easy, the noise was the problem. Note how they moved from fixed thresholds to finding the points where the trend changes.

## Wrap-up

This plan covers it. Performance tests as part of every build, rather than a separate phase, come back in a later blip, [[Performance testing as a first-class citizen]].

## Review the blip

- [ ] **~5 min** · Re-read [Simple performance trending](https://www.thoughtworks.com/radar/techniques/simple-performance-trending) now that you know the topic.

## Related blips

- **[[Performance testing as a first-class citizen]]**: a later blip that makes performance tests a regular part of the delivery process.
- **[[Build pipelines]]**: the blip suggests running the trending tests with the build.
