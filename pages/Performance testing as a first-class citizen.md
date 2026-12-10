- **Blip:** [Performance testing as a first-class citizen](https://www.thoughtworks.com/radar/techniques/performance-testing-as-a-first-class-citizen)
- **Time:** ~1 hour
- **Radar edition:** March 2012 to May 2013 (three editions)
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-10
- **Status:** #undone

This plan builds on [[Automation of technical tests]], where you write a first load test with k6.

---

## Current state (late 2026)

In 2012, performance tests were often built by recording clicks in a GUI tool such as JMeter or LoadRunner, then thrown away. The blip asks teams to treat them like any other test: real code, kept in version control, reviewed, maintained, and run often. That's now how the popular tools work. Gatling (2012) and k6 (2017) describe tests in code, run them from the command line, and fail a build when a threshold is crossed, so performance tests can run in the delivery pipeline. Many teams still run them rarely, because realistic load needs a realistic environment, which is expensive to build.

## Level 1 — Performance tests in the pipeline (~1 hour)

Turn a load test from a one-off script into a test that guards every change.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/performance-testing-as-a-first-class-citizen) (~1 min) — the May 2013 version. Note the "click-and-script mentality" it criticizes.
- [ ] **~20 min** · Skim: [Automated performance testing](https://grafana.com/docs/k6/latest/testing-guides/automated-performance-testing/) (Grafana k6 docs) — a guide to running load tests automatically: which tests, how often, in which environment, and how to set pass/fail criteria. Read the headings and the parts on thresholds and on choosing the environment.
- [ ] **~35 min** · **Do:** Take the k6 test you wrote in [[Automation of technical tests]], or write a new one against a local application. Add thresholds that fail the test when the 95th percentile response time or the error rate goes too high, and commit it to the application's repository. Done when the test fails if you make the application slower on purpose, and you've decided where in your pipeline it should run.

## Wrap-up

This plan covers it. Tracking performance across builds with cheap, frequent tests is covered in [[Simple performance trending]].

## Review the blip

- [ ] **~5 min** · Re-read [Performance testing as a first-class citizen](https://www.thoughtworks.com/radar/techniques/performance-testing-as-a-first-class-citizen) now that you know the topic.

## Related blips

- **[[Automation of technical tests]]**: the earlier blip on automating performance and failover tests.
- **[[Simple performance trending]]**: a blip from the same editions on running simple performance tests with every build.
- **[[Gatling]]**: a load testing tool that describes tests in code, which the Radar covered later.
