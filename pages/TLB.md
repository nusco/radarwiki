- **Blip:** [TLB](https://www.thoughtworks.com/radar/tools/tlb)
- **Time:** ~20 minutes
- **Radar edition:** July 2011
- **Quadrant:** Tools
- **Ring:** Trial
- **Updated:** 2026-12-10
- **Status:** #undone

The tool is abandoned, but its ideas live on, so this is a quick plan.

---

## Current state (late 2026)

Test Load Balancer (TLB) was an open-source tool, written by Thoughtworkers, that split a slow test suite across several machines or processes. It used the time that each test took in past runs to balance the parts, and ran the tests that failed last time first, for faster feedback. The project is no longer maintained. Its ideas became standard features: CI services such as CircleCI and GitHub Actions split tests by timing data, build tools like Gradle's Develocity distribute tests across machines, and some tools pick which tests to run first from the code that changed. The blip's first advice still holds too: before you parallelize, make the tests faster.

## Level 1 — Splitting a test suite (~20 min)

How to make a slow suite finish sooner, by balancing it across machines.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/tools/tlb) (~1 min) — note the order of the advice: first make tests faster, then parallelize.
- [ ] **~15 min** · Read: [Distributed Test Execution with TLB](https://www.gocd.org/2014/10/09/distributed-test-execution) (Abilash Rajasekaran, GoCD blog, Oct 2014, ~4 min) — how TLB split a suite by timing data, with a CI server running the parts in parallel. Compare it with how the CI service you use splits tests today.

## Wrap-up

This plan covers it. Where test suites fit in the path to production is covered in [[Build pipelines]].

## Review the blip

- [ ] **~5 min** · Re-read [TLB](https://www.thoughtworks.com/radar/tools/tlb) now that you know the topic.

## Related blips

- **[[Build pipelines]]**: parallel test runs keep the early stages of a pipeline fast.
- **[[GoCD]]**: Thoughtworks' CI server, which could run TLB's partitions in parallel.
